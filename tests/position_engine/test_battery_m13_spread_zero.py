"""battery.md member 13, spread form at s = 0 gives 1-tick levels (D-286). T-24r."""

from __future__ import annotations

from decimal import Decimal

import pytest

from feelies.bus.event_bus import EventBus
from feelies.core.clock import SimulatedClock
from feelies.core.events import Event, PositionClosed, SlicePositionUpdate
from feelies.core.exit_policy import AdversePolicy, ExitPolicy, FavorablePolicy, HorizonPolicy
from feelies.core.identifiers import SequenceGenerator
from tests.position_engine.scenarios import engine_class

pytestmark = pytest.mark.battery_member(
    member=13,
    green_from="E",
    red_reason=r"^NONVACUOUS",
)

_STRATEGY = "sig"
_SYMBOL = "SYN"


def _policy() -> ExitPolicy:
    return ExitPolicy(
        archetype="liquidity_provision",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=0,
        horizon=HorizonPolicy(T_ns=120_000_000_000, cutoff_before_close_ns=300_000_000_000),
        adverse=AdversePolicy(
            blind_limit_ns=30_000_000_000,
            centre_spread_multiple=2.5,
            band_spread_multiple=1,
            lo_spread_multiple=1.1,
            hi_spread_multiple=3,
        ),
        favorable=FavorablePolicy(
            form="fixed",
            quiet_limit_ns=5_000_000_000,
            target_spread_multiple=3.5,
        ),
    )


def test_m13_s_zero_gives_one_tick() -> None:
    bus = EventBus()
    seen: list[Event] = []
    bus.subscribe_all(seen.append)
    engine = engine_class()(  # type: ignore[call-arg]
        bus,
        SequenceGenerator(stream="position", thread_safe=False),
        {_STRATEGY: _policy()},
        clock=SimulatedClock(1_000),
    )
    engine.attach()  # type: ignore[attr-defined]
    bus.publish(
        SlicePositionUpdate(
            timestamp_ns=1_000,
            correlation_id="fill-1",
            sequence=1,
            source_layer="kernel",
            symbol=_SYMBOL,
            strategy_id=_STRATEGY,
            order_id="entry",
            fill_price=Decimal("100.01"),
            fill_quantity=10,
            fill_ack_sequence=1,
            fill_timestamp_ns=1_000,
            quantity=10,
            avg_entry_price=Decimal("100.01"),
        )
    )
    fills = [event for event in seen if type(event) is SlicePositionUpdate]
    if len(fills) != 1:
        raise AssertionError(f"PRECONDITION: run has ≥1 entry fill ({len(fills)})")
    engine.finalize()  # type: ignore[attr-defined]
    closed = [event for event in seen if type(event) is PositionClosed]
    if not closed:
        raise AssertionError("NONVACUOUS: no PositionClosed records in m13 s0")
    for record in closed:
        if record.entry_spread_ticks != 0:
            raise AssertionError(f"M13: entry_spread_ticks {record.entry_spread_ticks} != 0")
        if record.drawn_level_ticks != 1:
            raise AssertionError(f"M13: drawn_level_ticks {record.drawn_level_ticks} != 1")
        if record.closed_on_stale_data is not True:
            raise AssertionError(
                f"M13: closed_on_stale_data {record.closed_on_stale_data} is not True"
            )
