"""battery.md member 15, s is the frozen first-rail value (D-215, D-285). T-24r."""

from __future__ import annotations

import json
from decimal import Decimal
from typing import cast

import pytest

from feelies.core.events import NBBOQuote, SlicePositionUpdate
from tests.position_engine.scenarios import (
    T0,
    Record,
    Records,
    require_entry_fills,
    run_synthetic,
)
from tests.position_engine.tapes import make_tape, set_quote
from tests.position_engine.test_battery_m12_spread_band import closes, spread_variant

pytestmark = pytest.mark.battery_member(
    member=15,
    green_from="E",
    red_reason=r"^NONVACUOUS",
)


def _body(canonical: str) -> dict[str, object]:
    return cast(dict[str, object], json.loads(canonical[canonical.index("{") :]))


def _alternating_tape() -> list[NBBOQuote]:
    tape = make_tape(seed=59, n=12_300, symbol="SYN", start_ns=T0, size=1000, spread_cents=1)
    for index in range(1, len(tape), 2):
        bid = int(tape[index].bid * 100)
        tape = set_quote(tape, index, bid_cents=bid, ask_cents=bid + 3)
    return tape


def _first_rail_spread(records: Records, fill_sequence: int, side: str, cell_id: str) -> int:
    ordinal = None
    for update, at in zip(records.slice_updates, records.slice_ordinals, strict=True):
        if update.fill_ack_sequence == fill_sequence:
            ordinal = at
            break
    if ordinal is None:
        raise AssertionError(f"M15: no SlicePositionUpdate for entry fill {fill_sequence}")
    for row in records:
        if row.bus_ordinal <= ordinal:
            continue
        if row.type_name == "PositionClosed":
            if _body(row.canonical).get("cell_id") == cell_id:
                return 0
            continue
        if row.type_name != "MarkRailUpdate":
            continue
        body = _body(row.canonical)
        if body.get("symbol") != "SYN":
            continue
        orient = cast(dict[str, object], body["long" if side == "LONG" else "short"])
        paying = orient.get("paying_mark_cents")
        valuation = orient.get("valuation_mark_cents")
        if paying is None or valuation is None:
            return 0
        sign = 1 if side == "LONG" else -1
        return sign * (cast(int, paying) - cast(int, valuation))
    return 0


def test_m15_spread_frozen_first_rail() -> None:
    records = run_synthetic(_alternating_tape(), symbols=("SYN",), variant=spread_variant())
    require_entry_fills(records)
    spreads = {int((quote.ask - quote.bid) * 100) for quote in records.quotes.values()}
    if spreads != {1, 3}:
        raise AssertionError(f"PRECONDITION: m15 tape spreads are 1 and 3 ({sorted(spreads)})")
    found = closes(records)
    if not found:
        raise AssertionError("NONVACUOUS: no PositionClosed records in m15 alternating tape")
    levels: dict[str, list[int]] = {}
    for row in records:
        if row.type_name != "GateDecision":
            continue
        body = _body(row.canonical)
        if body.get("gate") == "ADVERSE":
            levels.setdefault(str(body["cell_id"]), []).append(
                cast(int, body["drawn_level_ticks"])
            )
    if not levels:
        raise AssertionError("NONVACUOUS: no ADVERSE GateDecision records in m15 alternating tape")
    for body in found:
        cell_id = str(body["cell_id"])
        entries = cast(list[dict[str, object]], body["entry_fills"])
        expected = _first_rail_spread(
            records, cast(int, entries[0]["sequence"]), str(body["side"]), cell_id=cell_id
        )
        if body["entry_spread_ticks"] != expected:
            raise AssertionError(
                f"M15: cell {cell_id} entry_spread_ticks {body['entry_spread_ticks']} "
                f"!= first rail spread {expected}"
            )
        drawn = body["drawn_level_ticks"]
        moved = sorted({level for level in levels.get(cell_id, []) if level != drawn})
        if moved:
            raise AssertionError(
                f"M15: cell {cell_id} ADVERSE levels {moved} != close drawn {drawn}"
            )


def test_m15_first_rail_spread_stops_at_close() -> None:
    fill = SlicePositionUpdate(
        timestamp_ns=T0,
        correlation_id="m15",
        sequence=1,
        symbol="SYN",
        strategy_id="m15",
        order_id="m15",
        fill_price=Decimal("100.00"),
        fill_quantity=100,
        fill_ack_sequence=7,
        fill_timestamp_ns=T0,
        quantity=100,
        avg_entry_price=Decimal("100.00"),
    )
    close = Record(None, "PositionClosed", 'PositionClosed{"cell_id":"X"}', bus_ordinal=2)
    rail = Record(
        None,
        "MarkRailUpdate",
        'MarkRailUpdate{"long":{"paying_mark_cents":10003,"valuation_mark_cents":10000},'
        '"symbol":"SYN"}',
        bus_ordinal=3,
    )
    closed = Records([close, rail], {}, (), slice_updates=(fill,), slice_ordinals=(1,))
    spread = _first_rail_spread(closed, 7, "LONG", cell_id="X")
    if spread != 0:
        raise AssertionError(f"M15: cell X closed before any rail has spread {spread} != 0")
    railed = Records([rail], {}, (), slice_updates=(fill,), slice_ordinals=(1,))
    spread = _first_rail_spread(railed, 7, "LONG", cell_id="X")
    if spread != 3:
        raise AssertionError(f"M15: first rail spread {spread} != 3 without the close")
