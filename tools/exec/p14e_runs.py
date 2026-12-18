"""Saved 14E arm runs, their checks and the day rules (D-299, D-300).

A run is saved as tagged JSON and read back before any check reads it. Checks
return differences as text; the arm runner turns each kind into a STOP. No
check reads the cache except ``tape_quotes``, ``days`` and ``runnable``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass, replace
from datetime import date
from decimal import Decimal
from enum import Enum
from pathlib import Path
from typing import Any

from feelies.core.cost_model import CostBreakdown, FillType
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
from feelies.execution.cost_model import DefaultCostModel, DefaultCostModelConfig
from feelies.forensics.exit_attribution import ArmEvents
from feelies.harness.regime_calibration import prior_trading_date
from feelies.kernel.signal_order_trace import SignalOrderTraceRow
from feelies.storage.cache_replay import load_event_log_from_disk_cache
from feelies.storage.disk_event_cache import _compute_schema_hash
from tools.exec.p14e_calibrate import Entry, Pricing, entry_spread_ticks, forward_returns, reprice

UNIVERSE: tuple[str, ...] = ("APP", "CROX", "DIOD", "ENSG", "MLI", "OLN", "PCTY", "RMBS")
EMBARGO_START = date(2026, 7, 23)
OUT_OF_SAMPLE = (date(2026, 8, 3), date(2026, 10, 30))
HALF_DAYS: frozenset[date] = frozenset({date(2025, 11, 28), date(2025, 12, 24)})
NYSE_HOLIDAYS: frozenset[date] = frozenset(
    {
        date(2025, 11, 27),
        date(2025, 12, 25),
        date(2026, 1, 1),
        date(2026, 1, 19),
        date(2026, 2, 16),
        date(2026, 4, 3),
        date(2026, 5, 25),
        date(2026, 6, 19),
        date(2026, 7, 3),
    }
)
PRIOR_MISSING = "PRIOR_MISSING"
PRIOR_NOT_HEALTHY = "PRIOR_NOT_HEALTHY"
STREAMS: tuple[str, ...] = ("signals", "orders", "acks", "verdicts", "traces", "closes")

_TAG = "__t__"
_DATACLASSES: dict[str, type] = {
    cls.__name__: cls
    for cls in (
        Signal,
        OrderRequest,
        OrderAck,
        RiskVerdict,
        PositionClosed,
        PositionFillLeg,
        PositionExtreme,
        ExitTriggeredPath,
        SignalOrderTraceRow,
        DefaultCostModelConfig,
    )
}
_ENUMS: dict[str, type[Enum]] = {
    cls.__name__: cls
    for cls in (SignalDirection, TrendMechanism, RiskAction, Side, OrderType, OrderAckStatus)
}
_FILL_STATUSES = frozenset({OrderAckStatus.FILLED, OrderAckStatus.PARTIALLY_FILLED})
_PRICING_DECIMALS = (
    "market_impact_factor",
    "max_impact_half_spreads",
    "stop_slippage_half_spreads",
    "within_l1_impact_factor",
    "permanent_impact_coefficient",
    "stop_depth_depletion_factor",
)
_PRICING_INTS = ("market_data_latency_ns", "order_latency_ns", "max_resting_ticks")
_MANIFEST_SUFFIX = ".manifest.json"


def encode(value: Any) -> Any:
    """Tagged JSON value; ``decode(encode(x)) == x`` with the same types."""
    if value is None or type(value) in (bool, int, str):
        return value
    if type(value) is float:
        if not math.isfinite(value):
            raise ValueError(f"non-finite float {value!r}")
        return value
    if isinstance(value, Enum):
        if _ENUMS.get(type(value).__name__) is not type(value):
            raise TypeError(f"unregistered enum {type(value).__name__}")
        return {_TAG: "enum", "type": type(value).__name__, "name": value.name}
    if type(value) is Decimal:
        if not value.is_finite():
            raise ValueError(f"non-finite Decimal {value!r}")
        return {_TAG: "decimal", "value": str(value)}
    if type(value) is tuple:
        return {_TAG: "tuple", "items": [encode(item) for item in value]}
    if isinstance(value, Mapping):
        return {_TAG: "map", "items": [[encode(k), encode(v)] for k, v in value.items()]}
    if is_dataclass(value) and not isinstance(value, type):
        if _DATACLASSES.get(type(value).__name__) is not type(value):
            raise TypeError(f"unregistered type {type(value).__name__}")
        body = {item.name: encode(getattr(value, item.name)) for item in fields(value)}
        return {_TAG: "data", "type": type(value).__name__, "fields": body}
    raise TypeError(f"unregistered type {type(value).__name__}")


def decode(data: Any) -> Any:
    if data is None or type(data) in (bool, int, str):
        return data
    if type(data) is float:
        if not math.isfinite(data):
            raise ValueError(f"non-finite float {data!r}")
        return data
    if type(data) is not dict:
        raise TypeError(f"untagged value {type(data).__name__}")
    tag = data[_TAG]
    if tag == "enum":
        return _ENUMS[data["type"]][data["name"]]
    if tag == "decimal":
        return Decimal(data["value"])
    if tag == "tuple":
        return tuple(decode(item) for item in data["items"])
    if tag == "map":
        return {decode(k): decode(v) for k, v in data["items"]}
    if tag == "data":
        cls = _DATACLASSES[data["type"]]
        return cls(**{name: decode(item) for name, item in data["fields"].items()})
    raise TypeError(f"unknown tag {tag!r}")


@dataclass(frozen=True)
class ConfiguredCostModel:
    """``DefaultCostModel`` that compares by its config, so a saved run reloads equal."""

    config: DefaultCostModelConfig

    def compute(
        self,
        symbol: str,
        side: Side,
        quantity: int,
        fill_price: Decimal,
        half_spread: Decimal,
        is_taker: bool = True,
        is_short: bool = False,
        fill_type: FillType | None = None,
        adverse_notional_price: Decimal | None = None,
        is_through_fill: bool = False,
    ) -> CostBreakdown:
        return DefaultCostModel(self.config).compute(
            symbol,
            side,
            quantity,
            fill_price,
            half_spread,
            is_taker,
            is_short,
            fill_type,
            adverse_notional_price,
            is_through_fill,
        )


@dataclass(frozen=True)
class SavedRun:
    """One arm run. Sequences: ``order_triggers`` order_id -> in-flight quote at the
    request; ``fill_releases`` fill ack -> last published quote at the ack."""

    identity: str
    alpha_id: str
    arm: str
    sample: str
    symbol: str
    day: str
    session_date: str
    close_ns: int
    pricing: Pricing | None
    signals: tuple[Signal, ...]
    orders: tuple[OrderRequest, ...]
    acks: tuple[OrderAck, ...]
    verdicts: tuple[RiskVerdict, ...]
    traces: tuple[SignalOrderTraceRow, ...]
    closes: tuple[PositionClosed, ...]
    order_triggers: Mapping[str, int]
    fill_releases: Mapping[int, int]
    first_quote: int | None
    last_quote: int | None
    skipped: tuple[int, ...]
    published: int


@dataclass(frozen=True)
class RunEntry:
    entry: Entry
    order_id: str
    ack_sequence: int


def _pricing_document(pricing: Pricing | None) -> Any:
    if pricing is None:
        return None
    if not isinstance(pricing.cost_model, ConfiguredCostModel):
        raise TypeError(f"unregistered cost model {type(pricing.cost_model).__name__}")
    body: dict[str, Any] = {"cost_model": encode(pricing.cost_model.config)}
    for name in (*_PRICING_INTS, *_PRICING_DECIMALS):
        body[name] = encode(getattr(pricing, name))
    return body


def _pricing_from(body: Any) -> Pricing | None:
    if body is None:
        return None
    values = {name: decode(body[name]) for name in (*_PRICING_INTS, *_PRICING_DECIMALS)}
    return Pricing(cost_model=ConfiguredCostModel(decode(body["cost_model"])), **values)


def _dumps(value: Any, indent: int | None = None) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, indent=indent)


def save_run(directory: Path, run: SavedRun) -> None:
    """Write events.jsonl and run.json, read them back; a difference raises."""
    lines = [
        _dumps({"stream": name, "event": encode(item)})
        for name in STREAMS
        for item in getattr(run, name)
    ]
    meta: dict[str, Any] = {
        item.name: encode(getattr(run, item.name))
        for item in fields(run)
        if item.name not in STREAMS and item.name != "pricing"
    }
    meta["pricing"] = _pricing_document(run.pricing)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "events.jsonl").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    (directory / "run.json").write_bytes((_dumps(meta, indent=2) + "\n").encode("utf-8"))
    if load_run(directory) != run:
        raise ValueError(f"{directory}: the saved run differs on read-back")


def load_run(directory: Path) -> SavedRun:
    meta = json.loads((directory / "run.json").read_bytes().decode("utf-8"))
    streams: dict[str, list[Any]] = {name: [] for name in STREAMS}
    text = (directory / "events.jsonl").read_bytes().decode("utf-8")
    for line in text.split("\n"):
        if not line:
            continue
        record = json.loads(line)
        streams[record["stream"]].append(decode(record["event"]))
    values: dict[str, Any] = {
        name: decode(item) for name, item in meta.items() if name != "pricing"
    }
    values["pricing"] = _pricing_from(meta["pricing"])
    for name in STREAMS:
        values[name] = tuple(streams[name])
    return SavedRun(**values)


def tape_quotes(run: SavedRun, cache_dir: Path | None) -> tuple[NBBOQuote, ...]:
    """The quotes the run published, from the disk cache; a count mismatch raises."""
    quotes: tuple[NBBOQuote, ...] = ()
    if run.first_quote is not None and run.last_quote is not None:
        first, last = run.first_quote, run.last_quote
        skipped = set(run.skipped)
        log, _, _ = load_event_log_from_disk_cache(
            [run.symbol], run.day, run.day, cache_dir=cache_dir
        )
        quotes = tuple(
            event
            for event in log.replay()
            if isinstance(event, NBBOQuote)
            and event.symbol == run.symbol
            and first <= event.sequence <= last
            and event.sequence not in skipped
        )
    if len(quotes) != run.published:
        raise ValueError(f"tape has {len(quotes)} quotes, the run published {run.published}")
    return quotes


def _strategy(run: SavedRun, order: OrderRequest) -> OrderRequest:
    return order if order.strategy_id else replace(order, strategy_id=run.alpha_id)


def _order_fills(run: SavedRun) -> Iterator[tuple[OrderRequest, list[OrderAck]]]:
    """Positive fills grouped by order, in the order of each order's first fill."""
    by_id = {order.order_id: order for order in run.orders}
    grouped: dict[str, list[OrderAck]] = {}
    for ack in run.acks:
        if ack.filled_quantity <= 0 or ack.status not in _FILL_STATUSES:
            continue
        if ack.fill_price is None:
            raise ValueError(f"fill ack {ack.sequence} has no price")
        if ack.order_id not in by_id:
            raise ValueError(f"fill ack {ack.sequence} has no order")
        grouped.setdefault(ack.order_id, []).append(ack)
    for order_id, acks in grouped.items():
        yield by_id[order_id], acks


def _signed(order: OrderRequest, quantity: int) -> int:
    return quantity if order.side is Side.BUY else -quantity


def _cents(price: Decimal) -> int:
    scaled = price * 100
    if scaled != scaled.to_integral_value():
        raise ValueError(f"fractional cent {price}")
    return int(scaled)


def _fill_ns(ack: OrderAck) -> int:
    return ack.report_received_ns if ack.report_received_ns else ack.timestamp_ns


def _entry(run: SavedRun, order: OrderRequest, legs: list[tuple[OrderAck, int]]) -> RunEntry:
    times = {_fill_ns(ack) for ack, _ in legs}
    if len(times) != 1:
        raise ValueError(f"order {order.order_id}: entry legs have different fill times")
    first = legs[0][0]
    cost = 0
    for ack, quantity in legs:
        assert ack.fill_price is not None
        cost += _cents(ack.fill_price) * quantity
    entry = Entry(
        symbol=run.symbol,
        day=date.fromisoformat(run.day),
        side="LONG" if order.side is Side.BUY else "SHORT",
        quantity=sum(quantity for _, quantity in legs),
        entry_cost_cents=cost,
        fill_ts_ns=times.pop(),
        release_sequence=run.fill_releases[first.sequence],
        close_ns=run.close_ns,
    )
    return RunEntry(entry, order.order_id, first.sequence)


def entries(run: SavedRun) -> list[RunEntry]:
    """D-299 R4: the fills of each order that opens a flat position (a flip's
    reopening part counts, split by quantity)."""
    found: list[RunEntry] = []
    pos = 0
    for order, acks in _order_fills(run):
        legs = [(ack, ack.filled_quantity) for ack in acks]
        total = sum(quantity for _, quantity in legs)
        signed = _signed(order, total)
        closing = 0 if pos == 0 or (pos > 0) == (signed > 0) else min(abs(pos), total)
        if pos == 0 or (closing and total > closing):
            remaining: list[tuple[OrderAck, int]] = []
            skip = closing
            for ack, quantity in legs:
                used = min(skip, quantity)
                skip -= used
                if quantity > used:
                    remaining.append((ack, quantity - used))
            found.append(_entry(run, order, remaining))
        pos += signed
    return found


def open_quantity(run: SavedRun) -> int:
    """Signed shares left at the end of the run."""
    return sum(
        _signed(order, sum(ack.filled_quantity for ack in acks))
        for order, acks in _order_fills(run)
    )


def exit_check(run: SavedRun, quotes: Sequence[NBBOQuote]) -> list[str]:
    """D-299 R3: each filled reducing order re-priced from its triggering quote."""
    if run.pricing is None:
        raise ValueError("the run has no pricing settings")
    index = {quote.sequence: k for k, quote in enumerate(quotes)}
    differences: list[str] = []
    pos = 0
    for order, acks in _order_fills(run):
        total = sum(ack.filled_quantity for ack in acks)
        reducing = pos != 0 and (pos > 0) != (order.side is Side.BUY)
        pos += _signed(order, total)
        if not reducing:
            continue
        trigger = run.order_triggers.get(order.order_id)
        if trigger is None:
            differences.append(f"{order.order_id}: no triggering quote")
            continue
        at = index.get(trigger)
        if at is None:
            differences.append(f"{order.order_id}: triggering quote {trigger} not on the tape")
            continue
        priced = reprice(at, order.side, total, order.reason, quotes, run.pricing)
        if priced is None:
            differences.append(f"{order.order_id}: re-priced to no fill")
            continue
        if priced.retries:
            differences.append(f"{order.order_id}: re-price retried {priced.retries}")
        saved = tuple((ack.fill_price, ack.filled_quantity, ack.fees) for ack in acks)
        if saved != priced.fills:
            differences.append(
                f"{order.order_id}: saved {_legs_text(saved)}, re-priced {_legs_text(priced.fills)}"
            )
    return differences


def _legs_text(legs: Sequence[tuple[Decimal | None, int, Decimal]]) -> str:
    return " ".join(f"{qty}@{price} fee {fee}" for price, qty, fee in legs)


def no_rail(close: PositionClosed) -> bool:
    """D-215: a cell closed before any rail has entry_spread_ticks 0 and
    closed_on_stale_data True."""
    return close.entry_spread_ticks == 0 and close.closed_on_stale_data


def spread_check(run: SavedRun, quotes: Sequence[NBBOQuote]) -> list[str]:
    """D-299 R5: entry_spread_ticks against the calibrator, joined on the first
    entry fill's ack sequence. A close with no rail is skipped (see ``no_rail``)."""
    by_ack = {item.ack_sequence: item for item in entries(run)}
    differences: list[str] = []
    for close in run.closes:
        if no_rail(close):
            continue
        first = close.entry_fills[0].sequence if close.entry_fills else None
        found = None if first is None else by_ack.get(first)
        if found is None:
            differences.append(f"{close.cell_id}: no entry with ack sequence {first}")
            continue
        expected = entry_spread_ticks(quotes, found.entry.release_sequence)
        if expected != close.entry_spread_ticks:
            differences.append(
                f"{close.cell_id}: entry_spread_ticks {close.entry_spread_ticks}, "
                f"calibrator {expected}"
            )
    return differences


def _distinct(signals: Sequence[Signal]) -> list[Signal]:
    kept: list[Signal] = []
    for sig in signals:
        if sig not in kept:
            kept.append(sig)
    return kept


def _entry_signal(run: SavedRun, signals: Sequence[Signal], order: OrderRequest) -> Signal:
    """D-252: the ORDER_SUBMITTED trace row of the order's quote, then its signal."""
    rows = [
        row
        for row in run.traces
        if row.outcome == "ORDER_SUBMITTED"
        and row.quote_correlation_id == order.correlation_id
        and row.symbol == order.symbol
        and row.strategy_id == order.strategy_id
    ]
    if len(rows) != 1:
        raise ValueError(f"order {order.order_id}: {len(rows)} trace rows")
    found = [
        sig
        for sig in signals
        if sig.sequence == rows[0].signal_sequence
        and sig.symbol == order.symbol
        and sig.strategy_id == order.strategy_id
    ]
    if len(found) != 1:
        raise ValueError(f"order {order.order_id}: {len(found)} signals")
    return found[0]


def feasibility_rows(
    run: SavedRun, quotes: Sequence[NBBOQuote], horizon_seconds: int, cutoff_ns: int
) -> tuple[list[tuple[float, float, date]], int]:
    """D-300: (signal value, market mid return in bps, day) per entry, and the
    count D-294 H1 leaves out at ``horizon_seconds``."""
    by_id = {order.order_id: _strategy(run, order) for order in run.orders}
    signals = _distinct(run.signals)
    rows: list[tuple[float, float, date]] = []
    left_out = 0
    for item in entries(run):
        sig = _entry_signal(run, signals, by_id[item.order_id])
        if sig.direction is SignalDirection.LONG:
            value = sig.strength
        elif sig.direction is SignalDirection.SHORT:
            value = -sig.strength
        else:
            raise ValueError(f"order {item.order_id}: entry signal is FLAT")
        signed = forward_returns(item.entry, quotes, cutoff_ns, (horizon_seconds,)).returns_bps[0]
        if signed is None:
            left_out += 1
            continue
        market = signed if item.entry.side == "LONG" else -signed
        rows.append((value, market, item.entry.day))
    return rows, left_out


def arm_events(run: SavedRun, quotes: Sequence[NBBOQuote]) -> ArmEvents:
    """D-299 R8: orders with an empty strategy_id get the run's alpha id."""
    return ArmEvents(
        signals=run.signals,
        order_requests=tuple(_strategy(run, order) for order in run.orders),
        order_acks=run.acks,
        risk_verdicts=run.verdicts,
        quotes=tuple(quotes),
        position_closed=run.closes,
        signal_order_traces=run.traces,
    )


def sample_day_error(sample: str, start: str, end: str) -> str | None:
    """D-299 R9: one day, not a half-day, inside its sample's D-259 range."""
    if start != end:
        return f"a run is one day, not {start} to {end}"
    try:
        day = date.fromisoformat(start)
    except ValueError:
        return f"{start!r} is not a date"
    if day in HALF_DAYS:
        return f"{start} is a half-day"
    if sample in ("in-sample", "pre-14E"):
        if day >= EMBARGO_START:
            return f"{start} is not before {EMBARGO_START} ({sample})"
        return None
    if sample == "out-of-sample":
        if not OUT_OF_SAMPLE[0] <= day <= OUT_OF_SAMPLE[1]:
            return f"{start} is outside {OUT_OF_SAMPLE[0]} to {OUT_OF_SAMPLE[1]} ({sample})"
        return None
    return f"unknown sample {sample!r}"


def days(cache_dir: Path) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """D-299 R12: (symbol, day) rows, HEALTHY with events, before the embargo; and
    the half-days among them. A later manifest is not opened."""
    current = _compute_schema_hash()
    rows: list[tuple[str, str]] = []
    for symbol in UNIVERSE:
        folder = cache_dir / symbol
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob(f"*{_MANIFEST_SUFFIX}")):
            stamp = path.name[: -len(_MANIFEST_SUFFIX)]
            if date.fromisoformat(stamp) >= EMBARGO_START:
                continue
            manifest = json.loads(path.read_text(encoding="utf-8"))
            if manifest.get("ingestion_health") != "HEALTHY":
                continue
            count = manifest.get("event_count")
            if type(count) is not int or count <= 0:
                continue
            if manifest.get("event_schema_hash") != current:
                raise ValueError(f"{path}: event_schema_hash is not the current one")
            rows.append((symbol, stamp))
    rows.sort()
    half = [row for row in rows if date.fromisoformat(row[1]) in HALF_DAYS]
    return rows, half


def runnable(cache_dir: Path) -> list[tuple[str, str, bool, str]]:
    """D-302 F2: (symbol, day, runnable, reason) for every row of ``days``. A day
    runs only if its prior trading day is cached, HEALTHY, with events; a prior on
    or after the embargo is not opened."""
    found: list[tuple[str, str, bool, str]] = []
    for symbol, day in days(cache_dir)[0]:
        prior = prior_trading_date(day)
        path = cache_dir / symbol / f"{prior}{_MANIFEST_SUFFIX}"
        if date.fromisoformat(prior) >= EMBARGO_START or not path.is_file():
            reason = PRIOR_MISSING
        else:
            manifest = json.loads(path.read_text(encoding="utf-8"))
            count = manifest.get("event_count")
            healthy = manifest.get("ingestion_health") == "HEALTHY"
            ok = healthy and type(count) is int and count > 0
            reason = "" if ok else PRIOR_NOT_HEALTHY
        found.append((symbol, day, reason == "", reason))
    return found


def _print_runnable(cache_dir: Path, out: Path) -> int:
    rows = runnable(cache_dir)
    body = "".join(f"{s},{d},{ok},{reason}\n" for s, d, ok, reason in rows)
    data = ("symbol,day,runnable,reason\n" + body).encode("utf-8")
    out.write_bytes(data)
    print(f"RUNNABLE={sum(1 for row in rows if row[2])}")
    print(f"NOT_RUNNABLE={sum(1 for row in rows if not row[2])}")
    for reason in (PRIOR_MISSING, PRIOR_NOT_HEALTHY):
        print(f"{reason}={sum(1 for row in rows if row[3] == reason)}")
    for symbol in UNIVERSE:
        print(f"{symbol}={sum(1 for row in rows if row[2] and row[0] == symbol)}")
    print(f"DATES={len({row[1] for row in rows if row[2]})}")
    print(f"SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("days", help="generate the in-sample day list (R12)")
    listing.add_argument("--cache-dir", type=Path, required=True)
    listing.add_argument("--out", type=Path, required=True)
    run_set = commands.add_parser("runnable", help="the in-sample run set (D-302 F2)")
    run_set.add_argument("--cache-dir", type=Path, required=True)
    run_set.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "runnable":
        return _print_runnable(args.cache_dir, args.out)
    rows, half = days(args.cache_dir)
    data = ("symbol,day\n" + "".join(f"{s},{d}\n" for s, d in rows)).encode("utf-8")
    args.out.write_bytes(data)
    print(f"ROWS={len(rows)}")
    for symbol in UNIVERSE:
        print(f"{symbol}={sum(1 for s, _ in rows if s == symbol)}")
    stamps = sorted(d for _, d in rows)
    print(f"FIRST={stamps[0] if stamps else '-'}")
    print(f"LAST={stamps[-1] if stamps else '-'}")
    print(f"HALF_DAYS={' '.join(f'{s}/{d}' for s, d in half) or 'none'}")
    print(f"SHA256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
