"""battery.md member 12, spread-form band inside [lo, hi] (D-285, D-286). T-24r."""

from __future__ import annotations

import functools
import json
import math
from fractions import Fraction
from typing import cast

import pytest

from feelies.core.events import NBBOQuote
from tests.position_engine.scenarios import (
    T0,
    Records,
    fixture_variant,
    require_entry_fills,
    run_synthetic,
)
from tests.position_engine.tapes import make_tape

pytestmark = pytest.mark.battery_member(
    member=12,
    green_from="E",
    red_reason=r"^NONVACUOUS",
)

# D-291: (run, spread_cents, band multiple, hi multiple).
RUNS: tuple[tuple[str, int, int, float], ...] = (("a", 1, 0, 2.5), ("b", 3, 1, 3))
_N = 12_300
_MIN_CLOSES = 5
_CENTRE = Fraction(repr(2.5))
_LO = Fraction(repr(1.1))


def _multiple(value: float) -> Fraction:
    return Fraction(repr(value)) if isinstance(value, float) else Fraction(value)


def spread_variant(band: float = 1, hi: float = 3) -> dict[str, object]:
    return fixture_variant(
        fee_round_trip_ticks=0,
        form="fixed",
        centre_spread_multiple=2.5,
        band_spread_multiple=band,
        lo_spread_multiple=1.1,
        hi_spread_multiple=hi,
        target_spread_multiple=3.5,
    )


@functools.lru_cache(maxsize=len(RUNS))
def spread_tape(spread_cents: int) -> tuple[NBBOQuote, ...]:
    return tuple(
        make_tape(
            seed=41 + spread_cents,
            n=_N,
            symbol="SYN",
            start_ns=T0,
            size=1000,
            spread_cents=spread_cents,
        )
    )


def spread_runs() -> list[tuple[str, Records]]:
    return [
        (
            run,
            run_synthetic(spread_tape(spread), symbols=("SYN",), variant=spread_variant(band, hi)),
        )
        for run, spread, band, hi in RUNS
    ]


def closes(records: Records) -> list[dict[str, object]]:
    found: list[dict[str, object]] = []
    for row in records:
        if row.type_name != "PositionClosed":
            continue
        found.append(
            cast(dict[str, object], json.loads(row.canonical[row.canonical.index("{") :]))
        )
    return found


def _ticks(multiple: Fraction, s: int) -> int:
    return max(1, math.floor(multiple * s))


def _band(band: Fraction, s: int) -> int:
    return 2 * max(0, math.floor(band / 2 * s))


def test_m12_band_inside_lo_hi() -> None:
    runs = spread_runs()
    for _run, records in runs:
        require_entry_fills(records)
    multiples = {run: (_multiple(band), _multiple(hi)) for run, _s, band, hi in RUNS}
    for run, records in runs:
        found = closes(records)
        if len(found) < _MIN_CLOSES:
            raise AssertionError(
                f"NONVACUOUS: m12 run {run} has {len(found)} closes (< {_MIN_CLOSES})"
            )
    band_b = multiples["b"][0]
    if not any(
        _band(band_b, cast(int, body["entry_spread_ticks"])) >= 2
        for body in closes(dict(runs)["b"])
    ):
        raise AssertionError("NONVACUOUS: m12 run b has no close with band_t >= 2")
    for run, records in runs:
        band, hi = multiples[run]
        for body in closes(records):
            s = cast(int, body["entry_spread_ticks"])
            level = cast(int, body["drawn_level_ticks"])
            lo_t = _ticks(_LO, s)
            hi_t = _ticks(hi, s)
            centre_t = _ticks(_CENTRE, s)
            half = _band(band, s) // 2
            if not lo_t <= level <= hi_t:
                raise AssertionError(
                    f"M12: run {run} cell {body['cell_id']} s {s}: drawn {level} "
                    f"outside [{lo_t}, {hi_t}]"
                )
            if not centre_t - half <= level <= centre_t + half:
                raise AssertionError(
                    f"M12: run {run} cell {body['cell_id']} s {s}: drawn {level} "
                    f"outside band [{centre_t - half}, {centre_t + half}]"
                )
