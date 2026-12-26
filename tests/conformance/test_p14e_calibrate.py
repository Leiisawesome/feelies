"""Constructed-data checks for the phase-14E calibrators and policy assembly (D-294 to D-297)."""

from __future__ import annotations

import dataclasses
import hashlib
import json
from datetime import date, timedelta
from decimal import Decimal
from fractions import Fraction
from typing import Any

import pytest

from feelies.alpha.layer_validator import LayerValidator
from feelies.alpha.loader import AlphaLoader
from feelies.bus.event_bus import EventBus
from feelies.core.clock import SimulatedClock
from feelies.core.events import (
    DeRiskRequirement,
    NBBOQuote,
    OrderAckStatus,
    OrderRequest,
    OrderType,
    Side,
    SlicePositionUpdate,
)
from feelies.core.exit_policy import (
    AdversePolicy,
    ExitPolicy,
    FavorablePolicy,
    HorizonPolicy,
    resolve_levels,
)
from feelies.core.identifiers import SequenceGenerator
from feelies.core.quote_quality import classify
from feelies.execution.backtest_router import BacktestOrderRouter
from feelies.execution.cost_model import DefaultCostModel, DefaultCostModelConfig, ZeroCostModel
from feelies.portfolio.mark_rail import MarkRail
from feelies.position.engine import PositionEngine

_SYMBOL = "SYN"
_DAY0 = date(2026, 3, 2)
_MS = 1_000_000
_S = 1_000_000_000
_T0 = 1_000 * _S
_HOURS = 3_600 * _S


def _load():
    import tools.exec.p14e_calibrate as cal

    return cal


def _quote(seq: int, t_ns: int, bid: str, ask: str, size: int = 500) -> NBBOQuote:
    return NBBOQuote(
        timestamp_ns=t_ns,
        correlation_id=f"q{seq}",
        sequence=seq,
        symbol=_SYMBOL,
        bid=Decimal(bid),
        ask=Decimal(ask),
        bid_size=size,
        ask_size=size,
        exchange_timestamp_ns=t_ns,
    )


def _tape(points: list[tuple[int, str, str]]) -> list[NBBOQuote]:
    return [_quote(k + 1, t, bid, ask) for k, (t, bid, ask) in enumerate(points)]


def _mirror(points: list[tuple[int, str, str]]) -> list[tuple[int, str, str]]:
    def flip(price: str) -> str:
        return str(Decimal("20.00") - Decimal(price))

    return [(t, flip(ask), flip(bid)) for t, bid, ask in points]


def _entry(
    cal: Any,
    *,
    side: str = "LONG",
    qty: int = 100,
    price: str = "100.00",
    fill_ns: int = _T0,
    release: int = 1,
    close_ns: int = _T0 + 10 * _HOURS,
    day: date = _DAY0,
) -> Any:
    return cal.Entry(
        symbol=_SYMBOL,
        day=day,
        side=side,
        quantity=qty,
        entry_cost_cents=int(Decimal(price) * 100) * qty,
        fill_ts_ns=fill_ns,
        release_sequence=release,
        close_ns=close_ns,
    )


def _zero_fees() -> DefaultCostModel:
    zero = Decimal("0")
    return DefaultCostModel(
        DefaultCostModelConfig(
            commission_per_share=zero,
            taker_exchange_per_share=zero,
            min_commission=zero,
            sell_regulatory_bps=zero,
            finra_taf_per_share=zero,
        )
    )


def _pricing(
    cal: Any,
    *,
    cost: Any = None,
    md: int = 0,
    order: int = 0,
    stop: str = "1",
    depletion: str = "1",
    impact: str = "0.5",
    within: str = "0",
    permanent: str = "0",
    resting: int = 50,
) -> Any:
    return cal.Pricing(
        cost_model=ZeroCostModel() if cost is None else cost,
        market_data_latency_ns=md,
        order_latency_ns=order,
        max_resting_ticks=resting,
        market_impact_factor=Decimal(impact),
        max_impact_half_spreads=Decimal("10"),
        stop_slippage_half_spreads=Decimal(stop),
        within_l1_impact_factor=Decimal(within),
        permanent_impact_coefficient=Decimal(permanent),
        stop_depth_depletion_factor=Decimal(depletion),
    )


def _days(n: int) -> list[date]:
    return [_DAY0 + timedelta(days=k) for k in range(n)]


def _rows(
    cal: Any,
    *,
    zero: str,
    top: str,
    n: int = 40,
    days: int = 8,
    s: int = 10,
    noise: float = 0.0,
    grid: Any = None,
) -> list[Any]:
    grid = cal.ADVERSE_GRID if grid is None else grid
    calendar = _days(days)
    rows = []
    for k in range(n):
        d = k % days
        shift = noise if d % 2 else -noise
        values = tuple(
            float(Fraction(zero) - x) + shift if x <= Fraction(top) else None for x in grid
        )
        rows.append(cal.TouchRow(calendar[d], s, values))
    return rows


def _table(cal: Any, rows: list[Any], grid: Any = None) -> Any:
    grid = cal.ADVERSE_GRID if grid is None else grid
    return cal.TouchTable(grid, tuple(rows), dict.fromkeys(cal.EXCLUSIONS, 0), 0)


def _horizon(cal: Any, fn: Any, noise: float = 0.0, per_day: int = 3) -> Any:
    rows = []
    for d, day in enumerate(_days(8)):
        shift = noise if d % 2 else -noise
        for _ in range(per_day):
            values = tuple(fn(h, d) + shift for h in cal.H_GRID_SECONDS)
            rows.append(cal.HorizonRow(day, values))
    return cal.HorizonTable(cal.H_GRID_SECONDS, tuple(rows))


def _policy(*, centre: float, target: float, fee: int = 1) -> ExitPolicy:
    return ExitPolicy(
        archetype="liquidity_provision",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=fee,
        horizon=HorizonPolicy(T_ns=600 * _S, cutoff_before_close_ns=300 * _S),
        adverse=AdversePolicy(
            blind_limit_ns=30 * _S,
            centre_spread_multiple=centre,
            band_spread_multiple=0.0,
            lo_spread_multiple=1.5,
            hi_spread_multiple=40.0,
        ),
        favorable=FavorablePolicy(
            form="fixed", quiet_limit_ns=5 * _S, target_spread_multiple=target
        ),
    )


def _engine_decision(
    policy: ExitPolicy, tape: list[NBBOQuote], side: str, qty: int, price: str
) -> str:
    bus = EventBus()
    clock = SimulatedClock(0)
    engine = PositionEngine(
        bus, SequenceGenerator(thread_safe=False), {"alpha": policy}, clock=clock
    )
    engine.attach()
    rail = MarkRail(SequenceGenerator(thread_safe=False))
    decided: list[DeRiskRequirement] = []
    bus.subscribe(DeRiskRequirement, decided.append)
    signed = qty if side == "LONG" else -qty
    for index, quote in enumerate(tape):
        clock.set_time(quote.exchange_timestamp_ns)
        quality = classify(quote.bid, quote.ask, quote.bid_size, quote.ask_size)
        bus.publish(rail.on_quote(quote, quality=quality))
        if index == 0:
            bus.publish(
                SlicePositionUpdate(
                    timestamp_ns=quote.exchange_timestamp_ns,
                    correlation_id="fill",
                    sequence=1,
                    source_layer="kernel",
                    symbol=_SYMBOL,
                    strategy_id="alpha",
                    order_id="entry",
                    fill_price=Decimal(price),
                    fill_quantity=signed,
                    fill_ack_sequence=1,
                    fill_timestamp_ns=quote.exchange_timestamp_ns,
                    quantity=signed,
                    avg_entry_price=Decimal(price),
                )
            )
    assert decided
    return decided[0].correlation_id


def _router_feed(
    tape: list[NBBOQuote],
    orders: dict[int, OrderRequest],
    *,
    md: int,
    order: int,
    cost: Any,
    resting: int = 50,
    stop: str = "1",
    depletion: str = "1",
    within: str = "0",
    permanent: str = "0",
) -> list[Any]:
    clock = SimulatedClock(0)
    router = BacktestOrderRouter(
        clock,
        order,
        cost_model=cost,
        market_impact_factor=Decimal("0.5"),
        max_impact_half_spreads=Decimal("10"),
        stop_slippage_half_spreads=Decimal(stop),
        within_l1_impact_factor=Decimal(within),
        permanent_impact_coefficient=Decimal(permanent),
        stop_depth_depletion_factor=Decimal(depletion),
        max_resting_ticks=resting,
    )
    for index, quote in enumerate(tape):
        clock.set_time(quote.exchange_timestamp_ns + md)
        router.on_quote(quote)
        if index in orders:
            router.submit(orders[index], triggering_quote=quote)
    return router.poll_acks()


def _request(index: int, side: Side, qty: int, reason: str) -> OrderRequest:
    return OrderRequest(
        timestamp_ns=0,
        correlation_id=f"c{index}",
        sequence=index,
        order_id=f"o{index}",
        symbol=_SYMBOL,
        side=side,
        order_type=OrderType.MARKET,
        quantity=qty,
        reason=reason,
    )


def _grid_index(cal: Any, multiple: str, grid: Any = None) -> int:
    grid = cal.ADVERSE_GRID if grid is None else grid
    return list(grid).index(Fraction(multiple))


_TEN_TAPE = [
    (_T0, "99.95", "100.05"),
    (_T0 + 1 * _S, "99.95", "100.05"),
    (_T0 + 2 * _S, "99.80", "99.90"),
    (_T0 + 60 * _S, "99.95", "100.05"),
]


def test_horizon_peak_recovered() -> None:
    cal = _load()
    result = cal.calibrate_horizon(_horizon(cal, lambda h, d: 10 - abs(h - 120) / 30, 0.1))
    assert result.peak_seconds == 120
    assert result.T_seconds == 120
    assert result.stop is None


def test_horizon_flat_takes_shorter() -> None:
    cal = _load()
    levels = {60: 4.8, 90: 4.9, 120: 5.0}
    result = cal.calibrate_horizon(_horizon(cal, lambda h, d: levels.get(h, 1.0), 1.0))
    assert result.peak_seconds == 120
    assert result.T_seconds == 60


def test_horizon_stops() -> None:
    cal = _load()
    rising = cal.calibrate_horizon(_horizon(cal, lambda h, d: h / 100))
    assert rising.peak_seconds == 900
    assert rising.stop == "PEAK_AT_END"
    negative = cal.calibrate_horizon(_horizon(cal, lambda h, d: -1 - h / 1000))
    assert negative.peak_seconds == 10
    assert negative.stop == "NOT_POSITIVE"


def test_horizon_alternate_days() -> None:
    cal = _load()

    def shape(h: int, d: int) -> float:
        return 10 - abs(h - (60 if d % 2 == 0 else 300)) / 30

    result = cal.calibrate_horizon(_horizon(cal, shape))
    assert result.alternate_T_seconds == (60, 300)
    assert result.alternate_steps_apart == 5
    assert result.alternate_flagged is True


def test_forward_return_by_hand() -> None:
    cal = _load()
    tape = _tape(
        [
            (_T0, "99.95", "100.05"),
            (_T0 + 5 * _S, "100.05", "100.15"),
            (_T0 + 8 * _S, "100.30", "100.30"),
        ]
    )
    tapes = {(_SYMBOL, _DAY0): tape}
    table = cal.horizon_table(
        [_entry(cal, side="LONG"), _entry(cal, side="SHORT")], tapes, 300 * _S
    )
    long_row, short_row = table.rows
    assert long_row.returns_bps[0] == pytest.approx(10.0)
    assert short_row.returns_bps[0] == pytest.approx(-10.0)
    assert all(value == pytest.approx(10.0) for value in long_row.returns_bps)
    stepped = _tape(
        [
            (_T0, "99.95", "100.05"),
            (_T0 + 5 * _S, "100.05", "100.15"),
            (_T0 + 12 * _S, "100.15", "100.25"),
            (_T0 + 25 * _S, "100.25", "100.35"),
        ]
    )
    row = cal.horizon_table([_entry(cal)], {(_SYMBOL, _DAY0): stepped}, 300 * _S).rows[0]
    assert list(row.returns_bps[:4]) == pytest.approx([10.0, 20.0, 20.0, 30.0])


def test_forward_return_censoring() -> None:
    cal = _load()
    tape = _tape([(_T0, "99.95", "100.05"), (_T0 + 5 * _S, "100.05", "100.15")])
    tapes = {(_SYMBOL, _DAY0): tape}
    entry = _entry(cal, close_ns=_T0 + 330 * _S)
    table = cal.horizon_table([entry], tapes, 300 * _S)
    counted = [value is not None for value in table.rows[0].returns_bps]
    assert counted == [True, True, True] + [False] * 11
    assert cal.horizon_n(table) == (1, 1, 1) + (0,) * 11


def test_reprice_matches_router() -> None:
    cal = _load()
    md = 5 * _MS
    order = 10 * _MS
    points = []
    for k in range(60):
        t = _T0 + k * 10 * _MS + (5 * _MS if k % 2 else 0)
        bid = Decimal("50.00") + Decimal("0.01") * ((k * 7) % 13)
        ask = bid + Decimal("0.02") + Decimal("0.01") * (k % 3)
        points.append((t, bid, ask, 100 + (k % 5) * 50, 150 + (k % 4) * 50))
    tape = [
        NBBOQuote(
            timestamp_ns=t,
            correlation_id=f"q{k}",
            sequence=k + 1,
            symbol=_SYMBOL,
            bid=bid,
            ask=ask,
            bid_size=bid_size,
            ask_size=ask_size,
            exchange_timestamp_ns=t,
        )
        for k, (t, bid, ask, bid_size, ask_size) in enumerate(points)
    ]
    reasons = ("", "ADVERSE_EXCURSION", "HORIZON", "FAVORABLE_EXCURSION")
    decisions = [k for k in range(45) if k % 3 != 2]
    orders: dict[int, OrderRequest] = {}
    for n, k in enumerate(decisions):
        side = Side.BUY if n % 2 == 0 else Side.SELL
        qty = 600 if n == 7 else 100 + (n % 3) * 50
        orders[k] = _request(k, side, qty, reasons[n % 4])
    cost = DefaultCostModel()
    settings = {"stop": "2", "depletion": "2", "within": "0.1", "permanent": "0.2"}
    acks = _router_feed(tape, orders, md=md, order=order, cost=cost, **settings)
    assert len(decisions) >= 20
    assert not [ack for ack in acks if ack.status is OrderAckStatus.REJECTED]
    pricing = _pricing(cal, cost=cost, md=md, order=order, **settings)
    for k, request in orders.items():
        expected = tuple(
            (ack.fill_price, ack.filled_quantity, ack.fees)
            for ack in acks
            if ack.order_id == request.order_id
            and ack.status in (OrderAckStatus.FILLED, OrderAckStatus.PARTIALLY_FILLED)
        )
        priced = cal.reprice(k, request.side, request.quantity, request.reason, tape, pricing)
        assert priced is not None
        assert priced.retries == 0
        assert priced.fills == expected
    assert len([a for a in acks if a.status is OrderAckStatus.PARTIALLY_FILLED]) >= 1


def test_reprice_retries() -> None:
    cal = _load()
    locked = _tape(
        [
            (_T0, "10.00", "10.02"),
            (_T0 + 10 * _MS, "10.01", "10.01"),
            (_T0 + 20 * _MS, "10.03", "10.05"),
            (_T0 + 30 * _MS, "10.04", "10.06"),
            (_T0 + 40 * _MS, "10.04", "10.06"),
        ]
    )
    priced = cal.reprice(0, Side.BUY, 100, "", locked, _pricing(cal, order=10 * _MS))
    assert priced is not None
    assert priced.retries == 1
    assert priced.fills == ((Decimal("10.06"), 100, Decimal("0")),)
    acks = _router_feed(
        locked[:2],
        {0: _request(0, Side.BUY, 100, "")},
        md=0,
        order=10 * _MS,
        cost=ZeroCostModel(),
    )
    assert [a.status for a in acks if a.order_id == "o0"][-1] is OrderAckStatus.REJECTED
    timeout = _tape(
        [
            (_T0, "9.98", "10.00"),
            (_T0 + 10 * _MS, "9.98", "10.00"),
            (_T0 + 20 * _MS, "9.98", "10.00"),
            (_T0 + 30 * _MS, "9.97", "9.99"),
            (_T0 + 200 * _MS, "9.90", "9.92"),
        ]
    )
    pricing = _pricing(cal, order=100 * _MS, resting=2)
    priced = cal.reprice(0, Side.SELL, 100, "", timeout, pricing)
    assert priced is not None
    assert priced.retries == 1
    assert priced.fills == ((Decimal("9.97"), 100, Decimal("0")),)
    acks = _router_feed(
        timeout[:3],
        {0: _request(0, Side.SELL, 100, "")},
        md=0,
        order=100 * _MS,
        cost=ZeroCostModel(),
        resting=2,
    )
    assert [a.status for a in acks if a.order_id == "o0"][-1] is OrderAckStatus.REJECTED


_ADVERSE_POINTS = [
    (_T0 + k * _S, bid, ask)
    for k, (bid, ask) in enumerate(
        [
            ("9.95", "10.05"),
            ("9.95", "10.05"),
            ("9.93", "10.03"),
            ("9.90", "10.00"),
            ("9.88", "9.98"),
            ("9.84", "9.94"),
            ("9.75", "9.75"),
            ("9.80", "9.90"),
            ("9.79", "9.89"),
            ("9.70", "9.80"),
            ("9.65", "9.75"),
        ]
    )
] + [(_T0 + 600 * _S, "9.66", "9.76")]

_FAVORABLE_POINTS = [
    (_T0 + k * _S, bid, ask)
    for k, (bid, ask) in enumerate(
        [
            ("9.95", "10.05"),
            ("9.95", "10.05"),
            ("10.05", "10.15"),
            ("10.10", "10.20"),
            ("10.15", "10.25"),
            ("10.25", "10.25"),
            ("10.18", "10.28"),
            ("10.21", "10.31"),
            ("10.27", "10.37"),
            ("10.31", "10.41"),
        ]
    )
] + [(_T0 + 600 * _S, "10.30", "10.40")]


def test_adverse_touch_matches_engine() -> None:
    cal = _load()
    for side in ("LONG", "SHORT"):
        points = _ADVERSE_POINTS if side == "LONG" else _mirror(_ADVERSE_POINTS)
        tape = _tape(points)
        entry = _entry(cal, side=side, price="10.00")
        table = cal.adverse_table(
            [entry], {(_SYMBOL, _DAY0): tape}, _pricing(cal), 600 * _S, 300 * _S
        )
        (row,) = table.rows
        assert row.spread_ticks == 10
        for centre in (1.5, 2.0, 3.25):
            step = row.touch(max(1, int(Fraction(repr(centre)) * 10)))
            assert step is not None
            decided = _engine_decision(
                _policy(centre=centre, target=100.0), tape, side, 100, "10.00"
            )
            assert decided == f"q{step.quote_sequence}", (side, centre)


def test_continuation_by_hand() -> None:
    cal = _load()
    tapes = {(_SYMBOL, _DAY0): _tape(_TEN_TAPE)}
    k = _grid_index(cal, "2")
    plain = cal.adverse_table(
        [_entry(cal)], tapes, _pricing(cal, cost=_zero_fees()), 60 * _S, 300 * _S
    )
    assert plain.rows[0].spread_ticks == 10
    assert plain.rows[0].continuation[k] == pytest.approx(15.0)
    surcharged = cal.adverse_table(
        [_entry(cal)], tapes, _pricing(cal, cost=_zero_fees(), stop="2"), 60 * _S, 300 * _S
    )
    assert surcharged.rows[0].continuation[k] == pytest.approx(20.0)


def test_latency_prices_stop_late() -> None:
    cal = _load()
    tape = _tape(
        [
            (_T0, "99.95", "100.05"),
            (_T0 + 1 * _S, "99.95", "100.05"),
            (_T0 + 2 * _S, "99.80", "99.90"),
            (_T0 + 2 * _S + 30 * _MS, "99.77", "99.87"),
            (_T0 + 3 * _S, "99.80", "99.90"),
            (_T0 + 60 * _S, "99.95", "100.05"),
            (_T0 + 61 * _S, "99.95", "100.05"),
        ]
    )
    pricing = _pricing(cal, cost=_zero_fees(), md=20 * _MS, order=30 * _MS)
    table = cal.adverse_table([_entry(cal)], {(_SYMBOL, _DAY0): tape}, pricing, 60 * _S, 300 * _S)
    assert table.rows[0].continuation[_grid_index(cal, "2")] == pytest.approx(18.0)


def test_exclusions_counted() -> None:
    cal = _load()
    days = _days(4)
    tapes = {
        (_SYMBOL, days[0]): _tape(
            [
                (_T0, "10.00", "10.00"),
                (_T0 + 1 * _S, "10.00", "10.00"),
                (_T0 + 60 * _S, "9.99", "10.01"),
            ]
        ),
        (_SYMBOL, days[1]): _tape([(_T0, "99.95", "100.05"), (_T0 + 1 * _S, "99.95", "100.05")]),
        (_SYMBOL, days[2]): _tape(
            [
                (_T0, "99.95", "100.05"),
                (_T0 + 1 * _S, "99.95", "100.05"),
                (_T0 + 60 * _S, "100.00", "100.00"),
            ]
        ),
        (_SYMBOL, days[3]): _tape(_TEN_TAPE),
    }
    entries = [_entry(cal, day=day) for day in days]
    table = cal.adverse_table(entries, tapes, _pricing(cal), 60 * _S, 300 * _S)
    assert table.excluded == {"ZERO_SPREAD": 1, "NO_DEADLINE_QUOTE": 1, "NO_FILL": 1}
    assert len(table.rows) == 1


def test_crossing_band_centre() -> None:
    cal = _load()
    first = cal.calibrate_adverse(_table(cal, _rows(cal, zero="3", top="4")))
    assert (first.crossing, first.band, first.centre, first.hi) == (3, 1, 3, 4)
    assert first.moved is False
    assert first.stop is None
    second = cal.calibrate_adverse(_table(cal, _rows(cal, zero="1.5", top="4")))
    assert second.crossing == Fraction(3, 2)
    assert second.centre == 2
    assert second.moved is True
    third = cal.calibrate_adverse(_table(cal, _rows(cal, zero="3", top="8", noise=2.0)))
    assert third.interval == (2, 4)
    assert (third.crossing, third.band, third.centre) == (3, 2, 3)


def test_adverse_stops() -> None:
    cal = _load()
    assert cal.calibrate_adverse(_table(cal, _rows(cal, zero="4", top="4"))).stop == (
        "BAND_ABOVE_HI"
    )
    assert cal.calibrate_adverse(_table(cal, _rows(cal, zero="9", top="4"))).stop == (
        "CROSSING_ABOVE_HI"
    )
    assert cal.calibrate_adverse(_table(cal, _rows(cal, zero="3", top="4", n=29))).stop == (
        "NO_SUPPORT"
    )
    four_days = _rows(cal, zero="3", top="4", n=40, days=4)
    assert cal.calibrate_adverse(_table(cal, four_days)).stop == "NO_SUPPORT"


def test_premium_by_hand() -> None:
    cal = _load()
    tape = _tape(
        [
            (_T0, "99.95", "100.05"),
            (_T0 + 1 * _S, "99.95", "100.05"),
            (_T0 + 2 * _S, "99.90", "100.00"),
            (_T0 + 3 * _S, "99.80", "99.90"),
            (_T0 + 60 * _S, "99.95", "100.05"),
        ]
    )
    table = cal.adverse_table(
        [_entry(cal)], {(_SYMBOL, _DAY0): tape}, _pricing(cal), 60 * _S, 300 * _S
    )
    assert [step.ticks for step in table.rows[0].steps] == [5, 10, 20]
    value, counted = cal.premium(table, Fraction(2), Fraction(1))
    assert value == pytest.approx(6 / 11 * 15.0)
    assert counted == 0
    narrow = _table(cal, [cal.TouchRow(_DAY0, 1, ())])
    assert cal.premium(narrow, Fraction(5, 2), Fraction(2))[1] == 1
    assert cal.premium(narrow, Fraction(2), Fraction(1))[1] == 0


def _three(cal: Any, zeros: tuple[str, str, str], counts: tuple[int, int, int]) -> Any:
    rows = []
    for zero, n, s in zip(zeros, counts, (4, 10, 20), strict=True):
        rows.extend(_rows(cal, zero=zero, top="8", n=n, s=s))
    return _table(cal, rows)


def test_spread_scaling_holds() -> None:
    cal = _load()
    for zeros in (("3", "3", "3"), ("3", "3", "3.75")):
        table = _three(cal, zeros, (40, 40, 40))
        band = cal.calibrate_adverse(table).band
        result = cal.spread_scaling(table, band)
        assert [t.crossing for t in result.terciles] == [Fraction(z) for z in zeros]
        assert result.rejected is False


def test_spread_scaling_rejected() -> None:
    cal = _load()
    table = _three(cal, ("3", "3", "6"), (40, 40, 40))
    result = cal.spread_scaling(table, cal.calibrate_adverse(table).band)
    assert [t.crossing for t in result.terciles] == [3, 3, 6]
    assert result.rejected is True


def test_spread_tercile_not_testable() -> None:
    cal = _load()
    table = _three(cal, ("3", "3", "3"), (60, 40, 20))
    result = cal.spread_scaling(table, cal.calibrate_adverse(table).band)
    assert [t.testable for t in result.terciles] == [True, True, False]
    assert result.rejected is False


def test_favorable_touch_matches_engine() -> None:
    cal = _load()
    for side in ("LONG", "SHORT"):
        points = _FAVORABLE_POINTS if side == "LONG" else _mirror(_FAVORABLE_POINTS)
        tape = _tape(points)
        entry = _entry(cal, side=side, price="10.00")
        table = cal.favorable_table(
            [entry], {(_SYMBOL, _DAY0): tape}, _pricing(cal), 600 * _S, 300 * _S, 5 * _S
        )
        (row,) = table.rows
        assert row.spread_ticks == 10
        for target in (2.0, 3.0):
            step = row.touch(int(target * 10))
            assert step is not None
            decided = _engine_decision(
                _policy(centre=20.0, target=target), tape, side, 100, "10.00"
            )
            assert decided == f"q{step.quote_sequence}", (side, target)


def test_target_and_stops() -> None:
    cal = _load()
    grid = cal.FAVORABLE_GRID

    def target(zero: str, n: int = 40) -> Any:
        rows = _rows(cal, zero=zero, top="4", n=n, grid=grid)
        return cal.calibrate_target(_table(cal, rows, grid), 1)

    found = target("3")
    assert found.target == 3
    assert found.stop is None
    assert target("1").stop == "TARGET_INSIDE"
    assert target("25").stop == "NO_CROSSING"
    assert target("3", n=29).stop == "NO_SUPPORT"


def test_target_disarmed() -> None:
    cal = _load()
    grid = cal.FAVORABLE_GRID
    wide = _rows(cal, zero="2", top="4", n=40, grid=grid)
    for narrow_n, stop in ((10, "DISARMED"), (2, None)):
        narrow = _rows(cal, zero="2", top="4", n=narrow_n, s=1, grid=grid)
        result = cal.calibrate_target(_table(cal, wide + narrow, grid), 1)
        assert result.target == 2
        assert result.disarmed_share == pytest.approx(narrow_n / (40 + narrow_n))
        assert result.stop == stop


def test_sensitivity_never_chooses() -> None:
    cal = _load()
    table = _table(cal, _rows(cal, zero="3", top="8"))
    variants = {
        "no_surcharge": _table(cal, _rows(cal, zero="5", top="8")),
        "latency_x2": _table(cal, _rows(cal, zero="3.25", top="8")),
    }
    plain = cal.calibrate_adverse(table)
    reported = cal.calibrate_adverse(table, variants)
    assert dataclasses.replace(reported, variants=()) == plain
    assert [(v.name, v.crossing, v.flagged) for v in reported.variants] == [
        ("latency_x2", Fraction(13, 4), False),
        ("no_surcharge", Fraction(5), True),
    ]
    low = _table(cal, _rows(cal, zero="1.25", top="8"))
    moved = cal.calibrate_adverse(
        low, {"far": _table(cal, _rows(cal, zero="2.5", top="8")), "same": low}
    )
    assert moved.crossing == Fraction(5, 4)
    assert moved.centre == 2
    assert moved.moved is True
    assert [(v.name, v.crossing, v.flagged) for v in moved.variants] == [
        ("far", Fraction(5, 2), True),
        ("same", Fraction(5, 4), False),
    ]


def test_sensitivity_pricings_fields() -> None:
    cal = _load()
    base = _pricing(cal, cost=_zero_fees(), md=20 * _MS, order=50 * _MS, stop="3", depletion="2")
    variants = cal.sensitivity_pricings(base)
    assert set(variants) == {"no_surcharge", "latency_x2"}
    assert variants["no_surcharge"] == dataclasses.replace(
        base, stop_slippage_half_spreads=Decimal(1), stop_depth_depletion_factor=Decimal(1)
    )
    assert variants["latency_x2"] == dataclasses.replace(
        base, market_data_latency_ns=40 * _MS, order_latency_ns=100 * _MS
    )


def _assembled(cal: Any) -> tuple[Any, Any, Any]:
    horizon = cal.calibrate_horizon(_horizon(cal, lambda h, d: 10 - abs(h - 120) / 30, 0.1))
    adverse = cal.calibrate_adverse(_table(cal, _rows(cal, zero="3", top="4")))
    grid = cal.FAVORABLE_GRID
    target = cal.calibrate_target(_table(cal, _rows(cal, zero="3", top="4", grid=grid), grid), 2)
    return horizon, adverse, target


def test_assembled_policy_loads() -> None:
    cal = _load()
    horizon, adverse, target = _assembled(cal)
    blocks = {
        "informed_flow_following": cal.assemble_policy(
            archetype="informed_flow_following",
            horizon=horizon,
            adverse=adverse,
            target=None,
            fee_round_trip_ticks=2,
            curve_ref="p14e_sig_a_000000000000",
        ),
        "liquidity_provision": cal.assemble_policy(
            archetype="liquidity_provision",
            horizon=horizon,
            adverse=adverse,
            target=target,
            fee_round_trip_ticks=2,
            curve_ref="p14e_sig_b_000000000000",
        ),
    }
    expected = {"informed_flow_following": 1000, "liquidity_provision": 30}
    for archetype, block in blocks.items():
        for value in (*block["adverse"].values(), *block["favorable"].values()):
            if isinstance(value, float) and value != block["adverse"]["premium_bps"]:
                assert (Fraction(repr(value)) * 4).denominator == 1
        LayerValidator()._check_exit_policy({"exit_policy": block}, "t24b")
        policy = AlphaLoader()._parse_exit_policy_block(block, "t24b")
        assert policy is not None
        assert policy.horizon.T_ns == 120 * _S
        assert resolve_levels(policy, 10)[:3] == (30, 10, expected[archetype])
    assert cal.fee_ticks([Decimal("0.012"), Decimal("0.013"), Decimal("0.020")]) == 2
    assert cal.fee_ticks([Decimal("0.001")]) == 1


def test_curve_file_names_itself() -> None:
    cal = _load()
    horizon, adverse, target = _assembled(cal)

    inputs = {"T_seconds": 120, "days": 8}

    def build(fee: int, recorded: dict[str, Any]) -> bytes:
        return cal.curve_document(
            "sig_b",
            horizon=horizon,
            adverse=adverse,
            scaling=None,
            target=target,
            fee_round_trip_ticks=fee,
            inputs=recorded,
        )

    first = build(2, inputs)
    assert first == build(2, inputs)
    assert first.endswith(b"\n") and not first.endswith(b"\n\n")
    assert json.loads(first)["inputs"] == inputs
    ref = cal.curve_ref("sig_b", first)
    assert ref == "p14e_sig_b_" + hashlib.sha256(first).hexdigest()[:12]
    assert cal.curve_ref("sig_b", build(3, inputs)) != ref
    assert cal.curve_ref("sig_b", build(2, {**inputs, "days": 9})) != ref
    assert ref.encode("utf-8") not in first
    assert hashlib.sha256(first).hexdigest()[:12].encode("ascii") not in first
