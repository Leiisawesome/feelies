"""battery.md member 16, s is never negative (D-194, D-286). T-24r."""

from __future__ import annotations

import pytest

from tests.position_engine.scenarios import Records, require_entry_fills, run_real
from tests.position_engine.test_battery_m12_spread_band import closes, spread_runs

pytestmark = pytest.mark.battery_member(
    member=16,
    green_from="E",
    red_reason=r"^NONVACUOUS",
)


def _check(runs: list[Records], scenario: str) -> None:
    for records in runs:
        require_entry_fills(records)
    found = [body for records in runs for body in closes(records)]
    if not found:
        raise AssertionError(f"NONVACUOUS: no PositionClosed records in {scenario}")
    for body in found:
        spread = body["entry_spread_ticks"]
        if not isinstance(spread, int) or spread < 0:
            raise AssertionError(
                f"M16: {scenario} cell {body['cell_id']} entry_spread_ticks {spread}"
            )


def test_m16_spread_nonnegative_syn() -> None:
    _check([records for _run, records in spread_runs()], "m16_syn")


@pytest.mark.battery_real
def test_m16_spread_nonnegative_real() -> None:
    _check([run_real()], "m16_real")
