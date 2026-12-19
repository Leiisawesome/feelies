"""14E arm runner (D-274, D-280, D-299).

One alpha, one arm, one symbol, one day per run, from the disk cache only.
The configuration identity is computed before any harness step (D-278).
Any non-MARKET order, or an exit reason outside the D-280 classes, is a STOP.
The run is saved and read back (D-299 R1); every filled exit is re-priced (R3).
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
from feelies.core.events import (
    Event,
    NBBOQuote,
    OrderAck,
    OrderAckStatus,
    OrderRequest,
    OrderType,
    PositionClosed,
    RiskVerdict,
    Signal,
)
from feelies.core.platform_config import PlatformConfig
from feelies.execution._fill_helpers import STOP_EXIT_REASONS
from feelies.execution.backtest_router import BacktestOrderRouter
from feelies.execution.cost_model import DefaultCostModel
from feelies.harness.backtest_cli import apply_backtest_session_dates_from_cli
from feelies.harness.backtest_prep import prepare_backtest_event_log
from feelies.harness.backtest_runner import (
    DaySource,
    _attach_day_source_provenance,
    _enforce_ingest_event_mix,
    _run_backtest_phases_2_7,
)
from feelies.kernel.macro import MacroState
from feelies.kernel.signal_order_trace import SignalOrderTraceRow
from feelies.storage.cache_replay import CacheReplayError, load_event_log_from_disk_cache
from feelies.storage.memory_event_log import InMemoryEventLog
from tools.exec.config_counter import identity, load_config
from tools.exec.p14e_calibrate import Pricing
from tools.exec.p14e_runs import (
    ConfiguredCostModel,
    SavedRun,
    entries,
    exit_check,
    no_rail,
    open_quantity,
    sample_day_error,
    save_run,
    spread_check,
    tape_quotes,
)

NO_SURCHARGE_REASONS: frozenset[str] = frozenset(
    {"", "SESSION_FLAT", "FAVORABLE_EXCURSION", "HORIZON", "INVALIDATION"}
)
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
_FILL_STATUSES = frozenset({OrderAckStatus.FILLED, OrderAckStatus.PARTIALLY_FILLED})
_REPORTED_DIFFERENCES = 20


class _Halt(Exception):
    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def engine_spec(shipped: Mapping[str, Any], exit_policy: Mapping[str, Any]) -> dict[str, Any]:
    spec = {k: copy.deepcopy(v) for k, v in shipped.items() if k not in _ENGINE_DROPPED_KEYS}
    spec["exit_policy"] = copy.deepcopy(dict(exit_policy))
    return spec


def write_engine_arm(directory: Path, legacy_config: Path, exit_policy: Mapping[str, Any]) -> Path:
    """Engine-arm spec and a config extending ``legacy_config`` by absolute path."""
    config = load_config(legacy_config)
    if len(config.alpha_specs) != 1:
        raise ValueError(f"{legacy_config}: expected exactly one alpha spec")
    shipped = yaml.safe_load(config.alpha_specs[0].read_text(encoding="utf-8"))
    spec = engine_spec(shipped, exit_policy)
    directory.mkdir(parents=True, exist_ok=True)
    spec_path = directory / f"{spec['alpha_id']}.alpha.yaml"
    spec_text = yaml.safe_dump(spec, sort_keys=False, allow_unicode=True)
    spec_path.write_text(spec_text, encoding="utf-8", newline="\n")
    body: dict[str, Any] = {
        "extends": legacy_config.resolve().as_posix(),
        "alpha_specs": [spec_path.resolve().as_posix()],
        **ENGINE_PLATFORM_OVERRIDES,
    }
    path = directory / f"{legacy_config.stem}_engine.yaml"
    path.write_text(yaml.safe_dump(body, sort_keys=False), encoding="utf-8", newline="\n")
    return path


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
    def __init__(self, day: str) -> None:
        self.day = day
        self.orchestrator: Any = None
        self.trace_sink: list[SignalOrderTraceRow] = []
        self.signals: list[Signal] = []
        self.orders: list[OrderRequest] = []
        self.acks: list[OrderAck] = []
        self.verdicts: list[RiskVerdict] = []
        self.closed: list[PositionClosed] = []
        self.quotes: list[int] = []
        self.triggers: dict[str, int] = {}
        self.releases: dict[int, int] = {}

    def __call__(self, event: Event) -> None:
        if isinstance(event, NBBOQuote):
            self.quotes.append(event.sequence)
        elif isinstance(event, OrderRequest):
            self.orders.append(event)
            quote = self.orchestrator._in_flight_quote
            if quote is not None:
                self.triggers[event.order_id] = quote.sequence
        elif isinstance(event, OrderAck):
            self.acks.append(event)
            if event.filled_quantity > 0 and event.status in _FILL_STATUSES and self.quotes:
                self.releases[event.sequence] = self.quotes[-1]
        elif isinstance(event, Signal):
            self.signals.append(event)
        elif isinstance(event, RiskVerdict):
            self.verdicts.append(event)
        elif isinstance(event, PositionClosed):
            self.closed.append(event)


def _factory(recorder: _Recorder):
    def factory(
        config: PlatformConfig,
        event_log: InMemoryEventLog,
        **kwargs: object,
    ) -> tuple[object, PlatformConfig]:
        orchestrator, resolved = build_platform(config, event_log=event_log, **kwargs)
        bounds = orchestrator._trading_session_bounds
        if bounds is None or bounds.session_date.isoformat() != recorder.day:
            found = None if bounds is None else bounds.session_date.isoformat()
            raise _Halt(2, f"session bounds date {found}, run day {recorder.day}")
        sink = kwargs.get("signal_order_trace_sink")
        if isinstance(sink, list):
            recorder.trace_sink = sink
        recorder.orchestrator = orchestrator
        for kind in (NBBOQuote, Signal, OrderRequest, OrderAck, RiskVerdict, PositionClosed):
            orchestrator._bus.subscribe(kind, recorder)
        return orchestrator, resolved

    return factory


def _run_args(cache_dir: Path | None) -> argparse.Namespace:
    return argparse.Namespace(
        trace_signal_orders=True,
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
        cache_dir=None if cache_dir is None else str(cache_dir),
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


def _read_pricing(orchestrator: Any, config: PlatformConfig) -> tuple[Pricing | None, str | None]:
    """D-299 R2: pricing settings from the live router."""
    router = orchestrator._backend.order_router
    if type(router) is not BacktestOrderRouter:
        return None, f"pricing not read: router {type(router).__name__}"
    cost = router._cost_model
    if type(cost) is not DefaultCostModel:
        return None, f"pricing not read: cost model {type(cost).__name__}"
    pricing = Pricing(
        cost_model=ConfiguredCostModel(cost._cfg),
        market_data_latency_ns=config.market_data_latency_ns,
        order_latency_ns=router._latency_ns,
        max_resting_ticks=router._max_resting_ticks,
        market_impact_factor=router._market_impact_factor,
        max_impact_half_spreads=router._max_impact_half_spreads,
        stop_slippage_half_spreads=router._stop_slippage_half_spreads,
        within_l1_impact_factor=router._within_l1_impact_factor,
        permanent_impact_coefficient=router._permanent_impact_coefficient,
        stop_depth_depletion_factor=router._stop_depth_depletion_factor,
    )
    return pricing, None


def _fill_count(acks: Sequence[OrderAck]) -> int:
    return sum(1 for ack in acks if ack.filled_quantity > 0 and ack.status in _FILL_STATUSES)


def _no_trade_run(orchestrator: Any, recorder: _Recorder) -> bool:
    """D-299 R11: READY, kill switch off, no fill."""
    kill_switch = orchestrator.kill_switch
    return (
        orchestrator.macro_state == MacroState.READY
        and (kill_switch is None or not kill_switch.is_active)
        and _fill_count(recorder.acks) == 0
    )


def _parse(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="14E arm runner (D-274, D-280, D-299).")
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--alpha-id", required=True)
    parser.add_argument("--arm", choices=_ARMS, required=True)
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--sample", choices=_SAMPLES, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, default=None)
    return parser.parse_args(argv)


def _run(args: argparse.Namespace) -> int:
    day_error = sample_day_error(args.sample, args.start, args.end)
    if day_error is not None:
        raise _Halt(2, day_error)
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
    config = apply_backtest_session_dates_from_cli(
        config, start_date=args.start, end_date=args.end
    )
    healthy = args.sample != "pre-14E"
    try:
        event_log, ingest, day_meta = load_event_log_from_disk_cache(
            [args.symbol],
            args.start,
            args.end,
            cache_dir=args.cache_dir,
            require_healthy_ingestion_manifests=healthy,
        )
    except CacheReplayError as exc:
        raise _Halt(2, str(exc)) from exc
    if healthy and any(meta.event_count <= 0 for meta in day_meta):
        raise _Halt(2, f"{args.symbol} {args.start}: no events")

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
    recorder = _Recorder(args.start)
    outcome = _run_backtest_phases_2_7(
        _run_args(args.cache_dir),
        event_log,
        ingest,
        day_sources,
        config,
        symbols,
        args.symbol,
        args.start,
        time.monotonic(),
        platform_factory=_factory(recorder),
        prep=prep,
    )
    if outcome.exit_code != 0 and not (
        outcome.exit_code == 2 and _no_trade_run(outcome.orchestrator, recorder)
    ):
        raise _Halt(2, f"backtest exit {outcome.exit_code}")

    orchestrator = outcome.orchestrator
    bounds = orchestrator._trading_session_bounds
    pricing, pricing_stop = _read_pricing(orchestrator, outcome.config)
    published = set(recorder.quotes)
    first = recorder.quotes[0] if recorder.quotes else None
    last = recorder.quotes[-1] if recorder.quotes else None
    skipped: tuple[int, ...] = ()
    if first is not None and last is not None:
        skipped = tuple(
            event.sequence
            for event in prep.event_log.replay()
            if isinstance(event, NBBOQuote)
            and event.symbol == args.symbol
            and first <= event.sequence <= last
            and event.sequence not in published
        )
    run = SavedRun(
        identity=ident,
        alpha_id=args.alpha_id,
        arm=args.arm,
        sample=args.sample,
        symbol=args.symbol,
        day=args.start,
        session_date=bounds.session_date.isoformat(),
        close_ns=bounds.rth_close_ns,
        pricing=pricing,
        signals=tuple(recorder.signals),
        orders=tuple(recorder.orders),
        acks=tuple(recorder.acks),
        verdicts=tuple(recorder.verdicts),
        traces=tuple(recorder.trace_sink),
        closes=tuple(recorder.closed),
        order_triggers=dict(recorder.triggers),
        fill_releases=dict(recorder.releases),
        first_quote=first,
        last_quote=last,
        skipped=skipped,
        published=len(recorder.quotes),
    )
    save_run(out, run)

    stop_reasons = order_type_verdict(run.orders) + reason_verdict(run.orders)
    if pricing_stop is not None:
        stop_reasons.append(pricing_stop)
    left = open_quantity(run)
    if left != 0:
        stop_reasons.append(f"open position at the end of the run: {left} shares")
    differences: dict[str, list[str]] = {}
    entry_count: int | None = None
    if run.pricing is not None:
        quotes = tape_quotes(run, args.cache_dir)
        entry_count = len(entries(run))
        differences["exit re-price"] = exit_check(run, quotes)
        differences["entry spread"] = spread_check(run, quotes)
    reported: list[str] = []
    for kind, items in differences.items():
        if items:
            stop_reasons.append(f"{kind} differences: {len(items)}")
        reported.extend(f"{kind}: {item}" for item in items)
    exits: dict[str, int] = {}
    for item in run.closes:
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
        **order_counts(run.orders),
        "position_closed_exit_reasons": dict(sorted(exits.items())),
        "session_date": run.session_date,
        "trades": _fill_count(run.acks),
        "entries": entry_count,
        "published_quotes": run.published,
        "skipped_quotes": len(run.skipped),
        "no_rail_closes": sum(1 for item in run.closes if no_rail(item)),
        "differences": reported[:_REPORTED_DIFFERENCES],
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
