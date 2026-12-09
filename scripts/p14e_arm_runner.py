"""14E arm runner (D-274, D-280).

One alpha, one arm, one symbol, one sample per run, from the disk cache only.
The configuration identity is computed before any harness step (D-278).
Any non-MARKET order, or an exit reason outside the D-280 classes, is a STOP.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import time
from collections.abc import Mapping, Sequence
from dataclasses import replace
from pathlib import Path
from typing import Any

import yaml

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from feelies.bootstrap import build_platform
from feelies.core.events import Event, OrderRequest, OrderType, PositionClosed
from feelies.core.platform_config import PlatformConfig
from feelies.execution._fill_helpers import STOP_EXIT_REASONS
from feelies.harness.backtest_prep import prepare_backtest_event_log
from feelies.harness.backtest_runner import (
    DaySource,
    _attach_day_source_provenance,
    _enforce_ingest_event_mix,
    _run_backtest_phases_2_7,
)
from feelies.storage.cache_replay import CacheReplayError, load_event_log_from_disk_cache
from feelies.storage.memory_event_log import InMemoryEventLog
from tools.exec.config_counter import identity, load_config

NO_SURCHARGE_REASONS: frozenset[str] = frozenset({"", "SESSION_FLAT", "FAVORABLE_EXCURSION"})
ENGINE_PLATFORM_OVERRIDES: dict[str, float] = {
    "stop_loss_pct": 0,
    "stop_loss_per_share": 0,
    "trail_activate_pct": 0,
    "trail_activate_per_share": 0,
}
_ENGINE_DROPPED_KEYS = ("hazard_exit", "safety_exit_policy")
_ARMS = ("legacy", "engine")
_SAMPLES = ("in-sample", "out-of-sample", "pre-14E")
_UNCLASSIFIED = "unclassified"


class _Halt(Exception):
    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def engine_spec(shipped: Mapping[str, Any], exit_policy: Mapping[str, Any]) -> dict[str, Any]:
    spec = {k: copy.deepcopy(v) for k, v in shipped.items() if k not in _ENGINE_DROPPED_KEYS}
    spec["exit_policy"] = copy.deepcopy(dict(exit_policy))
    return spec


def reason_class(reason: str) -> str | None:
    if reason in STOP_EXIT_REASONS:
        return "surcharge"
    if reason in NO_SURCHARGE_REASONS:
        return "no-surcharge"
    return None


def order_type_verdict(orders: Sequence[OrderRequest]) -> list[str]:
    counts: dict[str, int] = {}
    for order in orders:
        if order.order_type is not OrderType.MARKET:
            counts[order.order_type.name] = counts.get(order.order_type.name, 0) + 1
    return [f"non-MARKET order_type {name}: {n}" for name, n in sorted(counts.items())]


def reason_verdict(orders: Sequence[OrderRequest]) -> list[str]:
    counts: dict[str, int] = {}
    for order in orders:
        if reason_class(order.reason) is None:
            counts[order.reason] = counts.get(order.reason, 0) + 1
    return [f"unlisted reason {reason!r}: {n}" for reason, n in sorted(counts.items())]


def order_counts(orders: Sequence[OrderRequest]) -> dict[str, Any]:
    types: dict[str, int] = {}
    classes: dict[str, dict[str, int]] = {}
    for order in orders:
        types[order.order_type.name] = types.get(order.order_type.name, 0) + 1
        name = reason_class(order.reason) or _UNCLASSIFIED
        per = classes.setdefault(name, {})
        per[order.reason] = per.get(order.reason, 0) + 1
    return {
        "order_types": dict(sorted(types.items())),
        "reason_classes": {k: dict(sorted(v.items())) for k, v in sorted(classes.items())},
        "force_flatten_count": sum(1 for order in orders if order.reason == "FORCE_FLATTEN"),
    }


def config_line(ident: str, alpha_id: str, arm: str, sample: str) -> str:
    return f"  CONFIG:        {ident} {alpha_id} {arm} {sample}"


class _Recorder:
    def __init__(self) -> None:
        self.orders: list[OrderRequest] = []
        self.closed: list[PositionClosed] = []

    def __call__(self, event: Event) -> None:
        if isinstance(event, OrderRequest):
            self.orders.append(event)
        elif isinstance(event, PositionClosed):
            self.closed.append(event)


def _factory(recorder: _Recorder):
    def factory(
        config: PlatformConfig,
        event_log: InMemoryEventLog,
        **kwargs: object,
    ) -> tuple[object, PlatformConfig]:
        orchestrator, resolved = build_platform(config, event_log=event_log, **kwargs)
        orchestrator._bus.subscribe(OrderRequest, recorder)
        orchestrator._bus.subscribe(PositionClosed, recorder)
        return orchestrator, resolved

    return factory


def _run_args() -> argparse.Namespace:
    return argparse.Namespace(
        trace_signal_orders=False,
        emit_fills_jsonl=False,
        emit_sensor_readings_jsonl=False,
        emit_horizon_ticks_jsonl=False,
        emit_snapshots_jsonl=False,
        emit_signals_jsonl=False,
        emit_hazard_spikes_jsonl=False,
        emit_cross_sectional_jsonl=False,
        emit_sized_intents_jsonl=False,
        emit_hazard_exits_jsonl=False,
        emit_net_divergence_jsonl=False,
        emit_size_divergence_jsonl=False,
        emit_edge_calibration=None,
    )


def _day_sources(day_meta: Sequence[Any]) -> list[DaySource]:
    return [
        DaySource(
            symbol=meta.symbol,
            date=meta.date,
            source=meta.source,
            event_count=meta.event_count,
            ingestion_health=meta.ingestion_health,
        )
        for meta in day_meta
    ]


def _spec_alpha_id(path: Path) -> object:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data.get("alpha_id") if isinstance(data, dict) else None


def _parse(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="14E arm runner (D-274, D-280).")
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--alpha-id", required=True)
    parser.add_argument("--arm", choices=_ARMS, required=True)
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--sample", choices=_SAMPLES, required=True)
    parser.add_argument("--out", type=Path, required=True)
    return parser.parse_args(argv)


def _run(args: argparse.Namespace) -> int:
    out = args.out.resolve()
    if Path(os.path.normcase(out)).is_relative_to(os.path.normcase(_REPO_ROOT)):
        raise _Halt(2, f"--out must resolve outside the repository: {out}")
    config = load_config(args.config)
    try:
        ident = identity(config)
    except ValueError as exc:
        raise _Halt(2, str(exc)) from exc
    if len(config.alpha_specs) != 1 or _spec_alpha_id(config.alpha_specs[0]) != args.alpha_id:
        raise _Halt(2, f"{args.config}: expected exactly one alpha spec {args.alpha_id}")
    config = replace(config, symbols=frozenset({args.symbol}))
    try:
        event_log, ingest, day_meta = load_event_log_from_disk_cache(
            [args.symbol], args.start, args.end
        )
    except CacheReplayError as exc:
        raise _Halt(2, str(exc)) from exc

    out.mkdir(parents=True, exist_ok=True)
    line = config_line(ident, args.alpha_id, args.arm, args.sample)
    (out / "config_line.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    print(line)

    symbols = [args.symbol]
    day_sources = _day_sources(day_meta)
    prep = prepare_backtest_event_log(config, event_log)
    rc = _enforce_ingest_event_mix(
        config,
        prep.event_log,
        source_label="disk cache",
        n_quotes=prep.n_quotes,
        n_trades=prep.n_trades,
    )
    if rc != 0:
        raise _Halt(2, f"ingest event mix rejected the session ({rc})")
    config = _attach_day_source_provenance(config, symbols, day_sources)
    date_range = args.start if args.start == args.end else f"{args.start} to {args.end}"
    recorder = _Recorder()
    outcome = _run_backtest_phases_2_7(
        _run_args(),
        event_log,
        ingest,
        day_sources,
        config,
        symbols,
        args.symbol,
        date_range,
        time.monotonic(),
        platform_factory=_factory(recorder),
        prep=prep,
    )
    if outcome.exit_code != 0:
        raise _Halt(2, f"backtest exit {outcome.exit_code}")

    stop_reasons = order_type_verdict(recorder.orders) + reason_verdict(recorder.orders)
    exits: dict[str, int] = {}
    for item in recorder.closed:
        exits[item.exit_reason] = exits.get(item.exit_reason, 0) + 1
    result: dict[str, Any] = {
        "identity": ident,
        "alpha_id": args.alpha_id,
        "arm": args.arm,
        "sample": args.sample,
        "symbol": args.symbol,
        "start": args.start,
        "end": args.end,
        "status": "STOP" if stop_reasons else "CLEAN",
        "stop_reasons": stop_reasons,
        **order_counts(recorder.orders),
        "position_closed_exit_reasons": dict(sorted(exits.items())),
    }
    document = json.dumps(result, indent=2, sort_keys=True) + "\n"
    (out / "result.json").write_text(document, encoding="utf-8", newline="\n")
    for reason in stop_reasons:
        print(f"STOP: {reason}", file=sys.stderr)
    return 3 if stop_reasons else 0


def main(argv: list[str] | None = None) -> int:
    args = _parse(argv)
    try:
        return _run(args)
    except _Halt as exc:
        print(exc.message, file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    raise SystemExit(main())
