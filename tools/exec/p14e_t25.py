"""T-25 driver (D-305): plan, run, feasibility, calibrate and power.

plan turns the runnable list into a run list; run launches the arm runner once
per row; feasibility, calibrate and power read the saved runs and their tapes.
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from collections.abc import Iterator, Sequence
from datetime import date
from decimal import Decimal
from pathlib import Path
from types import ModuleType
from typing import Any

import yaml

from feelies.core.events import NBBOQuote, OrderAckStatus, Side
from feelies.core.quote_quality import QuoteQuality, classify
from feelies.forensics.exit_attribution import EpisodeDiff, attribute
from tools.exec.config_counter import identity, load_config
from tools.exec.p14e_calibrate import (
    ADVERSE_SEED,
    CUTOFF_SECONDS,
    QUIET_LIMIT_SECONDS,
    SCALING_SEED,
    TARGET_SEED,
    adverse_table,
    assemble_policy,
    calibrate_adverse,
    calibrate_horizon,
    calibrate_target,
    curve_document,
    curve_ref,
    favorable_table,
    fee_ticks,
    horizon_table,
    sensitivity_pricings,
    spread_scaling,
)
from tools.exec.p14e_runs import (
    SavedRun,
    arm_events,
    entries,
    feasibility_rows,
    load_run,
    tape_quotes,
)
from tools.exec.p14e_stats import cluster_mean, delta_bps, feasibility, pairs, power_gate

_REPO = Path(__file__).resolve().parents[2]
RUNNER = _REPO / "scripts" / "p14e_arm_runner.py"
_ARM_RUNNER = _REPO / "scripts" / "p14e_arm_runner.py"
ARCHETYPES: dict[str, str] = {
    "sig_benign_midcap_v1": "informed_flow_following",
    "sig_kyle_drift_v1": "informed_flow_following",
    "sig_hawkes_burst_v1": "informed_flow_following",
    "sig_inventory_revert_v1": "liquidity_provision",
}
COLUMNS = ("alpha_id", "arm", "config", "identity", "symbol", "day", "out")
_NS = 1_000_000_000
_FILL_STATUSES = frozenset({OrderAckStatus.FILLED, OrderAckStatus.PARTIALLY_FILLED})

Row = dict[str, str]


def _inside_repo(path: Path) -> bool:
    return Path(os.path.normcase(path.resolve())).is_relative_to(os.path.normcase(_REPO))


def _write_json(path: Path, body: Any) -> None:
    text = json.dumps(body, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)
    path.write_bytes((text + "\n").encode("utf-8"))


def read_list(path: Path) -> list[Row]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError(f"{path}: columns {reader.fieldnames}, expected {COLUMNS}")
        return list(reader)


def _spec(config: str) -> dict[str, Any]:
    specs = load_config(Path(config)).alpha_specs
    if len(specs) != 1:
        raise ValueError(f"{config}: expected exactly one alpha spec")
    data: dict[str, Any] = yaml.safe_load(specs[0].read_text(encoding="utf-8"))
    return data


def _result(out: Path) -> dict[str, Any] | None:
    path = out / "result.json"
    if not path.is_file():
        return None
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def _saved(
    rows: Sequence[Row], cache_dir: Path
) -> Iterator[tuple[Row, SavedRun, tuple[NBBOQuote, ...]]]:
    """Each row's CLEAN saved run of the row's identity and, if it has entries, its tape."""
    for row in rows:
        out = Path(row["out"])
        result = _result(out)
        if result is None or result.get("status") != "CLEAN":
            raise ValueError(f"{out}: no CLEAN result.json")
        if result.get("identity") != row["identity"]:
            raise ValueError(f"{out}: result identity is not the row's")
        run = load_run(out)
        quotes = tape_quotes(run, cache_dir) if entries(run) else ()
        yield row, run, quotes


def _plan(args: argparse.Namespace) -> int:
    root = args.runs_root
    if _inside_repo(root):
        print(
            f"--runs-root must resolve outside the repository: {root.resolve()}", file=sys.stderr
        )
        return 2
    configs: dict[str, tuple[str, str]] = {}
    for config in args.config:
        alpha_id = str(_spec(str(config))["alpha_id"])
        if alpha_id in configs:
            print(f"two configs for {alpha_id}", file=sys.stderr)
            return 2
        configs[alpha_id] = (config.resolve().as_posix(), identity(load_config(config)))
    with args.runnable.open(encoding="utf-8", newline="") as handle:
        days = sorted(
            (r["symbol"], r["day"]) for r in csv.DictReader(handle) if r["runnable"] == "True"
        )
    lines = [",".join(COLUMNS)]
    counts: dict[str, int] = {}
    for alpha_id in sorted(configs):
        config, ident = configs[alpha_id]
        for symbol, day in days:
            out = (root.resolve() / alpha_id / args.arm / symbol / day).as_posix()
            lines.append(",".join((alpha_id, args.arm, config, ident, symbol, day, out)))
            counts[alpha_id] = counts.get(alpha_id, 0) + 1
    data = ("\n".join(lines) + "\n").encode("utf-8")
    args.out.write_bytes(data)
    print(f"ROWS={len(lines) - 1}")
    for alpha_id in sorted(configs):
        print(f"{alpha_id}={counts.get(alpha_id, 0)}")
    for alpha_id in sorted(configs):
        print(f"IDENTITY={alpha_id} {configs[alpha_id][1]}")
    print(f"SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


def _runner_argv(row: Row, cache_dir: Path) -> list[str]:
    return [
        sys.executable,
        str(RUNNER),
        "--config",
        row["config"],
        "--alpha-id",
        row["alpha_id"],
        "--arm",
        row["arm"],
        "--symbol",
        row["symbol"],
        "--start",
        row["day"],
        "--end",
        row["day"],
        "--sample",
        "in-sample",
        "--out",
        row["out"],
        "--cache-dir",
        str(cache_dir),
    ]


def _stop(status: Path, code: int, row: Row, reason: str) -> int:
    body: dict[str, Any] = {
        name: row[name] for name in ("alpha_id", "arm", "symbol", "day", "out")
    }
    _write_json(status, {**body, "code": code, "reason": reason})
    print(f"STOP: {reason}", file=sys.stderr)
    return code


def _run(args: argparse.Namespace) -> int:
    rows = read_list(args.list)
    status = args.list.parent / "status.json"
    status.unlink(missing_ok=True)
    counts = dict.fromkeys(("DONE", "SKIPPED", "NO_TRADE"), 0)
    code = 0
    for row in rows:
        out = Path(row["out"])
        if out.exists() and _result(out) is None:
            code = _stop(status, 3, row, f"{row['out']} exists without result.json")
            break
    if code == 0:
        for row in rows:
            out = Path(row["out"])
            result = _result(out)
            if (
                result is not None
                and result.get("status") == "CLEAN"
                and result.get("identity") == row["identity"]
            ):
                counts["SKIPPED"] += 1
            else:
                rc = subprocess.run(
                    _runner_argv(row, args.cache_dir), cwd=_REPO, check=False
                ).returncode
                if rc != 0:
                    code = _stop(status, rc, row, f"arm runner exit {rc}")
                    break
                result = _result(out)
                if result is None:
                    code = _stop(status, 3, row, "arm runner exit 0 without result.json")
                    break
                counts["DONE"] += 1
            if result.get("trades") == 0:
                counts["NO_TRADE"] += 1
    lines: list[str] = []
    for row in rows:
        path = Path(row["out"]) / "config_line.txt"
        if path.is_file():
            line = path.read_text(encoding="utf-8").rstrip("\n")
            if line not in lines:
                lines.append(line)
    text = "".join(f"{line}\n" for line in lines)
    (args.list.parent / "config_lines.txt").write_bytes(text.encode("utf-8"))
    for name, value in counts.items():
        print(f"{name}={value}")
    print(f"STOPPED={1 if code else 0}")
    return code


def half_spreads_bps(run: SavedRun, quotes: Sequence[NBBOQuote]) -> list[float]:
    """D-281 item 8: half-spread in bps of the mid at each entry's last VALID quote at or
    before its release quote."""
    index = {quote.sequence: k for k, quote in enumerate(quotes)}
    found: list[float] = []
    for item in entries(run):
        k = index[item.entry.release_sequence]
        while k >= 0:
            q = quotes[k]
            if classify(q.bid, q.ask, q.bid_size, q.ask_size) is QuoteQuality.VALID:
                break
            k -= 1
        if k < 0:
            raise ValueError(f"{run.symbol} {run.day}: no VALID quote at or before an entry")
        mid = (quotes[k].bid + quotes[k].ask) / 2
        found.append(float((quotes[k].ask - quotes[k].bid) / 2 / mid * 10000))
    return found


def _alphas(rows: Sequence[Row]) -> list[str]:
    return sorted({row["alpha_id"] for row in rows})


def _feasibility(args: argparse.Namespace) -> int:
    rows = [row for row in read_list(args.list) if row["arm"] == "legacy"]
    args.out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {}
    for alpha_id in _alphas(rows):
        mine = [row for row in rows if row["alpha_id"] == alpha_id]
        horizon = int(_spec(mine[0]["config"])["horizon_seconds"])
        found: list[tuple[float, float, date]] = []
        left_out = 0
        half: list[float] = []
        lines = ["symbol,day,signal,forward_bps"]
        for _, run, quotes in _saved(mine, args.cache_dir):
            got, left = feasibility_rows(run, quotes, horizon, CUTOFF_SECONDS * _NS)
            found.extend(got)
            left_out += left
            half.extend(half_spreads_bps(run, quotes))
            lines.extend(
                f"{run.symbol},{day.isoformat()},{value!r},{fwd!r}" for value, fwd, day in got
            )
        mean, lo, hi, days_used, n, passed = feasibility(found)
        strengths = len({abs(value) for value, _, _ in found})
        report[alpha_id] = {
            "horizon_seconds": horizon,
            "mean_ic": mean,
            "lo": lo,
            "hi": hi,
            "days_used": days_used,
            "entries": n,
            "passed": passed,
            "left_out": left_out,
            "strengths": strengths,
            "direction_test": strengths == 1,
            "half_spreads": len(half),
            "delta_bps": delta_bps(half) if half else None,
            "runs": len(mine),
        }
        rows_csv = args.out_dir / f"{alpha_id}.feasibility_rows.csv"
        rows_csv.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        print(f"{alpha_id} PASSED={passed} IC={mean!r} LO={lo!r} ENTRIES={n} LEFT_OUT={left_out}")
    _write_json(args.out_dir / "feasibility.json", report)
    return 0


def _arm_runner_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location("p14e_arm_runner_t25", _ARM_RUNNER)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {_ARM_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def round_trip_fees(run: SavedRun) -> list[Decimal]:
    """D-297: fees per share of each flat-to-flat episode, entry and exit."""
    sides = {order.order_id: order.side for order in run.orders}
    found: list[Decimal] = []
    pos = 0
    fees = Decimal(0)
    qty = 0
    for ack in run.acks:
        if ack.filled_quantity <= 0 or ack.status not in _FILL_STATUSES:
            continue
        signed = ack.filled_quantity if sides[ack.order_id] is Side.BUY else -ack.filled_quantity
        per_share = ack.fees / ack.filled_quantity
        closing = min(abs(pos), abs(signed)) if pos * signed < 0 else 0
        if closing:
            fees += per_share * closing
            if closing == abs(pos):
                found.append(fees / qty)
                fees, qty = Decimal(0), 0
        opening = abs(signed) - closing
        fees += per_share * opening
        qty += opening
        pos += signed
    return found


def _calibration(args: argparse.Namespace) -> dict[str, Any]:
    alpha_id = args.alpha_id
    rows = [r for r in read_list(args.list) if r["alpha_id"] == alpha_id and r["arm"] == "legacy"]
    if not rows:
        raise ValueError(f"no legacy rows for {alpha_id}")
    configs = {row["config"] for row in rows}
    if len(configs) != 1:
        raise ValueError(f"{alpha_id}: {len(configs)} legacy configs")
    if alpha_id not in ARCHETYPES:
        raise ValueError(f"{alpha_id}: no D-274 archetype")
    archetype = ARCHETYPES[alpha_id]
    found = []
    tapes: dict[tuple[str, date], Sequence[NBBOQuote]] = {}
    pricings = []
    fees: list[Decimal] = []
    for _, run, quotes in _saved(rows, args.cache_dir):
        if run.pricing is None:
            raise ValueError(f"{run.symbol} {run.day}: no pricing settings")
        pricings.append(run.pricing)
        found.extend(item.entry for item in entries(run))
        tapes[(run.symbol, date.fromisoformat(run.day))] = quotes
        fees.extend(round_trip_fees(run))
    pricing = pricings[0]
    if any(other != pricing for other in pricings):
        raise ValueError(f"{alpha_id}: the runs' pricing settings differ")
    cutoff = CUTOFF_SECONDS * _NS
    horizon = calibrate_horizon(horizon_table(found, tapes, cutoff))
    if horizon.stop is not None:
        return {
            "status": "STOP",
            "stops": [f"horizon {horizon.stop}"],
            "horizon": dataclasses.asdict(horizon),
        }
    t_ns = horizon.T_seconds * _NS
    table = adverse_table(found, tapes, pricing, t_ns, cutoff)
    variants = {
        name: adverse_table(found, tapes, other, t_ns, cutoff)
        for name, other in sensitivity_pricings(pricing).items()
    }
    adverse = calibrate_adverse(table, variants)
    scaling = None if adverse.band is None else spread_scaling(table, adverse.band)
    fee = fee_ticks(fees)
    target = None
    if archetype == "liquidity_provision":
        quiet = QUIET_LIMIT_SECONDS * _NS
        favorable = favorable_table(found, tapes, pricing, t_ns, cutoff, quiet)
        target = calibrate_target(favorable, fee, table, adverse.centre)
    inputs = {
        "pricing": pricing,
        "T_seconds": horizon.T_seconds,
        "cutoff_seconds": CUTOFF_SECONDS,
        "entries": len(found),
        "days": len({entry.day for entry in found}),
        "seeds": {"adverse": ADVERSE_SEED, "scaling": SCALING_SEED, "target": TARGET_SEED},
    }
    document = curve_document(
        alpha_id,
        horizon=horizon,
        adverse=adverse,
        scaling=scaling,
        target=target,
        fee_round_trip_ticks=fee,
        inputs=inputs,
    )
    stops = [] if adverse.stop is None else [f"adverse {adverse.stop}"]
    if target is not None and target.stop is not None:
        stops.append(f"target {target.stop}")
    if stops:
        return {"status": "STOP", "stops": stops, "curves": json.loads(document)}
    ref = curve_ref(alpha_id, document)
    args.out_dir.joinpath(f"{ref}.json").write_bytes(document)
    policy = assemble_policy(
        archetype=archetype,
        horizon=horizon,
        adverse=adverse,
        target=target,
        fee_round_trip_ticks=fee,
        curve_ref=ref,
    )
    _write_json(args.out_dir / f"{alpha_id}.exit_policy.json", policy)
    directory = args.runs_root / alpha_id / "engine_config"
    engine = _arm_runner_module().write_engine_arm(directory, Path(configs.pop()), policy)
    return {
        "status": "CLEAN",
        "stops": [],
        "curve_ref": ref,
        "exit_policy": policy,
        "engine_config": engine.resolve().as_posix(),
    }


def _calibrate(args: argparse.Namespace) -> int:
    if _inside_repo(args.runs_root):
        print(
            f"--runs-root must resolve outside the repository: {args.runs_root}", file=sys.stderr
        )
        return 2
    args.out_dir.mkdir(parents=True, exist_ok=True)
    try:
        body = _calibration(args)
    except Exception as exc:  # D-305: a raise is a STOP with a written result
        body = {"status": "STOP", "stops": [f"raised: {type(exc).__name__}: {exc}"]}
    body["alpha_id"] = args.alpha_id
    _write_json(args.out_dir / f"{args.alpha_id}.calibration.json", body)
    for stop in body["stops"]:
        print(f"STOP: {stop}", file=sys.stderr)
    if body["status"] == "CLEAN":
        print(f"CURVE_REF={body['curve_ref']}")
        print(f"ENGINE_CONFIG={body['engine_config']}")
        return 0
    return 3


def _power(args: argparse.Namespace) -> int:
    alpha_id = args.alpha_id
    legacy = [
        r
        for r in read_list(args.legacy_list)
        if r["alpha_id"] == alpha_id and r["arm"] == "legacy"
    ]
    engine = {
        (r["symbol"], r["day"]): r
        for r in read_list(args.engine_list)
        if r["alpha_id"] == alpha_id and r["arm"] == "engine"
    }
    diffs: list[EpisodeDiff] = []
    for row, run, quotes in _saved(legacy, args.cache_dir):
        match = engine.get((row["symbol"], row["day"]))
        if match is None:
            raise ValueError(f"{alpha_id} {row['symbol']} {row['day']}: no engine row")
        ((_, other, other_quotes),) = _saved([match], args.cache_dir)
        report = attribute(arm_events(run, quotes), arm_events(other, other_quotes), day_count=1)
        diffs.extend(report.diffs)
    found = pairs(diffs)
    sessions = len({row["day"] for row in legacy})
    per_session = len(found) // sessions
    if per_session == 0:
        raise ValueError(f"{alpha_id}: fewer pairs than sessions")
    estimate = cluster_mean([item.value_bps for item in found], [item.day for item in found])
    delta = json.loads(args.feasibility.read_text(encoding="utf-8"))[alpha_id]["delta_bps"]
    power, passed = power_gate(estimate.se, len(found), per_session, args.oos_sessions, delta)
    classes: dict[str, int] = {}
    for diff in diffs:
        classes[diff.episode_class] = classes.get(diff.episode_class, 0) + 1
    _write_json(
        args.out,
        {
            "alpha_id": alpha_id,
            "pairs": len(found),
            "sessions": sessions,
            "pairs_per_session": per_session,
            "oos_sessions": args.oos_sessions,
            "mean_bps": estimate.mean,
            "se_bps": estimate.se,
            "delta_bps": delta,
            "power": power,
            "passed": passed,
            "classes": classes,
        },
    )
    print(f"POWER={power!r}")
    print(f"PASSED={passed}")
    return 0 if passed else 3


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan", help="the run list from the runnable list")
    plan.add_argument("--runnable", type=Path, required=True)
    plan.add_argument("--config", type=Path, action="append", required=True)
    plan.add_argument("--arm", choices=("legacy", "engine"), required=True)
    plan.add_argument("--runs-root", type=Path, required=True)
    plan.add_argument("--out", type=Path, required=True)
    run = commands.add_parser("run", help="one arm-runner subprocess per row")
    run.add_argument("--list", type=Path, required=True)
    run.add_argument("--cache-dir", type=Path, required=True)
    feas = commands.add_parser("feasibility", help="D-281 items 8 and 10 per alpha")
    feas.add_argument("--list", type=Path, required=True)
    feas.add_argument("--cache-dir", type=Path, required=True)
    feas.add_argument("--out-dir", type=Path, required=True)
    cal = commands.add_parser("calibrate", help="D-294 to D-297 for one alpha")
    cal.add_argument("--list", type=Path, required=True)
    cal.add_argument("--alpha-id", required=True)
    cal.add_argument("--cache-dir", type=Path, required=True)
    cal.add_argument("--out-dir", type=Path, required=True)
    cal.add_argument("--runs-root", type=Path, required=True)
    power = commands.add_parser("power", help="D-281 item 9 for one alpha")
    power.add_argument("--legacy-list", type=Path, required=True)
    power.add_argument("--engine-list", type=Path, required=True)
    power.add_argument("--alpha-id", required=True)
    power.add_argument("--cache-dir", type=Path, required=True)
    power.add_argument("--feasibility", type=Path, required=True)
    power.add_argument("--oos-sessions", type=int, required=True)
    power.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    handlers = {
        "plan": _plan,
        "run": _run,
        "feasibility": _feasibility,
        "calibrate": _calibrate,
        "power": _power,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
