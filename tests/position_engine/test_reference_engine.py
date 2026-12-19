"""Contract-derived tests for the reference engine. Independent of the battery."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction

import pytest

from feelies.bus.event_bus import EventBus
from feelies.core.events import (
    DeRiskRequirement,
    GateDecision,
    MarkRailUpdate,
    NBBOQuote,
    OrderAck,
    OrderAckStatus,
    PositionClosed,
    PositionSnapshot,
    RailOrientation,
    Side,
    Signal,
    SignalDirection,
    SlicePositionUpdate,
)
from feelies.core.identifiers import SequenceGenerator
from tests.position_engine.reference.rail import ReferenceRail
from feelies.core.exit_policy import AdversePolicy, ExitPolicy, FavorablePolicy, HorizonPolicy
from feelies.core.identifiers import SequenceGenerator
from tests.position_engine.reference.engine import PositionEngine

_A = 30_000_000_000
_Q = 5_000_000_000


def _policy(
    *,
    form: str = "fixed",
    target: int | None = 4,
    centre: int = 11,
    band: int = 0,
    giveback: float | None = None,
    fee: int = 0,
    t_ns: int = 16_000_000_000_000,
    blind: int = _A,
    quiet: int = _Q,
) -> ExitPolicy:
    return ExitPolicy(
        archetype="liquidity_provision" if form == "fixed" else "informed_flow_following",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=fee,
        horizon=HorizonPolicy(T_ns=t_ns, cutoff_before_close_ns=1),
        adverse=AdversePolicy(
            centre_ticks=centre,
            band_ticks=band,
            lo_ticks=2,
            hi_ticks=20,
            blind_limit_ns=blind,
        ),
        favorable=FavorablePolicy(
            form=form,
            quiet_limit_ns=quiet,
            target_ticks=target,
            giveback_spread_multiple=giveback,
        ),
    )


def _orient(
    *,
    paying: int | None = 10_001,
    valuation: int | None = 10_000,
    worst: int | None = 10_000,
    forced: int | None = 10_000,
    dwelled: int | None = 10_000,
    paying_absent: int = 0,
    valuation_absent: int = 0,
    absent: bool = False,
    clean: bool = True,
) -> RailOrientation:
    return RailOrientation(
        paying_mark_cents=paying,
        valuation_mark_cents=valuation,
        worst_side_mark_cents=worst,
        forced_exit_mark_cents=forced,
        dwelled_exit_mark_cents=dwelled,
        paying_size=100,
        valuation_size=100,
        paying_age_ns=0,
        valuation_age_ns=0,
        paying_absent_for_ns=paying_absent,
        valuation_absent_for_ns=valuation_absent,
        paying_side_absent=absent,
        valuation_side_absent=absent,
        dwell_window_clean=clean,
    )


def _rail(
    sequence: int,
    timestamp_ns: int,
    orient: RailOrientation | None = None,
    *,
    crossed: bool = False,
    quiet: int = 0,
    gap: bool = False,
    warmed: bool = True,
) -> MarkRailUpdate:
    side = orient if orient is not None else _orient()
    return MarkRailUpdate(
        timestamp_ns=timestamp_ns,
        correlation_id=f"q-{sequence}",
        sequence=sequence,
        symbol="SYN",
        quote_sequence=sequence,
        event_timestamp_ns=timestamp_ns,
        long=side,
        short=side,
        symbol_quiet_ns=quiet,
        locked=False,
        crossed=crossed,
        feed_gap_before=gap,
        warmed_up=warmed,
    )


def _slice(
    sequence: int,
    timestamp_ns: int,
    *,
    order_id: str,
    price: str,
    fill_quantity: int,
    quantity: int,
    strategy_id: str = "sig",
) -> SlicePositionUpdate:
    return SlicePositionUpdate(
        timestamp_ns=timestamp_ns,
        correlation_id=f"fill-{sequence}",
        sequence=sequence,
        symbol="SYN",
        strategy_id=strategy_id,
        order_id=order_id,
        fill_price=Decimal(price),
        fill_quantity=fill_quantity,
        fill_ack_sequence=sequence,
        fill_timestamp_ns=timestamp_ns,
        quantity=quantity,
        avg_entry_price=Decimal(price),
    )


class _Log:
    def __init__(self, bus: EventBus) -> None:
        self.events: list[object] = []
        bus.subscribe_all(self.events.append)


def _engine(
    policy: ExitPolicy | None = None,
    *,
    gate_order: tuple[str, ...] = ("ADVERSE", "FAVORABLE"),
) -> tuple[EventBus, PositionEngine, _Log]:
    bus = EventBus()
    engine = PositionEngine(
        bus,
        SequenceGenerator(stream="position", thread_safe=False),
        policies={"sig": policy if policy is not None else _policy()},
        gate_order=gate_order,
    )
    engine.attach()
    return bus, engine, _Log(bus)


def _of(log: _Log, kind: type[object]) -> list[object]:
    return [event for event in log.events if type(event) is kind]


def test_band_draw_and_cell_id() -> None:
    """contracts.md §2:191 cell_id; §9:433-437 L = (centre - B//2) + (h mod (B+1))."""
    bus, _engine_obj, log = _engine(_policy(band=4, centre=11))
    bus.publish(_rail(7, 1_000))
    bus.publish(_slice(8, 1_000, order_id="entry", price="100.01", fill_quantity=10, quantity=10))
    bus.publish(_rail(9, 2_000))
    snap = _of(log, PositionSnapshot)[0]
    assert isinstance(snap, PositionSnapshot)
    assert snap.cell_id == "SYN|sig|1000|LONG"
    digest = hashlib.sha256(b"SYN|sig|1000|LONG").digest()[:8]
    level = (11 - 4 // 2) + (int.from_bytes(digest, "big") % 5)
    adverse = [row for row in _of(log, GateDecision) if isinstance(row, GateDecision)]
    assert adverse[0].drawn_level_ticks == level


@pytest.mark.parametrize(
    ("field", "paying_absent", "valuation_absent", "quiet"),
    (
        ("paying", _A + 1, 0, 0),
        ("valuation", 0, _A + 1, 0),
        ("quiet", 0, 0, _A + 1),
    ),
)
def test_blind_is_strictly_greater_than_a(
    field: str, paying_absent: int, valuation_absent: int, quiet: int
) -> None:
    """contracts.md §9:427-429 BLIND iff paying, valuation, or quiet absence is > A."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    under = _orient(paying_absent=paying_absent - 1, valuation_absent=max(valuation_absent - 1, 0))
    if field == "quiet":
        under = _orient()
        bus.publish(_rail(3, 2_000, under, quiet=_A))
    else:
        bus.publish(_rail(3, 2_000, under, quiet=0))
    held = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "ADVERSE"
    ]
    assert held[-1].outcome == "hold"
    over = _orient(
        paying_absent=paying_absent, valuation_absent=valuation_absent, absent=field != "quiet"
    )
    bus.publish(_rail(4, 3_000, over, quiet=quiet))
    fired = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "ADVERSE"
    ]
    assert fired[-1].outcome == "fire"
    assert fired[-1].reason == "BLIND"


def test_favorable_tokens_in_order() -> None:
    """contracts.md §9:430-432 six tokens, reason is the first, suppressions keeps all."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    blocked = _orient(valuation=None, dwelled=None, absent=True, clean=False)
    bus.publish(_rail(3, 2_000, blocked, crossed=True, quiet=_Q + 1, gap=True, warmed=False))
    favorable = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "FAVORABLE"
    ]
    assert favorable[-1].outcome == "suppressed"
    assert favorable[-1].suppressions == (
        "VALUATION_SIDE_ABSENT",
        "CROSSED",
        "FEED_GAP",
        "DWELL_NOT_CLEAN",
        "NOT_WARMED_UP",
        "SYMBOL_QUIET",
    )
    assert favorable[-1].reason == "VALUATION_SIDE_ABSENT"


def test_extremes_seed_on_the_first_clean_reading() -> None:
    """contracts.md §2:225-228 seed on the first CLEAN reading, never at zero, else None."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    dirty = _orient(absent=True)
    bus.publish(_rail(3, 2_000, dirty, crossed=True))
    first = _of(log, PositionSnapshot)[-1]
    assert isinstance(first, PositionSnapshot)
    assert first.best is None and first.worst is None and first.best_clean is None
    bus.publish(
        _rail(4, 3_000, _orient(valuation=10_050, worst=10_050, forced=10_050, dwelled=10_050))
    )
    seeded = _of(log, PositionSnapshot)[-1]
    assert isinstance(seeded, PositionSnapshot)
    assert seeded.move_now_cents is not None and seeded.move_now_cents != 0
    assert seeded.best is not None and seeded.best.cents == seeded.move_now_cents
    assert seeded.worst is not None and seeded.worst.cents == seeded.move_now_cents
    assert seeded.best_clean is not None and seeded.best_clean.cents == seeded.move_now_cents


def test_giveback_r_floors_at_one() -> None:
    """contracts.md §3:325 and §9:438-440 R = max(1, floor(k * spread)); k = Fraction(repr)."""
    bus, _engine_obj, log = _engine(_policy(form="trailing", target=None, giveback=0.1))
    bus.publish(_rail(1, 1_000, _orient(paying=10_003, valuation=10_000)))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.03", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _orient(paying=10_003, valuation=10_000)))
    row = [
        item
        for item in _of(log, GateDecision)
        if isinstance(item, GateDecision) and item.gate == "FAVORABLE"
    ][-1]
    assert row.reference_ticks == max(1, int(Fraction(repr(0.1)) * 3))
    assert row.reference_ticks == 1


def test_precedence_picks_adverse_and_the_worst_price() -> None:
    """contracts.md §2:259-273 ADVERSE > HORIZON > INVALIDATION > FAVORABLE; price is the worst."""
    bus, engine, log = _engine(_policy(form="trailing", target=None, giveback=2, t_ns=1_000))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=10, quantity=10))
    bus.publish(
        _rail(3, 1_500, _orient(valuation=11_000, worst=11_000, forced=11_000, dwelled=11_000))
    )
    bus.publish(
        Signal(
            timestamp_ns=1_600,
            correlation_id="flat",
            sequence=1,
            symbol="SYN",
            strategy_id="sig",
            direction=SignalDirection.FLAT,
            strength=0.0,
            edge_estimate_bps=0.0,
        )
    )
    bus.publish(
        _rail(4, 3_000, _orient(valuation=9_000, worst=9_000, forced=9_000, dwelled=9_000))
    )
    requirement = _of(log, DeRiskRequirement)[0]
    assert isinstance(requirement, DeRiskRequirement)
    bus.publish(
        _slice(
            5, 3_000, order_id=requirement.order_id, price="90.00", fill_quantity=-10, quantity=0
        )
    )
    closed = _of(log, PositionClosed)
    assert len(closed) == 1
    assert isinstance(closed[0], PositionClosed)
    names = [path.path for path in closed[0].triggered_paths]
    assert names[0] == "ADVERSE"
    assert "HORIZON" in names and "INVALIDATION" in names and "FAVORABLE" in names
    assert closed[0].exit_reason == "ADVERSE"
    prices = [path.proposed_price_cents for path in closed[0].triggered_paths]
    assert closed[0].proposed_price_cents == min(prices)
    requirements = _of(log, DeRiskRequirement)
    assert len(requirements) == 1
    del engine


def test_one_requirement_and_escalation_noop() -> None:
    """contracts.md §2:157-163 one requirement; a higher EXITING path is ESCALATION_NOOP."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(
        _rail(3, 2_000, _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100))
    )
    assert len(_of(log, DeRiskRequirement)) == 1
    bus.publish(
        _rail(4, 3_000, _orient(valuation=9_000, worst=9_000, forced=9_000, dwelled=9_000))
    )
    assert len(_of(log, DeRiskRequirement)) == 1
    adverse = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "ADVERSE"
    ]
    assert adverse[-1].outcome == "ESCALATION_NOOP"


def test_partial_exit_reduces_the_next_snapshot() -> None:
    """contracts.md §2:164-167 an EXITING fill reduces open quantity on the next snapshot."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=10, quantity=10))
    bus.publish(
        _rail(3, 2_000, _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100))
    )
    requirement = _of(log, DeRiskRequirement)[0]
    assert isinstance(requirement, DeRiskRequirement)
    bus.publish(
        _slice(
            5,
            2_000,
            order_id=requirement.order_id,
            price="101.00",
            fill_quantity=-4,
            quantity=6,
        )
    )
    bus.publish(
        _rail(6, 3_000, _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100))
    )
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.state == "EXITING"
    assert snap.size == 6
    assert _of(log, PositionClosed) == []


def test_same_order_extends_and_scale_in_is_refused() -> None:
    """contracts.md §2:197-201 same entry order accumulates; a different order is refused."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=4, quantity=4))
    bus.publish(_slice(3, 1_100, order_id="entry", price="100.01", fill_quantity=6, quantity=10))
    bus.publish(_slice(4, 1_200, order_id="other", price="100.01", fill_quantity=5, quantity=15))
    bus.publish(_rail(5, 2_000))
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.size == 10
    assert snap.entry_cost_cents == 10001 * 10


def test_sign_flip_closes_the_overlap_and_births_the_excess() -> None:
    """contracts.md §2:168-170 EXTERNAL:SIGN_FLIP for the overlap; excess births the new cell."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=4, quantity=4))
    bus.publish(_slice(3, 1_500, order_id="flip", price="100.00", fill_quantity=-7, quantity=-3))
    closed = _of(log, PositionClosed)
    assert len(closed) == 1
    assert isinstance(closed[0], PositionClosed)
    assert closed[0].exit_reason == "EXTERNAL:SIGN_FLIP"
    assert closed[0].exit_fills[0].quantity == 4
    bus.publish(_rail(4, 2_000))
    born = [row for row in _of(log, PositionSnapshot) if isinstance(row, PositionSnapshot)]
    assert born[-1].side == "SHORT"
    assert born[-1].size == 3
    assert born[-1].cell_id.endswith("|SHORT")


def test_subcent_price_raises() -> None:
    """contracts.md §9:480-482 a non-whole-cent price raises."""
    bus, _engine_obj, _log = _engine()
    bus.publish(_rail(1, 1_000))
    with pytest.raises(ValueError):
        bus.publish(
            _slice(2, 1_000, order_id="entry", price="100.001", fill_quantity=1, quantity=1)
        )


def test_none_marks_produce_none_moves() -> None:
    """contracts.md §2:216-217 a move is None exactly when its mark is None (D-99, D-100)."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000, _orient()))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _orient(valuation=None, worst=None, forced=10_000, dwelled=None)))
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.move_now_cents is None
    assert snap.move_worst_cents is None
    assert snap.move_forced_cents is not None
    assert snap.best is None


def test_requirement_order_id_and_reducing_side() -> None:
    """contracts.md §2:289-291 order_id is cell_id|EXIT|1; LONG sells (D-98, D-106)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=2, quantity=2))
    bus.publish(
        _rail(3, 2_000, _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100))
    )
    requirement = _of(log, DeRiskRequirement)[0]
    assert isinstance(requirement, DeRiskRequirement)
    assert requirement.order_id == "SYN|sig|1000|LONG|EXIT|1"
    assert requirement.side is Side.SELL
    assert requirement.source_layer == "POSITION"
    assert requirement.quantity == 2


def test_end_of_tape_and_missing_exit_side() -> None:
    """contracts.md §2:172-180 and §2:178-180 END_OF_TAPE; no usable side yields None and stale."""
    bus, engine, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    engine.finalize()
    closed = _of(log, PositionClosed)
    assert len(closed) == 1
    assert isinstance(closed[0], PositionClosed)
    assert closed[0].exit_reason == "END_OF_TAPE"
    assert closed[0].proposed_price_cents == 10_000
    assert _of(log, DeRiskRequirement) == []
    bus2, engine2, log2 = _engine()
    bus2.publish(
        _rail(
            1,
            1_000,
            _orient(
                paying=None, valuation=None, worst=None, forced=None, dwelled=None, absent=True
            ),
        )
    )
    bus2.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    engine2.finalize()
    stale = _of(log2, PositionClosed)[0]
    assert isinstance(stale, PositionClosed)
    assert stale.proposed_price_cents is None
    assert stale.closed_on_stale_data is True


def test_gate_order_does_not_change_published_events() -> None:
    """contracts.md §8:405-407 reversed gate order publishes the same events."""

    def run(order: tuple[str, ...]) -> list[tuple[object, ...]]:
        bus, _engine_obj, log = _engine(gate_order=order)
        bus.publish(_rail(1, 1_000))
        bus.publish(
            _slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1)
        )
        bus.publish(_rail(3, 2_000))
        found: list[tuple[object, ...]] = []
        for event in log.events:
            if type(event) is PositionSnapshot and isinstance(event, PositionSnapshot):
                found.append(("snap", event.cell_id, event.move_now_cents, event.sequence))
            elif type(event) is GateDecision and isinstance(event, GateDecision):
                found.append((event.gate, event.outcome, event.reason, event.sequence))
        return found

    assert run(("ADVERSE", "FAVORABLE")) == run(("FAVORABLE", "ADVERSE"))


def test_one_snapshot_per_rail_event() -> None:
    """contracts.md §2:248-250 and D-103 at most one snapshot per (cell, rail event)."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000))
    bus.publish(_rail(4, 3_000))
    keys = [
        (row.cell_id, row.rail_sequence)
        for row in _of(log, PositionSnapshot)
        if isinstance(row, PositionSnapshot)
    ]
    assert keys == [("SYN|sig|1000|LONG", 3), ("SYN|sig|1000|LONG", 4)]


def _reject(bus: EventBus, sequence: int, timestamp_ns: int, order_id: str) -> None:
    bus.publish(
        OrderAck(
            timestamp_ns=timestamp_ns,
            correlation_id=f"ack-{sequence}",
            sequence=sequence,
            order_id=order_id,
            symbol="SYN",
            status=OrderAckStatus.REJECTED,
            reason="crossed or locked quote",
        )
    )


def _profit() -> RailOrientation:
    return _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100)


def test_g11_reemits_on_the_next_usable_rail_event() -> None:
    """contracts.md §2:157-161. REJECTED exit re-emits on the next usable rail (D-106)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _profit()))
    first = _of(log, DeRiskRequirement)
    assert len(first) == 1
    assert isinstance(first[0], DeRiskRequirement)
    reason = first[0].reason
    _reject(bus, 4, 2_100, first[0].order_id)
    blocked = _orient(valuation=10_100, worst=10_100, forced=10_100, dwelled=10_100, absent=True)
    bus.publish(_rail(5, 3_000, blocked))
    assert len(_of(log, DeRiskRequirement)) == 1
    bus.publish(_rail(6, 4_000, _profit()))
    requirements = _of(log, DeRiskRequirement)
    assert len(requirements) == 2
    assert isinstance(requirements[1], DeRiskRequirement)
    assert requirements[1].order_id == first[0].order_id.removesuffix("1") + "2"
    assert requirements[1].reason == reason
    fires = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "FAVORABLE" and row.outcome == "fire"
    ]
    assert [row.rail_sequence for row in fires] == [3]


def test_g11_no_reemission_without_a_rejection() -> None:
    """contracts.md §2:161 and §2:172. No second requirement while one is live (D-106)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _profit()))
    bus.publish(_rail(4, 3_000, _profit()))
    bus.publish(_rail(5, 4_000, _profit()))
    assert len(_of(log, DeRiskRequirement)) == 1


def test_g11_attempt_numbering() -> None:
    """contracts.md §2:159-160. Attempts count from 1 and each one is recorded (D-106)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _profit()))
    first = _of(log, DeRiskRequirement)[0]
    assert isinstance(first, DeRiskRequirement)
    _reject(bus, 4, 2_100, first.order_id)
    bus.publish(_rail(5, 3_000, _profit()))
    second = _of(log, DeRiskRequirement)[1]
    assert isinstance(second, DeRiskRequirement)
    _reject(bus, 6, 3_100, second.order_id)
    bus.publish(_rail(7, 4_000, _profit()))
    ids = [
        row.order_id for row in _of(log, DeRiskRequirement) if isinstance(row, DeRiskRequirement)
    ]
    assert ids == [
        "SYN|sig|1000|LONG|EXIT|1",
        "SYN|sig|1000|LONG|EXIT|2",
        "SYN|sig|1000|LONG|EXIT|3",
    ]
    reasons = [
        row.reason for row in _of(log, DeRiskRequirement) if isinstance(row, DeRiskRequirement)
    ]
    assert reasons == [first.reason, first.reason, first.reason]


def test_n3_attempt_suffix() -> None:
    """contracts.md §2:289-291. First form is cell_id|EXIT|1; SHORT buys (D-98, D-106)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=-2, quantity=-2))
    cheap = _orient(valuation=9_900, worst=9_900, forced=9_900, dwelled=9_900)
    bus.publish(_rail(3, 2_000, cheap))
    requirement = _of(log, DeRiskRequirement)[0]
    assert isinstance(requirement, DeRiskRequirement)
    assert requirement.order_id == "SYN|sig|1000|SHORT|EXIT|1"
    assert requirement.side is Side.BUY


def test_precondition_entry_fill_births_the_cell() -> None:
    """contracts.md §2:145-148. Rails alone birth nothing; an entry fill does (D-107)."""
    bus, _engine_obj, log = _engine()
    bus.publish(_rail(1, 1_000))
    bus.publish(_rail(2, 2_000))
    assert _of(log, PositionSnapshot) == []
    bus.publish(_slice(3, 2_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(4, 3_000))
    snaps = _of(log, PositionSnapshot)
    assert len(snaps) == 1
    assert isinstance(snaps[0], PositionSnapshot)
    assert snaps[0].cell_id == "SYN|sig|2000|LONG"
    assert snaps[0].size == 1


def test_precondition_clean_window_after_a_cross() -> None:
    """contracts.md §1:89 and §9:430-432. A later clean window is not the earlier cross (D-87)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    crossed = _orient(valuation=10_000, worst=10_000, forced=10_000, dwelled=10_000, clean=False)
    bus.publish(_rail(3, 2_000, crossed, crossed=True))
    blocked = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "FAVORABLE"
    ]
    assert blocked[-1].outcome == "suppressed"
    assert blocked[-1].reason == "CROSSED"
    bus.publish(_rail(4, 3_000, _profit()))
    fired = [
        row
        for row in _of(log, GateDecision)
        if isinstance(row, GateDecision) and row.gate == "FAVORABLE" and row.outcome == "fire"
    ]
    assert len(fired) == 1
    assert fired[0].rail_sequence == 4


def test_precondition_later_entry_births_a_new_cell() -> None:
    """contracts.md §2:145-148. After close, a later entry fill births a new cell (D-107)."""
    bus, _engine_obj, log = _engine(_policy(target=4))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _profit()))
    requirement = _of(log, DeRiskRequirement)[0]
    assert isinstance(requirement, DeRiskRequirement)
    bus.publish(
        _slice(
            4, 2_000, order_id=requirement.order_id, price="101.00", fill_quantity=-1, quantity=0
        )
    )
    assert len(_of(log, PositionClosed)) == 1
    bus.publish(_rail(5, 3_000))
    bus.publish(_slice(6, 3_000, order_id="next", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(7, 4_000))
    snaps = [row for row in _of(log, PositionSnapshot) if isinstance(row, PositionSnapshot)]
    assert snaps[-1].cell_id == "SYN|sig|3000|LONG"
    assert snaps[-1].size == 1


def test_deadline_is_birth_plus_horizon() -> None:
    """contracts.md §9:448-449. With no session close, the deadline is birth ts + T (D-45)."""
    bus, _engine_obj, log = _engine(_policy(t_ns=5_000))
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000))
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.horizon_deadline_ns == 6_000


@dataclass(frozen=True)
class _Bounds:
    """Minimal session bounds: one close for every timestamp."""

    rth_close_ns: int

    def resolve_for_timestamp(self, ts_ns: int) -> "_Bounds":
        return self


def _bounded_engine(policy: ExitPolicy, close_ns: int) -> tuple[EventBus, _Log]:
    bus = EventBus()
    engine = PositionEngine(
        bus,
        SequenceGenerator(stream="position", thread_safe=False),
        policies={"sig": policy},
        session_bounds=_Bounds(rth_close_ns=close_ns),
    )
    engine.attach()
    return bus, _Log(bus)


def test_deadline_capped_at_session_close() -> None:
    """contracts.md §2:202, D-214. A binding close caps the deadline."""
    bus, log = _bounded_engine(_policy(t_ns=5_000), close_ns=3_001)
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000))
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.horizon_deadline_ns == 3_000


def test_deadline_cap_not_binding_keeps_birth_plus_horizon() -> None:
    """D-214. A close past birth + T leaves the deadline at birth + T."""
    bus, log = _bounded_engine(_policy(t_ns=5_000), close_ns=1_000_000)
    bus.publish(_rail(1, 1_000))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000))
    snap = _of(log, PositionSnapshot)[-1]
    assert isinstance(snap, PositionSnapshot)
    assert snap.horizon_deadline_ns == 6_000


def _nbbo(sequence: int, timestamp_ns: int, bid_cents: int, ask_cents: int) -> NBBOQuote:
    return NBBOQuote(
        timestamp_ns=timestamp_ns,
        correlation_id=f"n-{sequence}",
        sequence=sequence,
        symbol="SYN",
        bid=Decimal(bid_cents) / 100,
        ask=Decimal(ask_cents) / 100,
        bid_size=100,
        ask_size=100,
        exchange_timestamp_ns=timestamp_ns,
    )


def test_rail_age_advances_only_when_the_price_changes() -> None:
    """contracts.md §1:92 and §1:114-115. Age advances only when that side's price changes."""
    rail = ReferenceRail(SequenceGenerator(stream="mark_rail", thread_safe=False))
    first = rail.on_quote(_nbbo(1, 1_000, 10_000, 10_001))
    assert first.long.valuation_age_ns == 0
    assert first.long.paying_age_ns == 0
    held = rail.on_quote(_nbbo(2, 1_500, 10_000, 10_001))
    assert held.long.valuation_age_ns == 500
    assert held.long.paying_age_ns == 500
    moved = rail.on_quote(_nbbo(3, 1_800, 9_990, 10_001))
    assert moved.long.valuation_age_ns == 0
    assert moved.long.paying_age_ns == 800


def test_rail_subcent_price_raises() -> None:
    """contracts.md §9:487-489. A sub-cent quote raises in the rail (D-78)."""
    rail = ReferenceRail(SequenceGenerator(stream="mark_rail", thread_safe=False))
    quote = NBBOQuote(
        timestamp_ns=1_000,
        correlation_id="bad",
        sequence=1,
        symbol="SYN",
        bid=Decimal("100.001"),
        ask=Decimal("100.02"),
        bid_size=100,
        ask_size=100,
        exchange_timestamp_ns=1_000,
    )
    with pytest.raises(ValueError):
        rail.on_quote(quote)


def _closed_spreads(log: _Log) -> list[int]:
    return [
        row.entry_spread_ticks
        for row in _of(log, PositionClosed)
        if isinstance(row, PositionClosed)
    ]


def test_spread_frozen_on_first_rail_after_birth() -> None:
    """contracts.md §2:199-201, D-215. s is the first rail at or after the birth fill; 0 before any rail."""
    bus, engine, log = _engine()
    bus.publish(_rail(1, 1_000, _orient(paying=10_001, valuation=10_000)))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.01", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _orient(paying=10_003, valuation=10_000)))
    bus.publish(_rail(4, 3_000, _orient(paying=10_001, valuation=10_000)))
    engine.finalize()
    snaps = [row for row in _of(log, PositionSnapshot) if isinstance(row, PositionSnapshot)]
    assert [row.entry_spread_ticks for row in snaps] == [3, 3]
    assert _closed_spreads(log) == [3]
    bus, engine, log = _engine()
    bus.publish(_rail(1, 1_000, _orient(paying=10_002, valuation=10_000)))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.02", fill_quantity=1, quantity=1))
    engine.finalize()
    assert _closed_spreads(log) == [0]


def _spread_policy() -> ExitPolicy:
    return ExitPolicy(
        archetype="liquidity_provision",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=0,
        horizon=HorizonPolicy(T_ns=16_000_000_000_000, cutoff_before_close_ns=1),
        adverse=AdversePolicy(
            blind_limit_ns=_A,
            centre_spread_multiple=2.5,
            band_spread_multiple=1,
            lo_spread_multiple=1.1,
            hi_spread_multiple=3,
        ),
        favorable=FavorablePolicy(form="fixed", quiet_limit_ns=_Q, target_spread_multiple=3.5),
    )


def test_spread_multiple_levels_from_contract_text() -> None:
    """contracts.md §9 Spread-multiple levels (D-285, D-286).

    ticks(m) = max(1, floor(m × s)); band_t = 2 × max(0, floor(b/2 × s)); at s = 3,
    centre 2.5 gives 7, band 1 gives 2, target 3.5 gives 10. At s = 0 the level is 1.
    """
    bus, engine, log = _engine(_spread_policy())
    bus.publish(_rail(1, 1_000, _orient(paying=10_003, valuation=10_000)))
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.03", fill_quantity=1, quantity=1))
    bus.publish(_rail(3, 2_000, _orient(paying=10_003, valuation=10_000)))
    centre = max(1, (5 * 3) // 2)
    band = 2 * max(0, (1 * 3) // 2)
    target = max(1, (7 * 3) // 2)
    digest = hashlib.sha256(b"SYN|sig|1000|LONG").digest()[:8]
    level = (centre - band // 2) + int.from_bytes(digest, "big") % (band + 1)
    gates = [row for row in _of(log, GateDecision) if isinstance(row, GateDecision)]
    assert [row.drawn_level_ticks for row in gates if row.gate == "ADVERSE"] == [level]
    assert [row.reference_ticks for row in gates if row.gate == "FAVORABLE"] == [target]
    engine.finalize()
    closed = [row for row in _of(log, PositionClosed) if isinstance(row, PositionClosed)]
    assert [row.drawn_level_ticks for row in closed] == [level]
    bus, engine, log = _engine(_spread_policy())
    bus.publish(_slice(2, 1_000, order_id="entry", price="100.03", fill_quantity=1, quantity=1))
    engine.finalize()
    closed = [row for row in _of(log, PositionClosed) if isinstance(row, PositionClosed)]
    assert [(row.entry_spread_ticks, row.drawn_level_ticks) for row in closed] == [(0, 1)]
