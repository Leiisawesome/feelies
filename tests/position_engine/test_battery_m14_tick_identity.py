"""battery.md member 14, tick form passes through unchanged (D-285). T-24r."""

from __future__ import annotations

import pytest

from tests.position_engine.scenarios import (
    T0,
    drawn_adverse_level,
    fixture_variant,
    require_entry_fills,
    run_synthetic,
)
from tests.position_engine.tapes import make_tape
from tests.position_engine.test_battery_m12_spread_band import closes

pytestmark = pytest.mark.battery_member(
    member=14,
    green_from="E",
    red_reason=r"^NONVACUOUS",
)

_CENTRE = 11
_BAND = 4


def test_m14_tick_form_identity() -> None:
    variant = fixture_variant(centre_ticks=_CENTRE, band_ticks=_BAND, lo_ticks=7, hi_ticks=15)
    tape = make_tape(seed=53, n=12_300, symbol="SYN", start_ns=T0, size=1000, spread_cents=2)
    records = run_synthetic(tape, symbols=("SYN",), variant=variant)
    require_entry_fills(records)
    found = closes(records)
    if not found:
        raise AssertionError("NONVACUOUS: no PositionClosed records in m14 tick form")
    for body in found:
        cell_id = str(body["cell_id"])
        expected = drawn_adverse_level(cell_id, _CENTRE, _BAND)
        if body["drawn_level_ticks"] != expected:
            raise AssertionError(
                f"M14: cell {cell_id} drawn {body['drawn_level_ticks']} != band draw {expected}"
            )
