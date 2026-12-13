"""Parsed ``exit_policy`` block (P-15). Load-time only; the engine is a stub."""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction

_NS_PER_SECOND = 1_000_000_000


@dataclass(frozen=True, slots=True)
class HorizonPolicy:
    T_ns: int
    cutoff_before_close_ns: int


@dataclass(frozen=True, slots=True)
class AdversePolicy:
    blind_limit_ns: int
    centre_ticks: int | None = None
    band_ticks: int | None = None
    lo_ticks: int | None = None
    hi_ticks: int | None = None
    crossing_ticks: int | None = None
    premium_bps: float | None = None
    centre_spread_multiple: float | None = None
    band_spread_multiple: float | None = None
    lo_spread_multiple: float | None = None
    hi_spread_multiple: float | None = None
    crossing_spread_multiple: float | None = None


@dataclass(frozen=True, slots=True)
class FavorablePolicy:
    form: str
    quiet_limit_ns: int
    target_ticks: int | None = None
    giveback_spread_multiple: float | None = None
    ceiling_ticks: int | None = None
    target_spread_multiple: float | None = None
    ceiling_spread_multiple: float | None = None


@dataclass(frozen=True, slots=True)
class ExitPolicy:
    archetype: str
    declared_shape: str | None
    curve_ref: str
    fee_round_trip_ticks: int
    horizon: HorizonPolicy
    adverse: AdversePolicy
    favorable: FavorablePolicy


def seconds_to_ns(seconds: int) -> int:
    return seconds * _NS_PER_SECOND


def _exact(multiple: float) -> Fraction:
    return Fraction(multiple) if isinstance(multiple, int) else Fraction(repr(multiple))


def _spread_ticks(multiple: float | None, entry_spread_ticks: int) -> int | None:
    if multiple is None:
        return None
    return max(1, math.floor(_exact(multiple) * entry_spread_ticks))


def resolve_levels(
    policy: ExitPolicy, entry_spread_ticks: int
) -> tuple[int, int, int | None, int | None]:
    """(centre, band, target, ceiling) in ticks; tick form is the identity (D-285, D-286)."""
    adverse = policy.adverse
    favorable = policy.favorable
    spread = (
        adverse.centre_spread_multiple,
        adverse.band_spread_multiple,
        adverse.lo_spread_multiple,
        adverse.hi_spread_multiple,
        adverse.crossing_spread_multiple,
        favorable.target_spread_multiple,
        favorable.ceiling_spread_multiple,
    )
    if all(multiple is None for multiple in spread):
        if adverse.centre_ticks is None or adverse.band_ticks is None:
            raise ValueError("tick-form exit_policy requires centre_ticks and band_ticks")
        return (
            adverse.centre_ticks,
            adverse.band_ticks,
            favorable.target_ticks,
            favorable.ceiling_ticks,
        )
    centre = _spread_ticks(adverse.centre_spread_multiple, entry_spread_ticks)
    band = adverse.band_spread_multiple
    if centre is None or band is None:
        raise ValueError(
            "spread-form exit_policy requires centre_spread_multiple and band_spread_multiple"
        )
    band_ticks = 2 * max(0, math.floor(_exact(band) / 2 * entry_spread_ticks))
    return (
        centre,
        band_ticks,
        _spread_ticks(favorable.target_spread_multiple, entry_spread_ticks),
        _spread_ticks(favorable.ceiling_spread_multiple, entry_spread_ticks),
    )
