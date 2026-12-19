"""Saved arm runs, exit and spread checks, day rules (D-299, D-300).

One constructed day, SYN 2026-01-07, runs through the arm runner in both arms.
"""

from __future__ import annotations

import copy
import dataclasses
import hashlib
import importlib.util
import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
import yaml

from feelies.core.events import (
    ExitTriggeredPath,
    NBBOQuote,
    OrderAck,
    OrderAckStatus,
    OrderRequest,
    OrderType,
    PositionClosed,
    PositionExtreme,
    PositionFillLeg,
    RiskAction,
    RiskVerdict,
    Side,
    Signal,
    SignalDirection,
    TrendMechanism,
)
from feelies.core.trading_session import et_clock_to_ns
from feelies.execution.cost_model import DefaultCostModel, DefaultCostModelConfig
from feelies.forensics.exit_attribution import ArmEvents, AttributionError, attribute
from feelies.kernel.signal_order_trace import SignalOrderTraceRow
from feelies.storage.disk_event_cache import DiskEventCache
from tools.exec.config_counter import load_config

_REPO = Path(__file__).resolve().parents[2]
_SCRIPT = _REPO / "scripts" / "p14e_arm_runner.py"
_ARM_CONFIG = _REPO / "configs" / "bt_position_legacy_arm.yaml"
_FIXTURE = _REPO / "tests/position_engine/fixtures/sig_position_fixture_v1.alpha.yaml"
_ALPHA = "sig_position_fixture_v1"
_SYMBOL = "SYN"
_DAY = date(2026, 1, 7)
_S = 1_000_000_000


def _load():
    import tools.exec.p14e_runs as runs

    return runs


def _runner():
    spec = importlib.util.spec_from_file_location("p14e_arm_runner", _SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["p14e_arm_runner"] = mod
    spec.loader.exec_module(mod)
    return mod


def _t(clock: str) -> int:
    return et_clock_to_ns(_DAY, clock)


def _tape(last: str) -> list[NBBOQuote]:
    drop = _t("15:52:30")
    quotes: list[NBBOQuote] = []
    t = _t("15:50:00")
    while t <= _t(last):
        bid, ask = ("99.50", "99.52") if t >= drop else ("100.00", "100.02")
        quotes.append(
            NBBOQuote(
                timestamp_ns=t,
                correlation_id=f"q{len(quotes)}",
                sequence=len(quotes) + 1,
                symbol=_SYMBOL,
                bid=Decimal(bid),
                ask=Decimal(ask),
                bid_size=1000,
                ask_size=1000,
                exchange_timestamp_ns=t,
            )
        )
        t += _S
    return quotes


def _cache(root: Path, last: str) -> Path:
    DiskEventCache(root).save(_SYMBOL, _DAY.isoformat(), _tape(last), ingestion_health="HEALTHY")
    return root


def _legacy_config(path: Path, flatten: int = 60) -> Path:
    body = {
        "extends": _ARM_CONFIG.as_posix(),
        "execution_mode": "market",
        "position_manager_urgency_exec": False,
        "session_flatten_seconds_before_close": flatten,
        "session_open_ns": _t("15:50:00"),
        "signal_min_edge_cost_ratio": 1.0,
        "stop_loss_per_share": 0.20,
        "cost_stop_slippage_half_spreads": 3.0,
    }
    path.write_text(yaml.safe_dump(body, sort_keys=False), encoding="utf-8")
    return path


def _engine_policy() -> dict[str, Any]:
    policy = copy.deepcopy(yaml.safe_load(_FIXTURE.read_text(encoding="utf-8"))["exit_policy"])
    policy["horizon"] = {"T_seconds": 60, "cutoff_before_close_seconds": 120}
    return policy


def _argv(config: Path, arm: str, out: Path, cache: Path) -> list[str]:
    day = _DAY.isoformat()
    return [
        "--config",
        str(config),
        "--alpha-id",
        _ALPHA,
        "--arm",
        arm,
        "--symbol",
        _SYMBOL,
        "--start",
        day,
        "--end",
        day,
        "--sample",
        "in-sample",
        "--out",
        str(out),
        "--cache-dir",
        str(cache),
    ]


def _result(out: Path) -> dict[str, Any]:
    return json.loads((out / "result.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def day(tmp_path_factory: pytest.TempPathFactory) -> SimpleNamespace:
    runs = _load()
    runner = _runner()
    root = tmp_path_factory.mktemp("p14e_day")
    cache = _cache(root / "cache", "15:59:59")
    legacy = _legacy_config(root / "legacy.yaml")
    engine = runner.write_engine_arm(root / "engine", legacy, _engine_policy())
    saved: dict[str, Any] = {}
    costs: list[Any] = []
    save, read = runner.save_run, runner._read_pricing

    def keep(directory: Path, run: Any) -> None:
        saved[run.arm] = run
        save(directory, run)

    def spy(orchestrator: Any, config: Any) -> Any:
        costs.append(orchestrator._backend.order_router._cost_model)
        return read(orchestrator, config)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(runner, "save_run", keep)
        patch.setattr(runner, "_read_pricing", spy)
        legacy_code = runner.main(_argv(legacy, "legacy", root / "legacy_out", cache))
        engine_code = runner.main(_argv(engine, "engine", root / "engine_out", cache))
    return SimpleNamespace(
        runs=runs,
        runner=runner,
        cache=cache,
        legacy_config=legacy,
        legacy_out=root / "legacy_out",
        engine_out=root / "engine_out",
        legacy_code=legacy_code,
        engine_code=engine_code,
        saved=saved,
        costs=costs,
    )


def test_codec_round_trip() -> None:
    runs = _load()
    leg = PositionFillLeg(price_cents=10002, quantity=100, timestamp_ns=5, sequence=1)
    extreme = PositionExtreme(
        cents=-5,
        sequence=3,
        valuation_age_ns=7,
        valuation_side_absent=False,
        crossed=False,
        feed_gap_before=True,
    )
    path = ExitTriggeredPath(path="ADVERSE", proposed_price_cents=9950, trigger="touch")
    head = {"timestamp_ns": 1, "correlation_id": "c", "sequence": 2}
    values: list[Any] = [
        Signal(
            **head,
            symbol=_SYMBOL,
            strategy_id=_ALPHA,
            direction=SignalDirection.SHORT,
            strength=0.5,
            edge_estimate_bps=9.0,
            metadata={"manifest_hash": "h", "nested": {"k": (1, Decimal("2.50"), None)}},
            consumed_features=("f",),
            trend_mechanism=TrendMechanism.KYLE_INFO,
        ),
        OrderRequest(
            **head,
            order_id="o",
            symbol=_SYMBOL,
            side=Side.SELL,
            order_type=OrderType.LIMIT,
            quantity=100,
            limit_price=Decimal("99.50"),
            is_short=True,
        ),
        OrderAck(
            **head,
            order_id="o",
            symbol=_SYMBOL,
            status=OrderAckStatus.PARTIALLY_FILLED,
            filled_quantity=50,
            fill_price=Decimal("99.50"),
            fees=Decimal("0.35"),
            cost_bps=Decimal("1.2"),
            request_sequence=3,
            report_received_ns=9,
        ),
        RiskVerdict(
            **head, symbol=_SYMBOL, action=RiskAction.SCALE_DOWN, reason="r", scaling_factor=0.5
        ),
        PositionClosed(
            **head,
            cell_id="cell",
            symbol=_SYMBOL,
            strategy_id=_ALPHA,
            side="LONG",
            declared_archetype="liquidity_provision",
            entry_fills=(leg,),
            exit_fills=(leg,),
            entry_spread_ticks=2,
            horizon_deadline_ns=10,
            drawn_level_ticks=8,
            exit_reason="ADVERSE",
            triggered_paths=(path,),
            proposed_price_cents=9950,
            best=extreme,
            worst=extreme,
            best_clean=None,
            closed_on_stale_data=False,
            exited_on_unusable_data=False,
            lived_through_feed_gap=False,
            first_event_exit=False,
            stop_inside_round_trip=False,
            target_inside_round_trip=False,
            uncalibrated=False,
            supersedes="",
        ),
        SignalOrderTraceRow(
            quote_timestamp_ns=1,
            quote_correlation_id="q",
            quote_sequence=1,
            signal_sequence=2,
            signal_timestamp_ns=1,
            strategy_id=_ALPHA,
            symbol=_SYMBOL,
            signal_direction="LONG",
            trading_intent="ENTRY",
            outcome="NO_ORDER",
            reasons=("x", "y"),
        ),
        DefaultCostModelConfig(stop_slippage_half_spreads=Decimal("3.0")),
        leg,
        extreme,
        path,
        SignalDirection.FLAT,
        TrendMechanism.INVENTORY,
        RiskAction.REJECT,
        Side.BUY,
        OrderType.MARKET,
        OrderAckStatus.REJECTED,
    ]
    for value in values:
        back = runs.decode(json.loads(json.dumps(runs.encode(value))))
        assert back == value and type(back) is type(value), value
    nested = runs.decode(json.loads(json.dumps(runs.encode(values[0])))).metadata["nested"]
    assert type(nested["k"]) is tuple and type(nested["k"][1]) is Decimal
    for bad in (float("nan"), Decimal("NaN")):
        with pytest.raises(ValueError):
            runs.encode(bad)
    with pytest.raises(TypeError):
        runs.encode(_tape("15:50:00")[0])


def test_days_from_manifests(tmp_path: Path) -> None:
    runs = _load()
    quote = _tape("15:50:00")
    cache = DiskEventCache(tmp_path / "a")
    cache.save("APP", "2026-03-02", quote, ingestion_health="HEALTHY")
    cache.save("CROX", "2026-03-02", quote, ingestion_health="DEGRADED")
    cache.save("DIOD", "2026-03-02", [], ingestion_health="HEALTHY")
    cache.save(_SYMBOL, "2026-03-02", quote, ingestion_health="HEALTHY")
    cache.save("APP", "2025-12-24", quote, ingestion_health="HEALTHY")
    (tmp_path / "a" / "APP" / "2026-07-23.manifest.json").write_text("{", encoding="utf-8")
    rows, half = runs.days(tmp_path / "a")
    assert rows == [("APP", "2025-12-24"), ("APP", "2026-03-02")]
    assert half == [("APP", "2025-12-24")]
    DiskEventCache(tmp_path / "b").save("ENSG", "2026-03-03", quote, ingestion_health="HEALTHY")
    manifest = tmp_path / "b" / "ENSG" / "2026-03-03.manifest.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["event_schema_hash"] = "sha256:old"
    manifest.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        runs.days(tmp_path / "b")


def test_runnable_days(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    runs = _load()
    quote = _tape("15:50:00")
    cache = DiskEventCache(tmp_path / "c")
    cache.save("APP", "2026-03-03", quote, ingestion_health="HEALTHY")
    cache.save("APP", "2026-03-04", quote, ingestion_health="HEALTHY")
    cache.save("CROX", "2026-03-04", quote, ingestion_health="HEALTHY")
    cache.save("DIOD", "2026-03-03", quote, ingestion_health="DEGRADED")
    cache.save("DIOD", "2026-03-04", quote, ingestion_health="HEALTHY")
    assert runs.runnable(tmp_path / "c") == [
        ("APP", "2026-03-03", False, "PRIOR_MISSING"),
        ("APP", "2026-03-04", True, ""),
        ("CROX", "2026-03-04", False, "PRIOR_MISSING"),
        ("DIOD", "2026-03-04", False, "PRIOR_NOT_HEALTHY"),
    ]
    out = tmp_path / "runnable.csv"
    assert runs.main(["runnable", "--cache-dir", str(tmp_path / "c"), "--out", str(out)]) == 0
    printed = capsys.readouterr().out.splitlines()
    for line in (
        "RUNNABLE=1",
        "NOT_RUNNABLE=3",
        "PRIOR_MISSING=2",
        "PRIOR_NOT_HEALTHY=1",
        "APP=1",
        "CROX=0",
        "DATES=1",
        f"SHA256={hashlib.sha256(out.read_bytes()).hexdigest()}",
    ):
        assert line in printed, line


def test_legacy_day_saved(day: SimpleNamespace) -> None:
    assert day.legacy_code == 0
    assert _result(day.legacy_out)["status"] == "CLEAN"
    run = day.runs.load_run(day.legacy_out)
    assert [order.reason for order in run.orders] == ["", "STOP_EXIT", "", "SESSION_FLAT"]
    assert [order.strategy_id for order in run.orders if order.reason] == ["", ""]
    assert run == day.saved["legacy"]
    assert run.skipped == ()


def test_session_date(
    day: SimpleNamespace, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    run = day.runs.load_run(day.legacy_out)
    assert run.session_date == "2026-01-07"
    assert run.close_ns == _t("16:00:00")
    monkeypatch.setattr(
        day.runner, "apply_backtest_session_dates_from_cli", lambda config, **_: config
    )
    assert day.runner.main(_argv(day.legacy_config, "legacy", tmp_path / "out", day.cache)) == 2


def test_entries_by_hand(day: SimpleNamespace) -> None:
    run = day.runs.load_run(day.legacy_out)
    quotes = {quote.sequence: quote for quote in day.runs.tape_quotes(run, day.cache)}
    acks = {ack.sequence: ack for ack in run.acks}
    found = day.runs.entries(run)
    # Touch 100.02 and 99.50, plus the platform's within-L1 premium, snapped
    # against the taker.
    expected = [("LONG", "100.03", "15:52:01"), ("SHORT", "99.49", "15:56:01")]
    assert len(found) == len(expected)
    for item, (side, price, release) in zip(found, expected, strict=True):
        ack = acks[item.ack_sequence]
        assert item.entry.side == side
        assert ack.fill_price == Decimal(price)
        assert item.entry.quantity == ack.filled_quantity
        assert item.entry.entry_cost_cents == int(Decimal(price) * 100) * ack.filled_quantity
        assert quotes[item.entry.release_sequence].exchange_timestamp_ns == _t(release)


def test_feasibility_rows(day: SimpleNamespace) -> None:
    run = day.runs.load_run(day.legacy_out)
    quotes = day.runs.tape_quotes(run, day.cache)
    rows, left_out = day.runs.feasibility_rows(run, quotes, 120, 300 * _S)
    assert left_out == 1
    assert len(rows) == 1
    value, forward, row_day = rows[0]
    assert value == 1.0
    assert forward == pytest.approx(float(Decimal("-0.50") / Decimal("100.01") * 10000))
    assert row_day == _DAY


def test_exit_check(day: SimpleNamespace) -> None:
    run = day.runs.load_run(day.legacy_out)
    quotes = day.runs.tape_quotes(run, day.cache)
    assert day.runs.exit_check(run, quotes) == []
    stop = next(order for order in run.orders if order.reason == "STOP_EXIT")
    target = next(ack for ack in run.acks if ack.order_id == stop.order_id and ack.filled_quantity)
    assert target.fill_price is not None
    for change in (
        {"fill_price": target.fill_price + Decimal("0.01")},
        {"fees": target.fees + Decimal("0.01")},
        {"filled_quantity": target.filled_quantity + 1},
    ):
        acks = tuple(
            dataclasses.replace(ack, **change) if ack is target else ack for ack in run.acks
        )
        changed = dataclasses.replace(run, acks=acks)
        assert len(day.runs.exit_check(changed, quotes)) == 1, change


def test_pricing_from_router(day: SimpleNamespace) -> None:
    run = day.runs.load_run(day.legacy_out)
    config = load_config(day.legacy_config)
    pricing = run.pricing
    assert pricing.stop_slippage_half_spreads == 3
    assert pricing.market_data_latency_ns == config.market_data_latency_ns
    assert pricing.order_latency_ns == config.backtest_fill_latency_ns
    assert pricing.max_resting_ticks == config.passive_max_resting_ticks
    original = day.costs[0]
    assert type(original) is DefaultCostModel
    trade = (_SYMBOL, Side.SELL, 100, Decimal("99.50"), Decimal("0.02"))
    assert pricing.cost_model.compute(*trade) == original.compute(*trade)


def test_engine_day(day: SimpleNamespace) -> None:
    assert day.engine_code == 0
    assert _result(day.engine_out)["status"] == "CLEAN"
    run = day.runs.load_run(day.engine_out)
    assert [close.exit_reason for close in run.closes] == ["ADVERSE", "HORIZON"]
    assert [order.reason for order in run.orders if order.reason] == [
        "ADVERSE_EXCURSION",
        "HORIZON",
    ]
    assert [close.entry_spread_ticks for close in run.closes] == [2, 2]
    quotes = day.runs.tape_quotes(run, day.cache)
    assert day.runs.spread_check(run, quotes) == []
    wide = dataclasses.replace(run.closes[0], entry_spread_ticks=3)
    changed = dataclasses.replace(run, closes=(wide, *run.closes[1:]))
    assert len(day.runs.spread_check(changed, quotes)) == 1
    assert day.runs.exit_check(run, quotes) == []


def test_arms_compare(day: SimpleNamespace) -> None:
    legacy = day.runs.load_run(day.legacy_out)
    engine = day.runs.load_run(day.engine_out)
    legacy_quotes = day.runs.tape_quotes(legacy, day.cache)
    engine_arm = day.runs.arm_events(engine, day.runs.tape_quotes(engine, day.cache))
    raw = ArmEvents(
        signals=legacy.signals,
        order_requests=legacy.orders,
        order_acks=legacy.acks,
        risk_verdicts=legacy.verdicts,
        quotes=legacy_quotes,
        position_closed=legacy.closes,
        signal_order_traces=legacy.traces,
    )
    with pytest.raises(AttributionError):
        attribute(raw, engine_arm, day_count=1)
    report = attribute(day.runs.arm_events(legacy, legacy_quotes), engine_arm, day_count=1)
    assert len(report.diffs) == 2
    assert all(diff.episode_class != "UNEXPLAINED" for diff in report.diffs)
    assert [diff.legacy_reason for diff in report.diffs] == ["STOP_EXIT", "SESSION_FLAT"]
    assert [diff.engine_reason for diff in report.diffs] == ["ADVERSE", "HORIZON"]
    assert report.diffs[1].episode_class == "EXIT_CHANGED"


def test_open_position_stops(day: SimpleNamespace, tmp_path: Path) -> None:
    config = _legacy_config(tmp_path / "flatten_0.yaml", flatten=0)
    assert day.runner.main(_argv(config, "legacy", tmp_path / "out", day.cache)) == 3
    result = _result(tmp_path / "out")
    assert result["status"] == "STOP"
    assert any(reason.startswith("open position") for reason in result["stop_reasons"])


def test_no_trade_day(
    day: SimpleNamespace, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cache = _cache(tmp_path / "cache", "15:51:30")
    assert day.runner.main(_argv(day.legacy_config, "legacy", tmp_path / "out", cache)) == 0
    result = _result(tmp_path / "out")
    assert result["status"] == "CLEAN"
    assert result["trades"] == 0
    harness = day.runner._run_backtest_phases_2_7

    def forced(*args: Any, **kwargs: Any) -> Any:
        return dataclasses.replace(harness(*args, **kwargs), exit_code=1)

    monkeypatch.setattr(day.runner, "_run_backtest_phases_2_7", forced)
    assert day.runner.main(_argv(day.legacy_config, "legacy", tmp_path / "forced", cache)) == 2


def test_tape_skips_blocked_quotes(day: SimpleNamespace) -> None:
    run = day.runs.load_run(day.legacy_out)
    full = day.runs.tape_quotes(run, day.cache)
    blocked = (full[10].sequence, full[20].sequence)
    skipping = dataclasses.replace(run, skipped=blocked, published=run.published - 2)
    tape = day.runs.tape_quotes(skipping, day.cache)
    assert [q.sequence for q in tape] == [q.sequence for q in full if q.sequence not in blocked]
    with pytest.raises(ValueError):
        day.runs.tape_quotes(dataclasses.replace(run, published=run.published + 1), day.cache)
