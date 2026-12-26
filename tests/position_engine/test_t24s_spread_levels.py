"""T-24s spread-multiple levels: resolve_levels, loader, validator, engine (D-285, D-286)."""

from __future__ import annotations

import math
from dataclasses import replace
from decimal import Decimal
from fractions import Fraction
from typing import Any

import pytest

import feelies.core.exit_policy as ep
from feelies.alpha.layer_validator import LayerValidationError, LayerValidator
from feelies.alpha.loader import AlphaLoader
from feelies.bus.event_bus import EventBus
from feelies.core.clock import SimulatedClock
from feelies.core.events import Event, PositionClosed, SlicePositionUpdate
from feelies.core.identifiers import SequenceGenerator
from feelies.position.engine import PositionEngine, PositionRecordSink

_STRATEGY = "alpha"
_SYMBOL = "SYN"
_SHARES = 4
_STAMP = 5_000_000_000
_T_NS = 10_000_000_000


def _tick_policy() -> ep.ExitPolicy:
    return ep.ExitPolicy(
        archetype="liquidity_provision",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=1,
        horizon=ep.HorizonPolicy(T_ns=_T_NS, cutoff_before_close_ns=1),
        adverse=ep.AdversePolicy(
            centre_ticks=10,
            band_ticks=4,
            lo_ticks=5,
            hi_ticks=20,
            blind_limit_ns=1,
        ),
        favorable=ep.FavorablePolicy(form="fixed", quiet_limit_ns=1, target_ticks=6),
    )


def _spread_policy(
    centre: float, band: float, lo: float, hi: float, target: float, ceiling: float | None
) -> ep.ExitPolicy:
    return ep.ExitPolicy(
        archetype="liquidity_provision",
        declared_shape=None,
        curve_ref="ARBITRARY_NOT_CALIBRATED",
        fee_round_trip_ticks=1,
        horizon=ep.HorizonPolicy(T_ns=_T_NS, cutoff_before_close_ns=1),
        adverse=ep.AdversePolicy(
            centre_spread_multiple=centre,
            band_spread_multiple=band,
            lo_spread_multiple=lo,
            hi_spread_multiple=hi,
            blind_limit_ns=1,
        ),
        favorable=ep.FavorablePolicy(
            form="fixed",
            quiet_limit_ns=1,
            target_spread_multiple=target,
            ceiling_spread_multiple=ceiling,
        ),
    )


def _block(adverse: dict[str, Any], favorable: dict[str, Any], curve_ref: str) -> dict[str, Any]:
    return {
        "archetype": "liquidity_provision",
        "curve_ref": curve_ref,
        "fee_round_trip_ticks": 1,
        "horizon": {"T_seconds": 60, "cutoff_before_close_seconds": 60},
        "adverse": {**adverse, "blind_limit_seconds": 5},
        "favorable": {"form": "fixed", "quiet_limit_seconds": 5, **favorable},
    }


def _spread_block(
    *,
    centre: float = 2,
    band: float = 1,
    lo: float = 1.1,
    hi: float = 3,
    target: float = 2,
    curve_ref: str = "ARBITRARY_NOT_CALIBRATED",
    **extra: Any,
) -> dict[str, Any]:
    adverse: dict[str, Any] = {
        "centre_spread_multiple": centre,
        "band_spread_multiple": band,
        "lo_spread_multiple": lo,
        "hi_spread_multiple": hi,
        **extra,
    }
    return _block(adverse, {"target_spread_multiple": target}, curve_ref)


def _validate(block: dict[str, Any]) -> None:
    LayerValidator()._check_exit_policy({"exit_policy": block}, "t24s")


def _engine(policy: ep.ExitPolicy) -> tuple[EventBus, list[Event], PositionEngine]:
    bus = EventBus()
    engine = PositionEngine(
        bus,
        SequenceGenerator(stream="position", thread_safe=False),
        {_STRATEGY: policy},
        clock=SimulatedClock(1_000),
    )
    engine.attach()
    sink = PositionRecordSink(bus)
    sink.attach()
    seen: list[Event] = []
    bus.subscribe_all(seen.append)
    return bus, seen, engine


def _birth(bus: EventBus) -> None:
    bus.publish(
        SlicePositionUpdate(
            timestamp_ns=1,
            correlation_id="fill-1",
            sequence=1,
            source_layer="kernel",
            symbol=_SYMBOL,
            strategy_id=_STRATEGY,
            order_id="entry",
            fill_price=Decimal("1.01"),
            fill_quantity=_SHARES,
            fill_ack_sequence=1,
            fill_timestamp_ns=_STAMP,
            quantity=_SHARES,
            avg_entry_price=Decimal("1.01"),
        )
    )


def _floor_ticks(multiple: float, s: int) -> int:
    return max(1, math.floor(Fraction(repr(multiple)) * s))


def test_resolve_identity_tick_form() -> None:
    policy = _tick_policy()
    for s in (0, 3, 51):
        assert ep.resolve_levels(policy, s) == (10, 4, 6, None)


def test_resolve_spread_values() -> None:
    policy = _spread_policy(2, 1, 1.1, 3, 2.5, 4)
    assert ep.resolve_levels(policy, 13) == (26, 12, 32, 52)


def test_resolve_s_zero_and_negative() -> None:
    policy = _spread_policy(2, 1, 1.1, 3, 2.5, 4)
    assert ep.resolve_levels(policy, 0) == (1, 0, 1, 1)
    assert ep.resolve_levels(policy, -2) == (1, 0, 1, 1)


def test_band_inside_lo_hi_over_s_grid() -> None:
    for centre, band, lo, hi in ((2, 1, 1.1, 3), (1.2, 0.2, 1.1, 3)):
        policy = _spread_policy(centre, band, lo, hi, 2, None)
        for s in range(61):
            centre_t, band_t, _, _ = ep.resolve_levels(policy, s)
            assert centre_t - Fraction(band_t, 2) >= _floor_ticks(lo, s), (centre, s)
            assert centre_t + Fraction(band_t, 2) <= _floor_ticks(hi, s), (centre, s)


def test_loader_parses_spread_fields() -> None:
    block = _block(
        {
            "centre_spread_multiple": 2,
            "band_spread_multiple": 1,
            "lo_spread_multiple": 1.1,
            "hi_spread_multiple": 3,
        },
        {"target_spread_multiple": 2.5, "ceiling_spread_multiple": 4},
        "ARBITRARY_NOT_CALIBRATED",
    )
    policy = AlphaLoader()._parse_exit_policy_block(block, "t24s")
    assert policy is not None
    adverse = policy.adverse
    assert adverse.centre_spread_multiple == 2
    assert adverse.band_spread_multiple == 1
    assert adverse.lo_spread_multiple == 1.1
    assert adverse.hi_spread_multiple == 3
    assert adverse.crossing_spread_multiple is None
    assert (adverse.centre_ticks, adverse.band_ticks, adverse.lo_ticks, adverse.hi_ticks) == (
        None,
        None,
        None,
        None,
    )
    favorable = policy.favorable
    assert favorable.target_spread_multiple == 2.5
    assert favorable.ceiling_spread_multiple == 4
    assert favorable.target_ticks is None
    assert favorable.ceiling_ticks is None


def test_validator_rejects_mixed_units() -> None:
    with pytest.raises(LayerValidationError, match="EXIT_POLICY L8 — mixed units"):
        _validate(
            _block(
                {
                    "centre_ticks": 10,
                    "centre_spread_multiple": 2,
                    "band_ticks": 4,
                    "lo_ticks": 5,
                    "hi_ticks": 20,
                },
                {"target_ticks": 6},
                "ARBITRARY_NOT_CALIBRATED",
            )
        )


def test_validator_rejects_no_units() -> None:
    block = _spread_block()
    del block["adverse"]["centre_spread_multiple"]
    with pytest.raises(
        LayerValidationError,
        match="EXIT_POLICY L8 — neither centre_ticks nor centre_spread_multiple",
    ):
        _validate(block)


def test_validator_l1_spread_target_not_above_one() -> None:
    with pytest.raises(LayerValidationError, match="EXIT_POLICY L1 —"):
        _validate(_spread_block(target=1))


def test_validator_l2_spread_band_outside() -> None:
    with pytest.raises(LayerValidationError, match="EXIT_POLICY L2 —"):
        _validate(_spread_block(centre=2, band=2, lo=1.5, hi=3))


def test_validator_l2_spread_lo_not_above_one() -> None:
    with pytest.raises(LayerValidationError, match="EXIT_POLICY L2 —"):
        _validate(_spread_block(lo=1))


def test_validator_l3_spread_centre_tighter_needs_premium() -> None:
    with pytest.raises(LayerValidationError, match="EXIT_POLICY L3 —"):
        _validate(_spread_block(centre=2, curve_ref="mae_curve_v1", crossing_spread_multiple=2.5))


def test_validator_spread_fraction_boundary() -> None:
    assert 1.2 - 0.2 / 2 < 1.1
    _validate(_spread_block(centre=1.2, band=0.2, lo=1.1, hi=3))


def test_engine_spread_form_publishes_scaled_level() -> None:
    s = 13
    policy = _spread_policy(2, 1, 1.1, 3, 2.5, None)
    centre_t = _floor_ticks(2, s)
    band_t = 2 * max(0, math.floor(Fraction(1, 2) * s))
    bus, seen, engine = _engine(policy)
    _birth(bus)
    cell = engine._open[(_STRATEGY, _SYMBOL)]
    engine._put(replace(cell, entry_spread_ticks=s))
    engine.finalize()
    closed = [event for event in seen if isinstance(event, PositionClosed)]
    assert len(closed) == 1
    level = closed[0].drawn_level_ticks
    assert centre_t - band_t // 2 <= level <= centre_t + band_t // 2
    assert not 8 <= level <= 12
