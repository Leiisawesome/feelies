"""T-25 driver (D-305) on constructed data: plan, run, feasibility, calibrate, power.

No 14E data is read: every tape is built here and cached under tmp_path.
"""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest
import yaml

import tools.exec.p14e_t25 as t25
from feelies.core.events import (
    NBBOQuote,
    OrderAck,
    OrderAckStatus,
    OrderRequest,
    OrderType,
    PositionClosed,
    PositionFillLeg,
    Side,
    Signal,
    SignalDirection,
)
from feelies.core.trading_session import et_clock_to_ns
from feelies.execution.cost_model import DefaultCostModelConfig
from feelies.kernel.signal_order_trace import SignalOrderTraceRow
from feelies.storage.disk_event_cache import DiskEventCache
from tools.exec.config_counter import identity, load_config
from tools.exec.p14e_calibrate import Pricing
from tools.exec.p14e_runs import ConfiguredCostModel, SavedRun, save_run
from tools.exec.p14e_stats import delta_bps

_REPO = Path(__file__).resolve().parents[2]
_ARM_CONFIG = _REPO / "configs" / "bt_position_legacy_arm.yaml"
_SPEC = _REPO / "tests/position_engine/fixtures/sig_position_fixture_v1_legacy.alpha.yaml"
_ALPHA = "sig_position_fixture_v1"
_INFORMED = "sig_kyle_drift_v1"
_SYMBOL = "SYN"
_S = 1_000_000_000
_HEADER = "alpha_id,arm,config,identity,symbol,day,out"
_IDENT = "c" * 64
_RUNNER_DAY = date(2026, 1, 7)
_DAYS = [date(2026, 1, d) for d in (5, 6, 7, 8, 9, 12)]
_T_975_DF1 = 12.706204736174698
_T_975_DF7 = 2.3646242515927849


@dataclass(frozen=True)
class _Trade:
    entry: int
    exit_ns: int
    side: str
    entry_price: str
    exit_price: str
    strength: float = 1.0
    entry_fee: str = "0"
    exit_fee: str = "0"
    qty: int = 100


def _t(day: date, clock: str) -> int:
    return et_clock_to_ns(day, clock)


def _quote(t: int, bid: str, ask: str, sequence: int = 0, size: int = 500) -> NBBOQuote:
    return NBBOQuote(
        timestamp_ns=t,
        correlation_id=f"q{sequence}",
        sequence=sequence,
        symbol=_SYMBOL,
        bid=Decimal(bid),
        ask=Decimal(ask),
        bid_size=size,
        ask_size=size,
        exchange_timestamp_ns=t,
    )


def _runner_tape() -> list[NBBOQuote]:
    drop = _t(_RUNNER_DAY, "15:52:30")
    quotes: list[NBBOQuote] = []
    t = _t(_RUNNER_DAY, "15:50:00")
    while t <= _t(_RUNNER_DAY, "15:59:59"):
        bid, ask = ("99.50", "99.52") if t >= drop else ("100.00", "100.02")
        quotes.append(_quote(t, bid, ask, len(quotes) + 1, size=1000))
        t += _S
    return quotes


def _legacy_config(path: Path, flatten: int = 60, spec: Path | None = None) -> Path:
    body: dict[str, Any] = {
        "extends": _ARM_CONFIG.as_posix(),
        "execution_mode": "market",
        "position_manager_urgency_exec": False,
        "session_flatten_seconds_before_close": flatten,
        "session_open_ns": _t(_RUNNER_DAY, "15:50:00"),
        "signal_min_edge_cost_ratio": 1.0,
        "stop_loss_per_share": 0.20,
        "cost_stop_slippage_half_spreads": 3.0,
    }
    if spec is not None:
        body["alpha_specs"] = [spec.as_posix()]
    path.write_text(yaml.safe_dump(body, sort_keys=False), encoding="utf-8")
    return path


def _renamed_spec(directory: Path, alpha: str) -> Path:
    text = _SPEC.read_text(encoding="utf-8")
    renamed = text.replace(f"alpha_id: {_ALPHA}", f"alpha_id: {alpha}", 1)
    assert renamed != text
    path = directory / f"{alpha}.alpha.yaml"
    path.write_text(renamed, encoding="utf-8")
    return path


def _write_list(path: Path, rows: list[tuple[str, ...]]) -> Path:
    lines = [_HEADER, *(",".join(row) for row in rows)]
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    return path


def _row(run: SavedRun, config: Path, out: Path) -> tuple[str, ...]:
    return (
        run.alpha_id,
        run.arm,
        config.resolve().as_posix(),
        run.identity,
        run.symbol,
        run.day,
        out.resolve().as_posix(),
    )


def _saved(
    alpha: str,
    arm: str,
    day: date,
    tape: list[NBBOQuote],
    trades: list[_Trade],
    *,
    pricing: Pricing | None = None,
    closes: bool = False,
) -> SavedRun:
    signals: list[Signal] = []
    traces: list[SignalOrderTraceRow] = []
    orders: list[OrderRequest] = []
    acks: list[OrderAck] = []
    closed: list[PositionClosed] = []
    releases: dict[int, int] = {}
    for k, trade in enumerate(trades):
        t = tape[trade.entry].exchange_timestamp_ns
        long = trade.side == "LONG"
        signals.append(
            Signal(
                timestamp_ns=t,
                correlation_id=f"s{k}",
                sequence=10_000 + k,
                symbol=_SYMBOL,
                strategy_id=alpha,
                direction=SignalDirection.LONG if long else SignalDirection.SHORT,
                strength=trade.strength,
                edge_estimate_bps=10.0,
            )
        )
        traces.append(
            SignalOrderTraceRow(
                quote_timestamp_ns=t,
                quote_correlation_id=f"c{k}",
                quote_sequence=trade.entry,
                signal_sequence=10_000 + k,
                signal_timestamp_ns=t,
                strategy_id=alpha,
                symbol=_SYMBOL,
                signal_direction=trade.side,
                trading_intent="ENTRY",
                outcome="ORDER_SUBMITTED",
                reasons=(),
            )
        )
        legs: list[PositionFillLeg] = []
        sides = (Side.BUY, Side.SELL) if long else (Side.SELL, Side.BUY)
        parts = (
            (f"c{k}", t, trade.entry_price, trade.entry_fee, "", alpha),
            (f"x{k}", trade.exit_ns, trade.exit_price, trade.exit_fee, "STOP_EXIT", ""),
        )
        for n, (correlation, ns, price, fee, reason, strategy) in enumerate(parts):
            order_id = f"{'ex'[n]}{k}"
            orders.append(
                OrderRequest(
                    timestamp_ns=ns,
                    correlation_id=correlation,
                    sequence=20_000 + 2 * k + n,
                    order_id=order_id,
                    symbol=_SYMBOL,
                    side=sides[n],
                    order_type=OrderType.MARKET,
                    quantity=trade.qty,
                    strategy_id=strategy,
                    reason=reason,
                )
            )
            ack_sequence = 30_000 + 2 * k + n
            acks.append(
                OrderAck(
                    timestamp_ns=ns,
                    correlation_id=correlation,
                    sequence=ack_sequence,
                    order_id=order_id,
                    symbol=_SYMBOL,
                    status=OrderAckStatus.FILLED,
                    filled_quantity=trade.qty,
                    fill_price=Decimal(price),
                    fees=Decimal(fee),
                )
            )
            legs.append(
                PositionFillLeg(
                    price_cents=int(Decimal(price) * 100),
                    quantity=trade.qty,
                    timestamp_ns=ns,
                    sequence=ack_sequence,
                )
            )
        releases[30_000 + 2 * k] = trade.entry
        if closes:
            closed.append(
                PositionClosed(
                    timestamp_ns=trade.exit_ns,
                    correlation_id=f"x{k}",
                    sequence=40_000 + k,
                    cell_id=f"cell{k}",
                    symbol=_SYMBOL,
                    strategy_id=alpha,
                    side=trade.side,
                    declared_archetype="informed_flow_following",
                    entry_fills=(legs[0],),
                    exit_fills=(legs[1],),
                    entry_spread_ticks=2,
                    horizon_deadline_ns=0,
                    drawn_level_ticks=0,
                    exit_reason="HORIZON",
                    triggered_paths=(),
                    closed_on_stale_data=False,
                    exited_on_unusable_data=False,
                    lived_through_feed_gap=False,
                    first_event_exit=False,
                    stop_inside_round_trip=False,
                    target_inside_round_trip=False,
                    uncalibrated=False,
                    supersedes="",
                )
            )
    return SavedRun(
        identity=_IDENT,
        alpha_id=alpha,
        arm=arm,
        sample="in-sample",
        symbol=_SYMBOL,
        day=day.isoformat(),
        session_date=day.isoformat(),
        close_ns=_t(day, "16:00:00"),
        pricing=pricing,
        signals=tuple(signals),
        orders=tuple(orders),
        acks=tuple(acks),
        verdicts=(),
        traces=tuple(traces),
        closes=tuple(closed),
        order_triggers={},
        fill_releases=releases,
        first_quote=0,
        last_quote=len(tape) - 1,
        skipped=(),
        published=len(tape),
    )


def _store(root: Path, run: SavedRun, status: str = "CLEAN") -> Path:
    out = root / run.alpha_id / run.arm / run.symbol / run.day
    save_run(out, run)
    result = {"identity": run.identity, "status": status, "trades": len(run.acks)}
    (out / "result.json").write_text(json.dumps(result), encoding="utf-8")
    return out


def _cache_day(cache: Path, day: date, tape: list[NBBOQuote]) -> None:
    DiskEventCache(cache).save(_SYMBOL, day.isoformat(), tape, ingestion_health="HEALTHY")


_STUB = """\
import json
import sys
from pathlib import Path

args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
out = Path(args["--out"])
symbol = args["--symbol"]
with Path(__file__).with_name("calls.txt").open("a", encoding="utf-8") as log:
    log.write(symbol + "\\n")
out.mkdir(parents=True, exist_ok=True)
code = 3 if symbol == "BAD" else 0
line = "  CONFIG:        " + "b" * 64 + " alpha_x legacy in-sample"
(out / "config_line.txt").write_text(line + "\\n", encoding="utf-8")
result = {"identity": "x", "status": "STOP" if code else "CLEAN"}
result["trades"] = 0 if symbol == "ZERO" else 2
(out / "result.json").write_text(json.dumps(result), encoding="utf-8")
sys.exit(code)
"""


def _stub(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    script = tmp_path / "stub" / "stub_runner.py"
    script.parent.mkdir()
    script.write_text(_STUB, encoding="utf-8")
    monkeypatch.setattr(t25, "RUNNER", script)
    return script.with_name("calls.txt")


def _stub_rows(runs: Path, symbols: list[str]) -> list[tuple[str, ...]]:
    config = (runs / "c.yaml").as_posix()
    return [
        ("alpha_x", "legacy", config, "a" * 64, s, "2026-01-07", (runs / s).as_posix())
        for s in symbols
    ]


def _printed(capsys: pytest.CaptureFixture[str]) -> list[str]:
    return capsys.readouterr().out.splitlines()


def test_plan_rows(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    runnable = tmp_path / "runnable.csv"
    runnable.write_text(
        "symbol,day,runnable,reason\n"
        "APP,2026-03-04,True,\n"
        "APP,2026-03-03,False,PRIOR_MISSING\n"
        "CROX,2026-03-02,True,\n"
        "APP,2026-03-02,True,\n",
        encoding="utf-8",
    )
    fixture = _legacy_config(tmp_path / "fixture.yaml")
    other = _legacy_config(tmp_path / "other.yaml", spec=_renamed_spec(tmp_path, "sig_aaa_v1"))
    runs = tmp_path / "runs"
    out = tmp_path / "list.csv"
    argv = ["plan", "--runnable", str(runnable), "--arm", "legacy"]
    argv += ["--config", str(fixture), "--config", str(other)]
    assert t25.main([*argv, "--runs-root", str(runs), "--out", str(out)]) == 0
    idents = {
        "sig_aaa_v1": identity(load_config(other)),
        _ALPHA: identity(load_config(fixture)),
    }
    configs = {"sig_aaa_v1": other, _ALPHA: fixture}
    expected = [_HEADER]
    for alpha in ("sig_aaa_v1", _ALPHA):
        for symbol, day in (("APP", "2026-03-02"), ("APP", "2026-03-04"), ("CROX", "2026-03-02")):
            folder = (runs.resolve() / alpha / "legacy" / symbol / day).as_posix()
            config = configs[alpha].resolve().as_posix()
            expected.append(f"{alpha},legacy,{config},{idents[alpha]},{symbol},{day},{folder}")
    data = out.read_bytes()
    assert data == ("\n".join(expected) + "\n").encode("utf-8")
    printed = _printed(capsys)
    for line in (
        "ROWS=6",
        "sig_aaa_v1=3",
        f"{_ALPHA}=3",
        f"IDENTITY=sig_aaa_v1 {idents['sig_aaa_v1']}",
        f"IDENTITY={_ALPHA} {idents[_ALPHA]}",
        f"SHA256={hashlib.sha256(data).hexdigest()}",
    ):
        assert line in printed, line


def test_plan_refuses_runs_root_in_repo(tmp_path: Path) -> None:
    runnable = tmp_path / "runnable.csv"
    runnable.write_text("symbol,day,runnable,reason\nAPP,2026-03-04,True,\n", encoding="utf-8")
    config = _legacy_config(tmp_path / "fixture.yaml")
    inside = _REPO / "t25_runs_root_probe"
    out = tmp_path / "list.csv"
    argv = ["plan", "--runnable", str(runnable), "--arm", "legacy", "--config", str(config)]
    assert t25.main([*argv, "--runs-root", str(inside), "--out", str(out)]) == 2
    assert not out.exists()
    assert not inside.exists()


def test_run_writes_status_and_config_lines(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    cache = tmp_path / "cache"
    DiskEventCache(cache).save(
        _SYMBOL, _RUNNER_DAY.isoformat(), _runner_tape(), ingestion_health="HEALTHY"
    )
    good = _legacy_config(tmp_path / "good.yaml")
    bad = _legacy_config(tmp_path / "bad.yaml", flatten=0)
    good_id = identity(load_config(good))
    bad_id = identity(load_config(bad))
    assert good_id != bad_id
    runs = tmp_path / "runs"
    day = _RUNNER_DAY.isoformat()
    rows = [
        (_ALPHA, "legacy", good.as_posix(), good_id, _SYMBOL, day, (runs / "good").as_posix()),
        (_ALPHA, "legacy", bad.as_posix(), bad_id, _SYMBOL, day, (runs / "bad").as_posix()),
    ]
    (tmp_path / "work").mkdir()
    listing = _write_list(tmp_path / "work" / "list.csv", rows)
    assert t25.main(["run", "--list", str(listing), "--cache-dir", str(cache)]) == 3
    status = json.loads((listing.parent / "status.json").read_text(encoding="utf-8"))
    assert status["code"] == 3
    assert status["out"] == (runs / "bad").as_posix()
    assert (listing.parent / "config_lines.txt").read_bytes() == (
        f"  CONFIG:        {good_id} {_ALPHA} legacy in-sample\n"
        f"  CONFIG:        {bad_id} {_ALPHA} legacy in-sample\n"
    ).encode("utf-8")
    printed = _printed(capsys)
    for line in ("DONE=1", "SKIPPED=0", "NO_TRADE=0", "STOPPED=1"):
        assert line in printed, line


def test_run_skips_clean_rows(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    calls = _stub(tmp_path, monkeypatch)
    runs = tmp_path / "runs"
    rows = _stub_rows(runs, ["AAA", "BBB", "CCC", "ZERO"])
    made = {"AAA": ("a" * 64, "CLEAN"), "BBB": ("d" * 64, "CLEAN"), "CCC": ("a" * 64, "STOP")}
    for symbol, (ident, status) in made.items():
        (runs / symbol).mkdir(parents=True)
        result = {"identity": ident, "status": status, "trades": 5}
        (runs / symbol / "result.json").write_text(json.dumps(result), encoding="utf-8")
    first = "  CONFIG:        " + "a" * 64 + " alpha_x legacy in-sample"
    (runs / "AAA" / "config_line.txt").write_text(first + "\n", encoding="utf-8")
    listing = _write_list(tmp_path / "list.csv", rows)
    assert t25.main(["run", "--list", str(listing), "--cache-dir", str(tmp_path)]) == 0
    assert calls.read_text(encoding="utf-8").splitlines() == ["BBB", "CCC", "ZERO"]
    stub_line = "  CONFIG:        " + "b" * 64 + " alpha_x legacy in-sample"
    lines = (tmp_path / "config_lines.txt").read_text(encoding="utf-8")
    assert lines == f"{first}\n{stub_line}\n"
    assert not (tmp_path / "status.json").exists()
    printed = _printed(capsys)
    for line in ("DONE=3", "SKIPPED=1", "NO_TRADE=1", "STOPPED=0"):
        assert line in printed, line


def test_run_stops_on_folder_without_result(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    calls = _stub(tmp_path, monkeypatch)
    runs = tmp_path / "runs"
    (runs / "BBB").mkdir(parents=True)
    listing = _write_list(tmp_path / "list.csv", _stub_rows(runs, ["AAA", "BBB"]))
    assert t25.main(["run", "--list", str(listing), "--cache-dir", str(tmp_path)]) == 3
    assert not calls.exists()
    assert not (runs / "AAA").exists()
    status = json.loads((tmp_path / "status.json").read_text(encoding="utf-8"))
    assert status["out"] == (runs / "BBB").as_posix()
    assert "STOPPED=1" in _printed(capsys)


def test_run_stops_on_nonzero_exit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    calls = _stub(tmp_path, monkeypatch)
    runs = tmp_path / "runs"
    listing = _write_list(tmp_path / "list.csv", _stub_rows(runs, ["AAA", "BAD", "CCC"]))
    assert t25.main(["run", "--list", str(listing), "--cache-dir", str(tmp_path)]) == 3
    assert calls.read_text(encoding="utf-8").splitlines() == ["AAA", "BAD"]
    status = json.loads((tmp_path / "status.json").read_text(encoding="utf-8"))
    assert status["code"] == 3
    assert status["out"] == (runs / "BAD").as_posix()
    printed = _printed(capsys)
    for line in ("DONE=1", "SKIPPED=0", "STOPPED=1"):
        assert line in printed, line


# Each entry: release quote at mid 100.00 (half-spread 1 bps), mid at +60 s
# moved by the given bps. Day 1 ranks agree (IC 1); day 2 swaps one pair (IC 0.5).
_DAY1 = [("SHORT", 0.5, "99.89", "99.91"), ("LONG", 0.2, "100.04", "100.06")]
_DAY1 += [("LONG", 0.9, "100.19", "100.21")]
_DAY2 = [("LONG", 0.3, "100.09", "100.11"), ("LONG", 0.6, "100.04", "100.06")]
_DAY2 += [("SHORT", 0.4, "99.96", "99.98")]


def _feasibility_day(
    day: date, moves: list[tuple[str, float, str, str]], late: bool = False
) -> tuple[list[NBBOQuote], list[_Trade]]:
    tape: list[NBBOQuote] = []
    trades: list[_Trade] = []
    starts = [_t(day, "10:00:00") + k * 1000 * _S for k in range(len(moves))]
    if late:
        moves = [*moves, ("LONG", 0.5, "100.00", "100.02")]
        starts.append(_t(day, "16:00:00") - 400 * _S)
    for (side, strength, bid, ask), start in zip(moves, starts, strict=True):
        entry = len(tape)
        for t, b, a in ((start, "99.99", "100.01"), (start + _S, "99.99", "100.01")):
            tape.append(_quote(t, b, a, len(tape)))
        tape.append(_quote(start + 60 * _S, bid, ask, len(tape)))
        price = "100.01" if side == "LONG" else "99.99"
        trades.append(_Trade(entry, start + 90 * _S, side, price, "100.00", strength))
    return tape, trades


def _feasibility(tmp_path: Path, days: list[tuple[date, list[Any], bool]]) -> dict[str, Any]:
    cache = tmp_path / "cache"
    runs = tmp_path / "runs"
    config = _legacy_config(tmp_path / "legacy.yaml")
    rows = []
    for day, moves, late in days:
        tape, trades = _feasibility_day(day, moves, late)
        _cache_day(cache, day, tape)
        run = _saved(_ALPHA, "legacy", day, tape, trades)
        rows.append(_row(run, config, _store(runs, run)))
    listing = _write_list(tmp_path / "list.csv", rows)
    out = tmp_path / "out"
    argv = ["feasibility", "--list", str(listing), "--cache-dir", str(cache)]
    assert t25.main([*argv, "--out-dir", str(out)]) == 0
    data = (out / "feasibility.json").read_bytes()
    assert data.endswith(b"}\n")
    report: dict[str, Any] = json.loads(data)
    return report


def test_feasibility_report(tmp_path: Path) -> None:
    report = _feasibility(tmp_path, [(_DAYS[0], _DAY1, False), (_DAYS[1], _DAY2, True)])
    found = report[_ALPHA]
    assert found["horizon_seconds"] == 120
    assert found["mean_ic"] == pytest.approx(0.75)
    assert found["lo"] == pytest.approx(0.75 - _T_975_DF1 * 0.25)
    assert found["hi"] == pytest.approx(0.75 + _T_975_DF1 * 0.25)
    assert found["days_used"] == 2
    assert found["entries"] == 6
    assert found["left_out"] == 1
    assert found["passed"] is False
    assert found["strengths"] == 6
    assert found["direction_test"] is False
    assert found["delta_bps"] == pytest.approx(0.1)
    rows = (tmp_path / "out" / f"{_ALPHA}.feasibility_rows.csv").read_text(encoding="utf-8")
    assert rows.splitlines()[0] == "symbol,day,signal,forward_bps"
    assert len(rows.splitlines()) == 7


def test_feasibility_one_strength(tmp_path: Path) -> None:
    one = [(side, 0.5, bid, ask) for side, _, bid, ask in _DAY1]
    two = [(side, 0.5, bid, ask) for side, _, bid, ask in _DAY2]
    found = _feasibility(tmp_path, [(_DAYS[0], one, False), (_DAYS[1], two, False)])[_ALPHA]
    assert found["strengths"] == 1
    assert found["direction_test"] is True
    assert found["entries"] == 6


def test_delta_half_spread() -> None:
    day = _DAYS[0]
    t0 = _t(day, "10:00:00")
    points = [
        (t0, "99.99", "100.01"),
        (t0 + 10 * _S, "49.98", "50.02"),
        (t0 + 11 * _S, "50.02", "50.02"),
        (t0 + 20 * _S, "19.98", "20.02"),
    ]
    tape = [_quote(t, bid, ask, k) for k, (t, bid, ask) in enumerate(points)]
    trades = [
        _Trade(0, t0 + 5 * _S, "LONG", "100.01", "100.00"),
        _Trade(2, t0 + 15 * _S, "LONG", "50.02", "50.00"),
        _Trade(3, t0 + 25 * _S, "SHORT", "19.98", "20.00"),
    ]
    run = _saved(_ALPHA, "legacy", day, tape, trades)
    # Half-spread over the mid: 0.01/100.00, 0.02/50.00 (the locked release
    # quote falls back to the VALID one before it), 0.02/20.00.
    found = t25.half_spreads_bps(run, tape)
    assert found == pytest.approx([1.0, 4.0, 10.0])
    assert delta_bps(found) == pytest.approx(0.4)


def _pricing() -> Pricing:
    zero = Decimal("0")
    config = DefaultCostModelConfig(
        commission_per_share=zero,
        taker_exchange_per_share=zero,
        min_commission=zero,
        sell_regulatory_bps=zero,
        finra_taf_per_share=zero,
    )
    return Pricing(
        cost_model=ConfiguredCostModel(config),
        market_data_latency_ns=0,
        order_latency_ns=0,
        max_resting_ticks=50,
        market_impact_factor=Decimal("0.5"),
        max_impact_half_spreads=Decimal("10"),
        stop_slippage_half_spreads=Decimal("1"),
        within_l1_impact_factor=Decimal("0"),
        permanent_impact_coefficient=Decimal("0"),
        stop_depth_depletion_factor=Decimal("1"),
    )


# Spread 10 ticks; long entry at 100.05. Both kinds dip to bid 99.60 at +2 s
# (45 ticks). A winner recovers and is at bid 100.95 by +20 s; a loser falls to
# bid 99.20 (85 ticks) at +5 s and stays there. Mid returns at +20 s: +100 and
# -75 bps, so T = 20 s. Continuation up to 4.5 spreads is positive; from 4.75
# only losers touch, stopping at the deadline price (0 bps): crossing 4.75,
# hi 8.5, band 1, centre 4.75. Fees 0.50 + 0.70 per 100 shares: 2 ticks.
_WINNER = [("99.95", "100.05"), ("99.95", "100.05"), ("99.60", "99.70"), ("99.95", "100.05")]
_WINNER += [("100.95", "101.05"), ("100.95", "101.05"), ("99.95", "100.05")]
_LOSER = [("99.95", "100.05"), ("99.95", "100.05"), ("99.60", "99.70"), ("99.20", "99.30")]
_LOSER += [("99.20", "99.30"), ("99.20", "99.30"), ("99.95", "100.05")]
_OFFSETS = (0, 1, 2, 5, 20, 100, 200)


def _calibration_day(day: date, kinds: str) -> tuple[list[NBBOQuote], list[_Trade]]:
    tape: list[NBBOQuote] = []
    trades: list[_Trade] = []
    for k, kind in enumerate(kinds):
        start = _t(day, "10:00:00") + k * 1000 * _S
        path = _WINNER if kind == "W" else _LOSER
        entry = len(tape)
        for offset, (bid, ask) in zip(_OFFSETS, path, strict=True):
            tape.append(_quote(start + offset * _S, bid, ask, len(tape)))
        exit_price = path[4][0]
        trades.append(
            _Trade(entry, start + 20 * _S, "LONG", "100.05", exit_price, 1.0, "0.50", "0.70")
        )
    return tape, trades


def _calibrate(
    tmp_path: Path, kinds: str, missing: bool = False
) -> tuple[int, Path, Path, Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    cache = tmp_path / "cache"
    runs = tmp_path / "runs"
    config = _legacy_config(tmp_path / "legacy.yaml", spec=_renamed_spec(tmp_path, _INFORMED))
    rows = []
    for day in _DAYS:
        tape, trades = _calibration_day(day, kinds)
        _cache_day(cache, day, tape)
        run = _saved(_INFORMED, "legacy", day, tape, trades, pricing=_pricing())
        out = _store(runs, run)
        rows.append(_row(run, config, out))
    if missing:
        (Path(rows[-1][-1]) / "result.json").unlink()
    listing = _write_list(tmp_path / "list.csv", rows)
    out_dir = tmp_path / "curves"
    root = tmp_path / "engine_runs"
    argv = ["calibrate", "--list", str(listing), "--alpha-id", _INFORMED]
    argv += ["--cache-dir", str(cache), "--out-dir", str(out_dir), "--runs-root", str(root)]
    return t25.main(argv), out_dir, root, config


def test_calibrate_writes_curve_policy_and_engine_config(tmp_path: Path) -> None:
    code, out_dir, root, legacy = _calibrate(tmp_path, "WL" * 5)
    assert code == 0
    (curve,) = sorted(out_dir.glob("p14e_*.json"))
    ref = f"p14e_{_INFORMED}_" + hashlib.sha256(curve.read_bytes()).hexdigest()[:12]
    assert curve.name == f"{ref}.json"
    policy = json.loads((out_dir / f"{_INFORMED}.exit_policy.json").read_text(encoding="utf-8"))
    assert policy["curve_ref"] == ref
    assert policy["archetype"] == "informed_flow_following"
    assert policy["fee_round_trip_ticks"] == 2
    assert policy["horizon"] == {"T_seconds": 20, "cutoff_before_close_seconds": 300}
    adverse = policy["adverse"]
    assert adverse["crossing_spread_multiple"] == 4.75
    assert adverse["centre_spread_multiple"] == 4.75
    assert adverse["band_spread_multiple"] == 1
    assert adverse["hi_spread_multiple"] == 8.5
    assert adverse["lo_spread_multiple"] == 1.5
    assert policy["favorable"]["target_spread_multiple"] == 100
    engine = root / _INFORMED / "engine_config" / "legacy_engine.yaml"
    body = yaml.safe_load(engine.read_text(encoding="utf-8"))
    assert body["extends"] == legacy.resolve().as_posix()
    assert body["stop_loss_pct"] == 0
    spec = yaml.safe_load(Path(body["alpha_specs"][0]).read_text(encoding="utf-8"))
    assert spec["alpha_id"] == _INFORMED
    assert spec["exit_policy"] == policy
    result = json.loads((out_dir / f"{_INFORMED}.calibration.json").read_text(encoding="utf-8"))
    assert result["status"] == "CLEAN"
    assert result["curve_ref"] == ref


def test_calibrate_stop_exits_3(tmp_path: Path) -> None:
    # Losers only: m(h) is -75 bps to 180 s and 0 after, so h* = 240 s with
    # m(h*) = 0: NOT_POSITIVE.
    code, out_dir, root, _ = _calibrate(tmp_path / "a", "LLLLL")
    assert code == 3
    result = json.loads((out_dir / f"{_INFORMED}.calibration.json").read_text(encoding="utf-8"))
    assert result["status"] == "STOP"
    assert result["stops"] == ["horizon NOT_POSITIVE"]
    assert not list(out_dir.glob("p14e_*.json"))
    assert not root.exists()
    code, out_dir, _, _ = _calibrate(tmp_path / "b", "WL" * 5, missing=True)
    assert code == 3
    result = json.loads((out_dir / f"{_INFORMED}.calibration.json").read_text(encoding="utf-8"))
    assert result["status"] == "STOP"
    assert result["stops"][0].startswith("raised: ")


def test_power_report(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    cache = tmp_path / "cache"
    runs = tmp_path / "runs"
    config = _legacy_config(tmp_path / "legacy.yaml")
    # Entry 100 @ 100.00; legacy exits flat at 100.00 (0 bps), the engine
    # 30 s later at the listed price: pairs 10, 30 on day 1 and 0, 20 on day 2.
    # Mean 15; CR1 se = sqrt(2 * (10^2 + 10^2) / 4^2) = 5.
    engine_exits = {_DAYS[0]: ("100.10", "100.30"), _DAYS[1]: ("100.00", "100.20")}
    legacy_rows = []
    engine_rows = []
    for day, prices in engine_exits.items():
        tape: list[NBBOQuote] = []
        legacy: list[_Trade] = []
        engine: list[_Trade] = []
        for k, price in enumerate(prices):
            start = _t(day, "10:00:00") + k * 600 * _S
            entry = len(tape)
            for offset in (0, 30, 60):
                tape.append(_quote(start + offset * _S, "99.99", "100.01", len(tape)))
            legacy.append(_Trade(entry, start + 30 * _S, "LONG", "100.00", "100.00"))
            engine.append(_Trade(entry, start + 60 * _S, "LONG", "100.00", price))
        _cache_day(cache, day, tape)
        run = _saved(_ALPHA, "legacy", day, tape, legacy)
        legacy_rows.append(_row(run, config, _store(runs, run)))
        run = _saved(_ALPHA, "engine", day, tape, engine, closes=True)
        engine_rows.append(_row(run, config, _store(runs, run)))
    legacy_list = _write_list(tmp_path / "legacy.csv", legacy_rows)
    engine_list = _write_list(tmp_path / "engine.csv", engine_rows)
    feasibility = tmp_path / "feasibility.json"
    feasibility.write_text(json.dumps({_ALPHA: {"delta_bps": 10.0}}), encoding="utf-8")
    out = tmp_path / "power.json"

    def power(sessions: int) -> int:
        argv = ["power", "--legacy-list", str(legacy_list), "--engine-list", str(engine_list)]
        argv += ["--alpha-id", _ALPHA, "--cache-dir", str(cache)]
        argv += ["--feasibility", str(feasibility), "--oos-sessions", str(sessions)]
        return t25.main([*argv, "--out", str(out)])

    # 2 pairs per session x 8 sessions: se_oos = 5 * sqrt(4 / 16) = 2.5.
    assert power(8) == 0
    found = json.loads(out.read_text(encoding="utf-8"))
    assert found["pairs"] == 4
    assert found["sessions"] == 2
    assert found["pairs_per_session"] == 2
    assert found["mean_bps"] == pytest.approx(15.0)
    assert found["se_bps"] == pytest.approx(5.0)
    assert found["delta_bps"] == 10.0
    expected = 0.5 * math.erfc(-(10.0 / 2.5 - _T_975_DF7) / math.sqrt(2.0))
    assert found["power"] == pytest.approx(expected, rel=1e-6)
    assert found["passed"] is True
    # 2 sessions: se_oos = 5, t with 1 degree of freedom; power far below 0.80.
    assert power(2) == 3
    assert json.loads(out.read_text(encoding="utf-8"))["passed"] is False
    capsys.readouterr()
