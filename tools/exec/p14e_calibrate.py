"""Exit-policy calibrators and policy assembly for phase 14E (D-294 to D-297).

Inputs are entries and quote tapes handed in by the caller: no file reads,
no config loading, no cache access. A STOP is a result token, never an
exception.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import statistics
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass, replace
from datetime import date
from decimal import Decimal
from fractions import Fraction
from typing import Any

from feelies.core.cost_model import CostModel
from feelies.core.events import NBBOQuote, OrderAck, OrderRequest, OrderType, Side
from feelies.core.identifiers import SequenceGenerator
from feelies.core.quote_quality import QuoteQuality, classify
from feelies.execution.market_fill import append_market_fill_acks
from feelies.position.favorable_gate import fixed_disarmed
from tools.exec.p14e_stats import cluster_mean, tercile_cuts, vol_bucket

H_GRID_SECONDS: tuple[int, ...] = (10, 15, 20, 30, 45, 60, 90, 120, 180, 240, 300, 420, 600, 900)
ADVERSE_GRID: tuple[Fraction, ...] = tuple(Fraction(k, 4) for k in range(5, 81))
FAVORABLE_GRID: tuple[Fraction, ...] = tuple(Fraction(k, 4) for k in range(1, 81))
GRID_STEP = Fraction(1, 4)
MIN_ENTRIES = 30
MIN_DAYS = 5
DRAWS = 1000
ADVERSE_SEED = 1401
SCALING_SEED = 1402
TARGET_SEED = 1403
INTERVAL_80 = (100, 899)
INTERVAL_SCALING = (8, 991)
LO_MULTIPLE = Fraction(3, 2)
MIN_BAND = Fraction(1)
CUTOFF_SECONDS = 300
BLIND_LIMIT_SECONDS = 30
QUIET_LIMIT_SECONDS = 5
INFORMED_TARGET_MULTIPLE = 100
DISARMED_LIMIT = 0.10
ALTERNATE_STEPS = 2
EXCLUSIONS: tuple[str, ...] = ("ZERO_SPREAD", "NO_DEADLINE_QUOTE", "NO_FILL")
_NS_PER_SECOND = 1_000_000_000
_TICK_USD = Decimal("0.01")


@dataclass(frozen=True)
class Entry:
    """One legacy entry. ``release_sequence`` is the quote whose processing released the fill."""

    symbol: str
    day: date
    side: str
    quantity: int
    entry_cost_cents: int
    fill_ts_ns: int
    release_sequence: int
    close_ns: int


@dataclass(frozen=True)
class Pricing:
    """The run's cost and timing settings, as the backtest router takes them."""

    cost_model: CostModel
    market_data_latency_ns: int
    order_latency_ns: int
    max_resting_ticks: int
    market_impact_factor: Decimal
    max_impact_half_spreads: Decimal
    stop_slippage_half_spreads: Decimal
    within_l1_impact_factor: Decimal
    permanent_impact_coefficient: Decimal
    stop_depth_depletion_factor: Decimal


@dataclass(frozen=True)
class Priced:
    """Net proceeds in cents (sells positive, buys negative, fees subtracted)."""

    net_cents: Decimal
    retries: int
    fills: tuple[tuple[Decimal, int, Decimal], ...]


@dataclass(frozen=True)
class TouchStep:
    """A new running maximum of the excursion, in ticks per share, and its continuation."""

    ticks: int
    continuation_bps: float
    quote_sequence: int
    exchange_ns: int


@dataclass(frozen=True)
class TouchRow:
    """One usable entry: per grid multiple, the continuation in bps, or None if untouched."""

    day: date
    spread_ticks: int
    continuation: tuple[float | None, ...]
    steps: tuple[TouchStep, ...] = ()
    key: int = -1

    def touch(self, level: int) -> TouchStep | None:
        for step in self.steps:
            if step.ticks >= level:
                return step
        return None


@dataclass(frozen=True)
class TouchTable:
    grid: tuple[Fraction, ...]
    rows: tuple[TouchRow, ...]
    excluded: dict[str, int]
    retries: int


@dataclass(frozen=True)
class HorizonRow:
    day: date
    returns_bps: tuple[float | None, ...]


@dataclass(frozen=True)
class HorizonTable:
    grid_seconds: tuple[int, ...]
    rows: tuple[HorizonRow, ...]


@dataclass(frozen=True)
class CurvePoint:
    multiple: Fraction
    n: int
    days: int
    mean_bps: float | None


@dataclass(frozen=True)
class HorizonResult:
    grid_seconds: tuple[int, ...]
    n: tuple[int, ...]
    mean_bps: tuple[float, ...]
    se_bps: tuple[float, ...]
    peak_seconds: int
    T_seconds: int
    alternate_T_seconds: tuple[int, int]
    alternate_steps_apart: int
    alternate_flagged: bool
    stop: str | None


@dataclass(frozen=True)
class Variant:
    name: str
    crossing: Fraction | None
    flagged: bool


@dataclass(frozen=True)
class AdverseResult:
    curve: tuple[CurvePoint, ...]
    excluded: dict[str, int]
    retries: int
    hi: Fraction | None = None
    crossing: Fraction | None = None
    interval: tuple[Fraction, Fraction] | None = None
    band: Fraction | None = None
    centre: Fraction | None = None
    moved: bool = False
    premium_bps: float | None = None
    premium_counted: int = 0
    variants: tuple[Variant, ...] = ()
    stop: str | None = None


@dataclass(frozen=True)
class TercileResult:
    tercile: int
    n: int
    days: int
    hi: Fraction | None
    crossing: Fraction | None
    testable: bool


@dataclass(frozen=True)
class PairResult:
    first: int
    second: int
    difference: Fraction
    lo: Fraction
    hi: Fraction
    rejected: bool


@dataclass(frozen=True)
class ScalingResult:
    cuts: tuple[float, ...]
    terciles: tuple[TercileResult, ...]
    pairs: tuple[PairResult, ...]
    rejected: bool


@dataclass(frozen=True)
class TargetResult:
    curve: tuple[CurvePoint, ...]
    excluded: dict[str, int]
    retries: int
    hi: Fraction | None = None
    target: Fraction | None = None
    interval: tuple[Fraction, Fraction] | None = None
    disarmed_share: float | None = None
    later_share: float | None = None
    stop: str | None = None


def _cents(price: Decimal) -> int:
    scaled = price * 100
    if scaled != scaled.to_integral_value():
        raise ValueError(f"fractional cent {price}")
    return int(scaled)


def _valid(quote: NBBOQuote) -> bool:
    return classify(quote.bid, quote.ask, quote.bid_size, quote.ask_size) is QuoteQuality.VALID


def _next_valid(quotes: Sequence[NBBOQuote], start: int) -> int | None:
    for index in range(start, len(quotes)):
        if _valid(quotes[index]):
            return index
    return None


def _last_valid(quotes: Sequence[NBBOQuote], end: int) -> int | None:
    for index in range(end, -1, -1):
        if _valid(quotes[index]):
            return index
    return None


def _release_index(quotes: Sequence[NBBOQuote], sequence: int) -> int:
    for index, quote in enumerate(quotes):
        if quote.sequence == sequence:
            return index
    raise ValueError(f"release quote {sequence} is not on the tape")


def _level(multiple: Fraction, spread_ticks: int) -> int:
    return max(1, math.floor(multiple * spread_ticks))


def _depth(quote: NBBOQuote, side: Side) -> int:
    return quote.ask_size if side is Side.BUY else quote.bid_size


def _attempt(
    decision: int, side: Side, quotes: Sequence[NBBOQuote], pricing: Pricing
) -> tuple[NBBOQuote | None, int | None]:
    """Mirror submit and the deferred flush: (pricing quote, None), (None, rejecting index),
    or (None, None) when the order never reaches arrival."""
    quote = quotes[decision]
    if quote.bid >= quote.ask:
        return None, decision
    if pricing.order_latency_ns <= 0:
        if _depth(quote, side) <= 0:
            return None, decision
        return quote, None
    clock = quote.exchange_timestamp_ns + pricing.market_data_latency_ns
    arrival = max(clock, quote.exchange_timestamp_ns) + pricing.order_latency_ns
    ticks = 0
    for index in range(decision + 1, len(quotes)):
        current = quotes[index]
        ticks += 1
        if current.exchange_timestamp_ns < arrival:
            if ticks >= pricing.max_resting_ticks:
                return None, index
            continue
        at = current if current.exchange_timestamp_ns == arrival else quotes[index - 1]
        if at.bid >= at.ask or _depth(at, side) <= 0:
            return None, index
        return at, None
    return None, None


def _fill(
    quote: NBBOQuote, side: Side, quantity: int, reason: str, pricing: Pricing
) -> tuple[Decimal, tuple[tuple[Decimal, int, Decimal], ...]]:
    acks: list[OrderAck] = []
    request = OrderRequest(
        timestamp_ns=0,
        correlation_id="reprice",
        sequence=0,
        order_id="reprice",
        symbol=quote.symbol,
        side=side,
        order_type=OrderType.MARKET,
        quantity=quantity,
        reason=reason,
    )
    append_market_fill_acks(
        acks,
        SequenceGenerator(thread_safe=False),
        pricing.cost_model,
        request,
        quote,
        0,
        market_impact_factor=pricing.market_impact_factor,
        max_impact_half_spreads=pricing.max_impact_half_spreads,
        stop_slippage_half_spreads=pricing.stop_slippage_half_spreads,
        within_l1_impact_factor=pricing.within_l1_impact_factor,
        permanent_impact_coefficient=pricing.permanent_impact_coefficient,
        stop_depth_depletion_factor=pricing.stop_depth_depletion_factor,
    )
    fills: list[tuple[Decimal, int, Decimal]] = []
    for ack in acks:
        if ack.fill_price is None:
            raise ValueError("fill ack without a price")
        fills.append((ack.fill_price, ack.filled_quantity, ack.fees))
    gross = sum((price * qty for price, qty, _ in fills), start=Decimal(0))
    fees = sum((fee for _, _, fee in fills), start=Decimal(0))
    net = gross - fees if side is Side.SELL else -gross - fees
    return net * 100, tuple(fills)


def reprice(
    decision: int,
    side: Side,
    quantity: int,
    reason: str,
    quotes: Sequence[NBBOQuote],
    pricing: Pricing,
) -> Priced | None:
    """D-294 A4. A rejection retries at the next VALID quote after it; None is no fill."""
    retries = 0
    index = decision
    while True:
        at, rejected = _attempt(index, side, quotes, pricing)
        if at is not None:
            net, fills = _fill(at, side, quantity, reason, pricing)
            return Priced(net, retries, fills)
        if rejected is None:
            return None
        following = _next_valid(quotes, rejected + 1)
        if following is None:
            return None
        retries += 1
        index = following


def _excursions(
    kind: str,
    entry: Entry,
    quotes: Sequence[NBBOQuote],
    release: int,
    deadline: int,
    quiet_limit_ns: int,
) -> Iterator[tuple[int, int]]:
    """(quote index, ticks per share) for each quote that can touch, before the deadline quote."""
    sign = 1 if entry.side == "LONG" else -1
    qty = entry.quantity
    book = _last_valid(quotes, release)
    for index in range(release + 1, deadline):
        quote = quotes[index]
        valid = _valid(quote)
        if kind == "adverse":
            if valid:
                book = index
            if book is None:
                continue
            marked = quotes[book]
            mark = _cents(marked.bid if sign == 1 else marked.ask)
            loss = sign * (entry.entry_cost_cents - mark * qty)
            yield index, loss // qty
            continue
        quiet = quote.exchange_timestamp_ns - quotes[index - 1].exchange_timestamp_ns
        if not valid or quiet > quiet_limit_ns:
            continue
        mark = _cents(quote.bid if sign == 1 else quote.ask)
        gain = sign * (mark * qty - entry.entry_cost_cents)
        yield index, gain // qty


def entry_spread_ticks(quotes: Sequence[NBBOQuote], release_sequence: int) -> int | None:
    """Spread of the last VALID quote at or before the first quote after the release
    quote (0 if none); None when no quote follows the release quote."""
    first = _release_index(quotes, release_sequence) + 1
    if first >= len(quotes):
        return None
    book = _last_valid(quotes, first)
    return 0 if book is None else _cents(quotes[book].ask) - _cents(quotes[book].bid)


def _row(
    kind: str,
    key: int,
    entry: Entry,
    quotes: Sequence[NBBOQuote],
    pricing: Pricing,
    horizon_ns: int,
    cutoff_ns: int,
    quiet_limit_ns: int,
    grid: tuple[Fraction, ...],
) -> tuple[TouchRow, int] | str:
    release = _release_index(quotes, entry.release_sequence)
    first = release + 1
    spread = entry_spread_ticks(quotes, entry.release_sequence)
    if spread is None:
        return "NO_DEADLINE_QUOTE"
    if spread == 0:
        return "ZERO_SPREAD"
    deadline_ns = min(entry.fill_ts_ns + horizon_ns, entry.close_ns - cutoff_ns)
    deadline = next(
        (i for i in range(first, len(quotes)) if quotes[i].exchange_timestamp_ns >= deadline_ns),
        None,
    )
    if deadline is None:
        return "NO_DEADLINE_QUOTE"
    exit_side = Side.SELL if entry.side == "LONG" else Side.BUY
    final = reprice(deadline, exit_side, entry.quantity, "HORIZON", quotes, pricing)
    if final is None:
        return "NO_FILL"
    retries = final.retries
    reason = "ADVERSE_EXCURSION" if kind == "adverse" else "FAVORABLE_EXCURSION"
    notional = Decimal(entry.entry_cost_cents)
    steps: list[TouchStep] = []
    best = 0
    for index, ticks in _excursions(kind, entry, quotes, release, deadline, quiet_limit_ns):
        if ticks <= best:
            continue
        best = ticks
        priced = reprice(index, exit_side, entry.quantity, reason, quotes, pricing)
        if priced is None:
            return "NO_FILL"
        retries += priced.retries
        bps = float((final.net_cents - priced.net_cents) * 10000 / notional)
        quote = quotes[index]
        steps.append(TouchStep(ticks, bps, quote.sequence, quote.exchange_timestamp_ns))
    row = TouchRow(entry.day, spread, (), tuple(steps), key)
    continuation: list[float | None] = []
    for multiple in grid:
        step = row.touch(_level(multiple, spread))
        continuation.append(None if step is None else step.continuation_bps)
    return TouchRow(entry.day, spread, tuple(continuation), tuple(steps), key), retries


def _table(
    kind: str,
    entries: Sequence[Entry],
    tapes: Mapping[tuple[str, date], Sequence[NBBOQuote]],
    pricing: Pricing,
    horizon_ns: int,
    cutoff_ns: int,
    quiet_limit_ns: int,
    grid: tuple[Fraction, ...],
) -> TouchTable:
    excluded = dict.fromkeys(EXCLUSIONS, 0)
    rows: list[TouchRow] = []
    retries = 0
    for key, entry in enumerate(entries):
        quotes = tapes[(entry.symbol, entry.day)]
        outcome = _row(
            kind, key, entry, quotes, pricing, horizon_ns, cutoff_ns, quiet_limit_ns, grid
        )
        if isinstance(outcome, str):
            excluded[outcome] += 1
            continue
        row, used = outcome
        rows.append(row)
        retries += used
    return TouchTable(grid, tuple(rows), excluded, retries)


def adverse_table(
    entries: Sequence[Entry],
    tapes: Mapping[tuple[str, date], Sequence[NBBOQuote]],
    pricing: Pricing,
    horizon_ns: int,
    cutoff_ns: int,
) -> TouchTable:
    """D-294 A1-A4: worst-side loss on the last VALID book, stop versus deadline exit."""
    return _table("adverse", entries, tapes, pricing, horizon_ns, cutoff_ns, 0, ADVERSE_GRID)


def favorable_table(
    entries: Sequence[Entry],
    tapes: Mapping[tuple[str, date], Sequence[NBBOQuote]],
    pricing: Pricing,
    horizon_ns: int,
    cutoff_ns: int,
    quiet_limit_ns: int,
) -> TouchTable:
    """D-296: net gain on a VALID, non-quiet quote, take profit versus deadline exit."""
    return _table(
        "favorable",
        entries,
        tapes,
        pricing,
        horizon_ns,
        cutoff_ns,
        quiet_limit_ns,
        FAVORABLE_GRID,
    )


def sensitivity_pricings(pricing: Pricing) -> dict[str, Pricing]:
    """D-294 A9 variants: no stop surcharge and no depletion; both latencies doubled."""
    return {
        "no_surcharge": Pricing(
            cost_model=pricing.cost_model,
            market_data_latency_ns=pricing.market_data_latency_ns,
            order_latency_ns=pricing.order_latency_ns,
            max_resting_ticks=pricing.max_resting_ticks,
            market_impact_factor=pricing.market_impact_factor,
            max_impact_half_spreads=pricing.max_impact_half_spreads,
            stop_slippage_half_spreads=Decimal(1),
            within_l1_impact_factor=pricing.within_l1_impact_factor,
            permanent_impact_coefficient=pricing.permanent_impact_coefficient,
            stop_depth_depletion_factor=Decimal(1),
        ),
        "latency_x2": Pricing(
            cost_model=pricing.cost_model,
            market_data_latency_ns=2 * pricing.market_data_latency_ns,
            order_latency_ns=2 * pricing.order_latency_ns,
            max_resting_ticks=pricing.max_resting_ticks,
            market_impact_factor=pricing.market_impact_factor,
            max_impact_half_spreads=pricing.max_impact_half_spreads,
            stop_slippage_half_spreads=pricing.stop_slippage_half_spreads,
            within_l1_impact_factor=pricing.within_l1_impact_factor,
            permanent_impact_coefficient=pricing.permanent_impact_coefficient,
            stop_depth_depletion_factor=pricing.stop_depth_depletion_factor,
        ),
    }


def _mid(quote: NBBOQuote) -> Decimal:
    return (quote.bid + quote.ask) / 2


def forward_returns(
    entry: Entry,
    quotes: Sequence[NBBOQuote],
    cutoff_ns: int,
    grid_seconds: tuple[int, ...] = H_GRID_SECONDS,
) -> HorizonRow:
    """D-294 H1. None where the entry does not count at h."""
    release = _release_index(quotes, entry.release_sequence)
    start = _last_valid(quotes, release)
    if start is None:
        return HorizonRow(entry.day, tuple(None for _ in grid_seconds))
    start_mid = _mid(quotes[start])
    sign = 1 if entry.side == "LONG" else -1
    out: list[float | None] = []
    end = start
    cursor = start + 1
    for h in grid_seconds:
        end_ns = entry.fill_ts_ns + h * _NS_PER_SECOND
        if end_ns >= entry.close_ns - cutoff_ns:
            out.append(None)
            continue
        while cursor < len(quotes) and quotes[cursor].exchange_timestamp_ns <= end_ns:
            if _valid(quotes[cursor]):
                end = cursor
            cursor += 1
        change = (_mid(quotes[end]) - start_mid) / start_mid * 10000
        out.append(float(sign * change))
    return HorizonRow(entry.day, tuple(out))


def horizon_table(
    entries: Sequence[Entry],
    tapes: Mapping[tuple[str, date], Sequence[NBBOQuote]],
    cutoff_ns: int,
) -> HorizonTable:
    rows = tuple(
        forward_returns(entry, tapes[(entry.symbol, entry.day)], cutoff_ns) for entry in entries
    )
    return HorizonTable(H_GRID_SECONDS, rows)


def horizon_n(table: HorizonTable) -> tuple[int, ...]:
    """Entries counting at each h (D-294 H1)."""
    return tuple(
        sum(1 for row in table.rows if row.returns_bps[k] is not None)
        for k in range(len(table.grid_seconds))
    )


def _fit(
    rows: Sequence[HorizonRow], k_count: int
) -> tuple[list[int], list[float], list[float], int, int]:
    ns: list[int] = []
    means: list[float] = []
    ses: list[float] = []
    for k in range(k_count):
        values: list[float] = []
        days: list[date] = []
        for row in rows:
            value = row.returns_bps[k]
            if value is not None:
                values.append(value)
                days.append(row.day)
        estimate = cluster_mean(values, days)
        ns.append(estimate.n)
        means.append(estimate.mean)
        ses.append(estimate.se)
    peak = 0
    for k in range(1, k_count):
        if means[k] > means[peak]:
            peak = k
    floor = means[peak] - ses[peak]
    chosen = next(k for k in range(k_count) if means[k] >= floor)
    return ns, means, ses, peak, chosen


def calibrate_horizon(table: HorizonTable) -> HorizonResult:
    """D-294 H2-H3."""
    grid = table.grid_seconds
    ns, means, ses, peak, chosen = _fit(table.rows, len(grid))
    stop: str | None = None
    if peak == len(grid) - 1:
        stop = "PEAK_AT_END"
    elif means[peak] <= 0:
        stop = "NOT_POSITIVE"
    days = sorted({row.day for row in table.rows})
    even = set(days[0::2])
    halves: list[int] = []
    for keep in (even, set(days) - even):
        _, _, _, _, half = _fit([row for row in table.rows if row.day in keep], len(grid))
        halves.append(half)
    apart = abs(halves[0] - halves[1])
    return HorizonResult(
        grid_seconds=grid,
        n=tuple(ns),
        mean_bps=tuple(means),
        se_bps=tuple(ses),
        peak_seconds=grid[peak],
        T_seconds=grid[chosen],
        alternate_T_seconds=(grid[halves[0]], grid[halves[1]]),
        alternate_steps_apart=apart,
        alternate_flagged=apart > ALTERNATE_STEPS,
        stop=stop,
    )


def curve(rows: Sequence[TouchRow], grid: tuple[Fraction, ...]) -> tuple[CurvePoint, ...]:
    points: list[CurvePoint] = []
    for k, multiple in enumerate(grid):
        values: list[float] = []
        days: set[date] = set()
        for row in rows:
            value = row.continuation[k]
            if value is not None:
                values.append(value)
                days.add(row.day)
        mean = statistics.fmean(values) if values else None
        points.append(CurvePoint(multiple, len(values), len(days), mean))
    return tuple(points)


def _hi_index(points: Sequence[CurvePoint]) -> int | None:
    """D-294 A5 support, contiguous from the start of the grid."""
    hi: int | None = None
    for k, point in enumerate(points):
        if point.n < MIN_ENTRIES or point.days < MIN_DAYS:
            break
        hi = k
    return hi


def _crossing_index(points: Sequence[CurvePoint], hi: int) -> int | None:
    for k in range(hi + 1):
        mean = points[k].mean_bps
        if mean is not None and mean <= 0:
            return k
    return None


def _day_sums(rows: Sequence[TouchRow], hi: int) -> dict[date, tuple[list[float], list[int]]]:
    sums: dict[date, tuple[list[float], list[int]]] = {}
    for row in rows:
        total, count = sums.setdefault(row.day, ([0.0] * (hi + 1), [0] * (hi + 1)))
        for k in range(hi + 1):
            value = row.continuation[k]
            if value is not None:
                total[k] += value
                count[k] += 1
    return sums


def _draw_crossing(
    chosen: Sequence[date],
    sums: Mapping[date, tuple[list[float], list[int]]],
    grid: tuple[Fraction, ...],
    hi: int,
) -> Fraction:
    present = [sums[day] for day in chosen if day in sums]
    for k in range(hi + 1):
        total = 0.0
        count = 0
        for day_total, day_count in present:
            total += day_total[k]
            count += day_count[k]
        if count and total / count <= 0:
            return grid[k]
    return grid[hi] + GRID_STEP


def _interval(
    rows: Sequence[TouchRow], grid: tuple[Fraction, ...], hi: int, seed: int
) -> tuple[Fraction, Fraction]:
    """80% day-block bootstrap interval of the crossing; no crossing counts as hi + 0.25."""
    days = sorted({row.day for row in rows})
    sums = _day_sums(rows, hi)
    rng = random.Random(seed)
    g = len(days)
    draws: list[Fraction] = []
    for _ in range(DRAWS):
        chosen = [days[rng.randrange(g)] for _ in range(g)]
        draws.append(_draw_crossing(chosen, sums, grid, hi))
    draws.sort()
    return draws[INTERVAL_80[0]], draws[INTERVAL_80[1]]


def premium(table: TouchTable, centre: Fraction, band: Fraction) -> tuple[float, int]:
    """D-294 A8: (premium_bps, entries whose lowest level is <= s)."""
    if not table.rows:
        return 0.0, 0
    total = 0.0
    counted = 0
    for row in table.rows:
        s = row.spread_ticks
        centre_ticks = _level(centre, s)
        half = max(0, math.floor(band / 2 * s))
        levels = range(centre_ticks - half, centre_ticks + half + 1)
        values: list[float] = []
        for level in levels:
            step = row.touch(level)
            values.append(0.0 if step is None else step.continuation_bps)
        total += sum(values) / len(values)
        if centre_ticks - half <= s:
            counted += 1
    return total / len(table.rows), counted


def _variant(name: str, table: TouchTable, base: Fraction, band: Fraction) -> Variant:
    points = curve(table.rows, table.grid)
    hi = _hi_index(points)
    index = None if hi is None else _crossing_index(points, hi)
    crossing = None if index is None else table.grid[index]
    flagged = crossing is None or abs(crossing - base) > band
    return Variant(name, crossing, flagged)


def calibrate_adverse(
    table: TouchTable, variants: Mapping[str, TouchTable] | None = None
) -> AdverseResult:
    """D-294 A5-A9."""
    points = curve(table.rows, table.grid)
    base = AdverseResult(points, dict(table.excluded), table.retries)
    hi_index = _hi_index(points)
    if hi_index is None:
        return replace(base, stop="NO_SUPPORT")
    hi = table.grid[hi_index]
    cross_index = _crossing_index(points, hi_index)
    if cross_index is None:
        return replace(base, hi=hi, stop="CROSSING_ABOVE_HI")
    crossing = table.grid[cross_index]
    interval = _interval(table.rows, table.grid, hi_index, ADVERSE_SEED)
    band = max(MIN_BAND, Fraction(math.ceil((interval[1] - interval[0]) * 2), 2))
    centre = max(crossing, LO_MULTIPLE + band / 2)
    premium_bps, counted = premium(table, centre, band)
    reported = tuple(
        _variant(name, variant, crossing, band)
        for name, variant in sorted((variants or {}).items())
    )
    return replace(
        base,
        hi=hi,
        crossing=crossing,
        interval=interval,
        band=band,
        centre=centre,
        moved=centre != crossing,
        premium_bps=premium_bps,
        premium_counted=counted,
        variants=reported,
        stop="BAND_ABOVE_HI" if centre + band / 2 > hi else None,
    )


def spread_scaling(table: TouchTable, band: Fraction) -> ScalingResult:
    """D-295: per-tercile crossings and the paired day-block bootstrap of their differences."""
    cuts = tercile_cuts([float(row.spread_ticks) for row in table.rows])
    groups: dict[int, list[TouchRow]] = {1: [], 2: [], 3: []}
    for row in table.rows:
        groups[vol_bucket(float(row.spread_ticks), cuts)].append(row)
    terciles: list[TercileResult] = []
    points_value: dict[int, Fraction] = {}
    sums: dict[int, dict[date, tuple[list[float], list[int]]]] = {}
    his: dict[int, int] = {}
    for tercile, rows in groups.items():
        points = curve(rows, table.grid)
        hi_index = _hi_index(points)
        days = len({row.day for row in rows})
        if hi_index is None:
            terciles.append(TercileResult(tercile, len(rows), days, None, None, False))
            continue
        index = _crossing_index(points, hi_index)
        crossing = None if index is None else table.grid[index]
        terciles.append(
            TercileResult(tercile, len(rows), days, table.grid[hi_index], crossing, True)
        )
        points_value[tercile] = table.grid[hi_index] + GRID_STEP if crossing is None else crossing
        sums[tercile] = _day_sums(rows, hi_index)
        his[tercile] = hi_index
    pairs = [(a, b) for a in (1, 2, 3) for b in (1, 2, 3) if a < b and a in his and b in his]
    differences: dict[tuple[int, int], list[Fraction]] = {pair: [] for pair in pairs}
    all_days = sorted({row.day for row in table.rows})
    g = len(all_days)
    rng = random.Random(SCALING_SEED)
    if pairs:
        for _ in range(DRAWS):
            chosen = [all_days[rng.randrange(g)] for _ in range(g)]
            drawn = {
                tercile: _draw_crossing(chosen, sums[tercile], table.grid, his[tercile])
                for tercile in his
            }
            for a, b in pairs:
                differences[(a, b)].append(drawn[a] - drawn[b])
    results: list[PairResult] = []
    for a, b in pairs:
        ordered = sorted(differences[(a, b)])
        lo = ordered[INTERVAL_SCALING[0]]
        hi = ordered[INTERVAL_SCALING[1]]
        difference = points_value[a] - points_value[b]
        rejected = abs(difference) > band and (lo > 0 or hi < 0)
        results.append(PairResult(a, b, difference, lo, hi, rejected))
    return ScalingResult(
        tuple(cuts),
        tuple(terciles),
        tuple(results),
        any(pair.rejected for pair in results),
    )


def _later_share(
    table: TouchTable,
    target: Fraction,
    adverse: TouchTable | None,
    adverse_centre: Fraction | None,
) -> float | None:
    if adverse is None or adverse_centre is None:
        return None
    by_key = {row.key: row for row in adverse.rows}
    touches = 0
    later = 0
    for row in table.rows:
        step = row.touch(_level(target, row.spread_ticks))
        if step is None:
            continue
        touches += 1
        other = by_key.get(row.key)
        if other is None:
            continue
        stop = other.touch(_level(adverse_centre, other.spread_ticks))
        if stop is not None and stop.exchange_ns < step.exchange_ns:
            later += 1
    return later / touches if touches else None


def calibrate_target(
    table: TouchTable,
    fee_round_trip_ticks: int,
    adverse: TouchTable | None = None,
    adverse_centre: Fraction | None = None,
) -> TargetResult:
    """D-296. STOP, never clamp."""
    points = curve(table.rows, table.grid)
    excluded = dict(table.excluded)
    hi_index = _hi_index(points)
    if hi_index is None:
        return TargetResult(points, excluded, table.retries, stop="NO_SUPPORT")
    hi = table.grid[hi_index]
    index = _crossing_index(points, hi_index)
    if index is None:
        return TargetResult(points, excluded, table.retries, hi=hi, stop="NO_CROSSING")
    target = table.grid[index]
    interval = _interval(table.rows, table.grid, hi_index, TARGET_SEED)
    disarmed = sum(
        1
        for row in table.rows
        if fixed_disarmed(_level(target, row.spread_ticks), row.spread_ticks, fee_round_trip_ticks)
    ) / len(table.rows)
    stop: str | None = None
    if target <= 1:
        stop = "TARGET_INSIDE"
    elif disarmed > DISARMED_LIMIT:
        stop = "DISARMED"
    return TargetResult(
        points,
        excluded,
        table.retries,
        hi=hi,
        target=target,
        interval=interval,
        disarmed_share=disarmed,
        later_share=_later_share(table, target, adverse, adverse_centre),
        stop=stop,
    )


def fee_ticks(round_trip_fees_per_share_usd: Sequence[Decimal]) -> int:
    """D-297: ceiling of the median round-trip fee per share in ticks, at least 1."""
    median = Decimal(statistics.median(round_trip_fees_per_share_usd))
    return max(1, math.ceil(median / _TICK_USD))


def _number(value: Fraction) -> int | float:
    if value.denominator == 1:
        return int(value)
    if (value / GRID_STEP).denominator != 1:
        raise ValueError(f"{value} is not a multiple of 0.25")
    return float(value)


def assemble_policy(
    *,
    archetype: str,
    horizon: HorizonResult,
    adverse: AdverseResult,
    target: TargetResult | None,
    fee_round_trip_ticks: int,
    curve_ref: str,
) -> dict[str, Any]:
    """D-297: one exit_policy block in spread form, favorable.form fixed."""
    if horizon.stop is not None or adverse.stop is not None:
        raise ValueError("a stopped calibration cannot be assembled")
    if (
        adverse.centre is None
        or adverse.band is None
        or adverse.hi is None
        or adverse.crossing is None
        or adverse.premium_bps is None
    ):
        raise ValueError("adverse calibration is incomplete")
    if archetype == "liquidity_provision":
        if target is None or target.stop is not None or target.target is None:
            raise ValueError("liquidity_provision needs a calibrated target")
        target_multiple = target.target
    elif archetype == "informed_flow_following":
        target_multiple = Fraction(INFORMED_TARGET_MULTIPLE)
    else:
        raise ValueError(f"archetype {archetype!r} is not calibrated here")
    return {
        "archetype": archetype,
        "curve_ref": curve_ref,
        "fee_round_trip_ticks": fee_round_trip_ticks,
        "horizon": {
            "T_seconds": horizon.T_seconds,
            "cutoff_before_close_seconds": CUTOFF_SECONDS,
        },
        "adverse": {
            "centre_spread_multiple": _number(adverse.centre),
            "band_spread_multiple": _number(adverse.band),
            "lo_spread_multiple": _number(LO_MULTIPLE),
            "hi_spread_multiple": _number(adverse.hi),
            "crossing_spread_multiple": _number(adverse.crossing),
            "premium_bps": adverse.premium_bps,
            "blind_limit_seconds": BLIND_LIMIT_SECONDS,
        },
        "favorable": {
            "form": "fixed",
            "quiet_limit_seconds": QUIET_LIMIT_SECONDS,
            "target_spread_multiple": _number(target_multiple),
        },
    }


def _plain(value: Any) -> Any:
    if is_dataclass(value) and not isinstance(value, type):
        return {item.name: _plain(getattr(value, item.name)) for item in fields(value)}
    if isinstance(value, Fraction):
        return _number(value) if (value / GRID_STEP).denominator == 1 else str(value)
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Mapping):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_plain(item) for item in value]
    return value


def curve_document(
    alpha_id: str,
    *,
    horizon: HorizonResult,
    adverse: AdverseResult,
    scaling: ScalingResult | None,
    target: TargetResult | None,
    fee_round_trip_ticks: int,
    inputs: Mapping[str, Any],
) -> bytes:
    """D-297: canonical JSON (sorted keys, UTF-8, one final newline), without its own name.

    The caller records in ``inputs`` the pricing settings, T, the cutoff, the entry
    and day counts and the seeds.
    """
    body = {
        "alpha_id": alpha_id,
        "horizon": _plain(horizon),
        "adverse": _plain(adverse),
        "scaling": _plain(scaling),
        "target": _plain(target),
        "fee_round_trip_ticks": fee_round_trip_ticks,
        "inputs": _plain(inputs),
    }
    text = json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False, indent=2)
    return (text + "\n").encode("utf-8")


def curve_ref(alpha_id: str, document: bytes) -> str:
    return f"p14e_{alpha_id}_{hashlib.sha256(document).hexdigest()[:12]}"
