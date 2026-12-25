> Where docs/architecture/target/production/ differs from this sheet, production/ wins (D-310, REL-3).

# Contracts

Final state of every contract, all renames applied. Each constraint carries its reason,
because an unexplained constraint is a candidate for "helpful" simplification.
Departures from v2 are tagged `[A-nn]` and justified in `amendments.md`.

Units everywhere inside the engine: prices in **whole cents** (int), times in **whole ns**
(int), distances in **whole ticks** (int, tick = 1 cent for this universe). No float, no
Decimal arithmetic on the decision path. *Reason:* a fractional tick can only mean a
price was averaged, interpolated or damaged, and a decimal cannot hold a 19-digit ns
timestamp exactly.

Ordering: by the platform event `sequence`, never by timestamp. Durations: by
`exchange_timestamp_ns` of the quote, the one declared feed clock [A-06]. *Reason:* the
measured feed has timestamp ties (854 in one session, `feed.md` F2); sequence does not tie.

---

## 0. Placement and wiring (feelies)

| Part | Owner | Module set | Talks to others by |
|---|---|---|---|
| Mark rail | engine 7 portfolio (`portfolio/mark_rail.py`, `MarkRail`) | `portfolio` | the kernel calls `MarkRailProtocol.on_quote(quote)` right after the book-mark update and before publishing the quote, and publishes the returned `MarkRailUpdate` (stream `mark_rail`, owner `MarkRail`) |
| Slice fills | kernel (`Orchestrator`) | — | after each per-strategy slice write on a fill, publishes `SlicePositionUpdate` (stream `slice_position`) [A-17] |
| Position cell, both gates, precedence | engine 13 position [A-01] (`position/engine.py`, `PositionEngine`) | `position` (13th member of the "Engine module sets" independence contract) | subscribes `MarkRailUpdate`, `SlicePositionUpdate`, `Signal`, `OrderAck` (its own exit orders, D-217); publishes `PositionSnapshot`, `GateDecision`, `PositionClosed`, `DeRiskRequirement` (stream `position`) |
| Entry refusal at birth | engine 9 execution, admission [A-04] | `execution` | reads the latest `MarkRailUpdate` fact for the name |
| Exit plan | engine 9 execution | `execution` / kernel copy site | consumes `DeRiskRequirement` with `source_layer="POSITION"` |
| Veto and safety exits | engine 8 risk | `risk` | unchanged: `check_order` on every order; `FORCE_FLATTEN`, `DATA_*`, kill switch outrank everything here |

Engine 13 imports only `core` (and `bus` if the tier contract allows it for engines).
Zero engine-to-engine pairs, same as the other twelve. *Reason:* the battery runs on an
isolated engine; an import from engine 7 would make every rail change a cell change.

**Ownership rule.** A strategy slice `(strategy_id, symbol)` is *owned* by engine 13 if and
only if its alpha declares `exit_policy`. For an owned slice, no other author may emit an
exit except engine 8's safety exits [A-08]. Build rejects an alpha with `exit_policy` that
also declares `hazard_exit` or `safety_exit_policy`, and rejects any config with
`exit_policy` alphas while the platform stop/trail policy is enabled. *Reason:* two authors
that can both reduce exposure, on different triggers, with no arbitration, is how a
platform double-flattens (phase2 F.4).

**Mode rule.** `build_platform` raises `ConfigurationError` if the engine is enabled and the
mode is not BACKTEST [A-02]. Loud refusal, never a silent run without the engine. The check
lives in the mode seam (`execution/backend.py`, `refuse_position_engine_outside_backtest`),
the only place outside `_create_backend` where the platform may branch on mode.

**Enabling.** Until P-15, the engine is enabled only by
`build_platform(..., enable_position_engine=True)`; there is no config field, so the config
hash cannot move. From P-15, enabled means: at least one loaded alpha declares `exit_policy`.
Disabled means nothing of the engine is constructed and none of its event types is published.

**Event types.** Field lists are authoritative in `src/feelies/core/events.py` and pinned by
`PINNED_PAYLOAD` (S-09). This document states meaning; the code states shape. Nested payloads:
`RailOrientation`, `PositionExtreme`, `PositionFillLeg`, `ExitTriggeredPath`.

**Structural checks that cover this engine.** T7 (`tests/position_engine`) runs the S15
runtime-subset check on an enabled build, so every runtime subscription of the engine must be
declared. The S14 dynamic forbidden-reads probe builds with the engine enabled, so engine 13's
runtime reads are probed; a negative probe (a forbidden `RegimeState` subscription) was shown
to fail it.

---

## 1. Mark rail (engine 7)

**Job.** For one name, on every quote, publish what can be paid, what the position is
worth, what a forced exit would get, and every fact needed to judge whether to trust
those prices. It reports; it never judges.

**Reads.** `NBBOQuote`: `symbol`, `bid`, `ask`, `bid_size`, `ask_size`,
`exchange_timestamp_ns`, platform `sequence`. The feed-interruption fact from ingestion
(`feed_gap_before`). Run config: `S` (declared slippage, ticks) and `D` (dwell interval, ns)
[A-07].

**Emits.** One `MarkRailUpdate` per quote, per name, unconditionally, carrying **both**
orientations. *Reason (every quote):* "nothing changed" is never true — ages move and the
silence timer resets. *Reason (both orientations):* the rail never learns that positions
exist, so it can be run and replayed with zero positions open.

Per orientation (`long`, `short`; shown for long, mirrored for short):

| Field | Definition | Consumer |
|---|---|---|
| `paying_mark` | ask | admission (birth), cell (`entry_spread_ticks`) |
| `valuation_mark` | bid | cell arithmetic |
| `worst_side_mark` | worse of the two quoted sides for the exit direction (long: `min(bid, ask)`); a held price stands in for an absent side | adverse gate comparison [A-09] |
| `forced_exit_mark` | `worst_side_mark` worsened by `S` ticks | adverse, horizon, invalidation proposed price |
| `dwelled_exit_mark` | worst valuation-side price published over the trailing `D` (long: min bid in window); a held price stands in for an absent side; `None` before any usable value (D-204) | favorable proposed price |
| `dwell_window_clean` | no absence, crossing or feed gap anywhere in the window | favorable gate |
| `paying_size`, `valuation_size` | sizes at those quotes | diagnostic, audit |
| `paying_age_ns`, `valuation_age_ns` | since that side's price last **changed**; before any usable value, since the symbol's first quote (D-204) | context |
| `paying_side_absent`, `valuation_side_absent` | no price, or price with zero size; both sides when the quote's class is not VALID (D-62); an absent side's size is published as 0 (D-204) | gates |
| `paying_absent_for_ns`, `valuation_absent_for_ns` | 0 while present | gates |

Shared: `symbol_quiet_ns` (since any quote on this name), `locked` (bid == ask),
`crossed` (bid > ask), `feed_gap_before` (false until ingestion supplies it, F-P40-2), `warmed_up` (t − first-quote ts ≥ `D`, D-204),
`event_timestamp_ns`, `event_sequence` (published as `quote_sequence`; marks as `*_mark_cents`, D-204).

**Carries between events.** Current bid/ask and sizes; last-changed ts per side;
absent-since ts per side; last-quote ts; the symbol's first-quote ts (D-204); a rolling
window of every quote bounded by `D` (D-41). Nothing else.

**Step order (fixed).** feed-gap flag → update book sides (appear/disappear) → update
timers → push this quote into the window, then trim everything older than `D` → compute
both orientations → emit. *Reason:* trimming anywhere else makes the answer depend on when
the trim ran, not on the data.

**Forbidden to read.** Mid; any smoothed, modelled or interpolated price; trade prints;
wall clock; belief/indicator input; any other name's quotes.
*Reasons:* mid hands back half a spread per leg, silently, forever; a print is what
happened, not what is available; another name's quote makes the rail cross-sectional.

**Forbidden to do.** Interpolate across a gap; substitute the opposite side for an absent
one; fall back to a trade price; repair, clamp or discard a crossed book; reset an age
without a real price change; suppress an emission; order by anything but sequence.

**Book mark (engine 7 contract, phase2 L733/L765; A-18, D-21, D-22, D-24).** The book of
record values each position at the executable side for its direction — long at the bid, short
at the ask — by the same quote-quality rule as the rail (`feelies.core.quote_quality`). The
rule is applied at one point, the orchestrator's mark path, which is the only production
writer of marks (pinned by a static test). There, only a VALID quote moves the book. A
crossed, locked, zero-size-side or non-positive quote leaves the last valid bid, ask and
reference mid in place, and flags the symbol stale until the next VALID quote. The store
itself rejects only a non-positive side, retaining the last valid bid/ask. A position whose
symbol has no valid bid/ask is valued at its entry price and flagged stale. The mid is not a
valuation input. It survives only as `reference_mid`, the last VALID quote's mid, for sizing
and exposure notional (`basic_risk._resolve_mark`, `sized_intent_orders._resolve_mark`,
`sized_intent_legs.resolve_mark`, `total_exposure`). The post-exit hypothetical views value the same way, at `valuation_mark` for the hypothetical
direction, while their exposure notional keeps `reference_mid` (D-26). Other notional readers
of `reference_mid`: the composition layer's position lookup and the orchestrator's portfolio
net shadow. A static test pins that no production code values at the mid, in dotted or
getattr form.

---

## 2. Position cell (engine 13)

**Job.** One per owned slice episode. The only stateful object for a position. Holds what
was paid, the deadline, the running extremes; computes excursion; takes in invalidation;
resolves the exit; writes the closing record.

**Lifecycle** [A-03]:

```
            SlicePositionUpdate flat -> nonzero (owned slice)
                              |
                              v
   OPEN --(resolve picks a winner; one DeRiskRequirement emitted)--> EXITING
     |                                                                  |
     |  SlicePositionUpdate -> 0 caused by any other author             |  SlicePositionUpdate -> 0
     v  (engine 8 safety exit)                                          v
  CLOSED (reason EXTERNAL:<token>)                                    CLOSED (reason = winner)
```

- `CLOSED` is absorbing and deaf. *Reason:* without it a second path fires a moment later on
  a position already flat — two sells for one buy.
- In `EXITING`, gates still evaluate and every triggered path is logged. (G11, D-106) If the
  live exit order for a cell's requirement is acknowledged REJECTED, the engine re-emits the
  requirement at the next usable rail event with `order_id = cell_id + "|EXIT|" + attempt`
  (attempt counts from 1; N3's form becomes `cell_id|EXIT|1` for the first). Reason and
  deciding event are unchanged; each attempt is recorded; at most one live requirement at a
  time. *Rationale:* BLIND fires on unusable data, exactly when an exit order is most likely
  to be rejected; without re-emission the cell stays EXITING indefinitely. A higher-ranked
  path may escalate only if the live exit order is non-marketable; in this campaign every
  engine-13 exit is MARKET, so escalation is a no-op that is recorded, never acted on.
  (G10 is unchanged.)
- (D-95) In `EXITING`, a gate that triggers a path ranked above the live requirement's reason
  publishes its `GateDecision` with outcome `ESCALATION_NOOP`; no order.
  `PositionClosed.triggered_paths` lists every triggered path.
- (D-76) In `EXITING`, each exit fill reduces the cell's open quantity and is appended as a
  `PositionFillLeg`. The next rail event's snapshot uses the remaining quantity. A partial
  fill does not emit another requirement while one is live (G11, D-106). The cell closes when open quantity reaches 0.
  The closing record lists every exit leg. Economics are computed from the legs in integer cents.
- (D-81) At most one open cell per `(strategy_id, symbol)`. An opposite-direction fill while a
  cell is open closes it with `EXTERNAL:SIGN_FLIP` for the overlapping quantity; any excess
  births a new cell on that same fill.
- Every opened cell eventually closes.
- (D-84) `END_OF_TAPE`: when replay ends, every open cell closes with reason `END_OF_TAPE`.
  The proposed price is the executable exit side of the last usable rail update. No
  `DeRiskRequirement`, order or fill. Flags are evaluated at that update. These closes are
  published after the last replay event (outside any replay-index prefix). Production needs
  an end-of-replay hook (P-50); test harnesses finalize engines explicitly. `END_OF_TAPE`
  closes are counted and reported separately.
- (D-102) An `END_OF_TAPE` close with no usable exit-side value ever:
  `proposed_price_cents = None` and `closed_on_stale_data = True`. Economics skip such cells
  and report their count.

**Reads.** `MarkRailUpdate` for its name (valuation, worst-side, forced, dwelled marks and
all flags, passed through unaltered). `SlicePositionUpdate` for its slice (fill price, signed
fill quantity, fill ack sequence and timestamp, slice quantity and average entry after the
fill) [A-17]. `PositionUpdate` is not read: it is the symbol-net book, without strategy or fill
detail. `Signal` for its slice (invalidation intake). `OrderAck` for its own exit orders (D-217). The
session close fact for the birth date [A-11]. Both gate decisions (resolve phase only).
Run config.

**Frozen at birth** (never changes):
`cell_id` = `symbol|strategy_id|birth_fill_sequence|side`, with `|birth_ordinal` appended
only when that ordinal is at least 1. The formula is D-191: `birth_fill_sequence` is the
birth fill's `fill_timestamp_ns`. `side`. `declared_archetype`. `entry_spread_ticks` :=
s × (paying mark − valuation mark) on the first `MarkRailUpdate` for the symbol at or after the birth fill (D-215), 0 if a cell closes before any rail,
in the contract's units, with s = +1 for LONG and −1 for SHORT: positive in a normal book, zero when locked, negative when crossed (D-194).
`horizon_deadline_ns = min(birth_fill_ts + T, session_close_ns − cutoff_before_close_ns)`.
D-191 does not change this deadline: `birth_fill_ts` is that same fill timestamp, and the ordinal is only an id suffix.
*Reason:* a deadline you can nudge becomes a dial tuned until the backtest looks nice.

**Entry cost** [A-05, A-16]. `entry_cost_cents = Σ price_cents × qty` over the episode's entry
fills, an exact integer; `size = Σ qty`. (D-77) Later fills of the same entry order extend the
cell (`size` and `entry_cost_cents` accumulate). A fill of a different same-direction order
while a cell is open is a scale-in and is refused. Entry fills after birth come only from
partial fills of the same entry order; a same-side increase from a new signal is refused at
admission (§6). Every entry fill is in the closing record. A partial opposite
fill consumes those lots oldest first, and `entry_cost_cents` and `size` after it
are the sums over the lots that remain (D-196).

**Excursion accounting** (pure functions, recomputed from the entry cost every event, never
accumulated) [A-16]. Moves are exact integer cents over the **whole position**, not ticks per
share: the average entry of partial fills is a rational that per-share ticks cannot carry
exactly, while a whole-position total always can. `sign = +1` long, `−1` short.

```
move_now_cents    = sign × (valuation_mark_cents   × size − entry_cost_cents)
move_worst_cents  = sign × (worst_side_mark_cents  × size − entry_cost_cents)
move_forced_cents = sign × (forced_exit_mark_cents × size − entry_cost_cents)
move_now_bps      = 10000 × move_now_cents / entry_cost_cents      (derived, reporting only)
```

(D-99) A move field is `None` exactly when the mark it needs is `None`. The favorable gate
treats a `None` valuation as `VALUATION_SIDE_ABSENT`; adverse treats it as absent.

A per-share threshold of `X` ticks is compared exactly as `move ≥ X × size × tick_cents`
(tick = 1 cent in this universe). No division on the decision path.

*Reason (recompute):* nothing drifts, and a dropped event costs only the extremes.
*Reason (fixed bps denominator):* a moving denominator makes a fixed bps threshold drift.

**Running extremes** (`PositionExtreme`). (D-79) All extremes, including the trailing peak
`best_clean`, are seeded at the first CLEAN rail reading after birth (valuation side present,
not crossed, no `feed_gap_before` on that event). Until then they are unset and the trailing
form cannot fire. Never seeded at zero. (D-100) An unset extreme is `None`, on
`PositionSnapshot` and `PositionClosed`. Updated **before** the snapshot is frozen. After the
seed:

| Field | Absorbs | Carries |
|---|---|---|
| `best` / `worst` | every event, on `move_now_cents` | `sequence` of the event that set it, plus that event's `valuation_age_ns`, `valuation_side_absent`, `crossed`, `feed_gap_before` |
| `best_clean` | only events with valuation side present, not crossed, no feed gap | its `sequence` and `valuation_age_ns` (the flags are false by construction) |

*Reason (clean peak):* a crossed book flatters the favorable side; a trailing exit anchored
on it would chase a peak that never existed for the rest of the position's life. The
filter is facts, not thresholds, so no gate policy leaks into the cell.

**Invalidation intake** [A-10]. A `Signal` for an owned slice whose direction is FLAT or
opposite to the position latches `invalidation_pending` with the signal's sequence. It is
resolved at the next rail event for the name, inside one step with one frozen snapshot. A
REVERSE for an owned slice is treated as invalidation only; re-entry needs a later signal
after the cell closes.

**Step, two phases per rail event, per open cell, in `cell_id` order.**

1. *Advance.* Recompute moves, update extremes, freeze one immutable `PositionSnapshot`,
   publish it.
2. *Gates.* Both gates evaluate the **same** snapshot object as pure functions. Neither sees
   the other's output.
3. *Resolve.* Read the adverse decision, the favorable decision, the horizon predicate
   (`event_timestamp_ns ≥ horizon_deadline_ns`, unconditional on data quality) and
   `invalidation_pending`. Apply precedence. Transition. Emit at most one requirement.
   **The resolve phase may not alter any published value.** *Reason:* otherwise the snapshot
   the gates saw and the state that is written down drift apart.

**Precedence (total).** `ADVERSE > HORIZON > INVALIDATION > FAVORABLE`. Engine 8's safety
exits sit above all four by construction (they act on the book; the cell records the
result as `EXTERNAL`).

| Path | Proposed price | Wins over lower paths because |
|---|---|---|
| ADVERSE | `forced_exit_mark` | price vs FAVORABLE; label vs HORIZON/INVALIDATION (same price) |
| HORIZON | `forced_exit_mark` | label: the declared censor is the identification device |
| INVALIDATION | `forced_exit_mark` | price vs FAVORABLE |
| FAVORABLE | `dwelled_exit_mark` | never wins a tie |

The requirement's proposed price is the worst among triggered candidates, and its reason is
the highest-ranked triggered path. *Reason:* resolving toward the better outcome is
optimistic by exactly the worst events in the sample, and a wrong label corrupts the exit
mix the levels are judged by.

**Emits.**
- `PositionSnapshot`, every rail event, every open cell: `cell_id`, `state`, `rail_sequence`,
  `size`, `entry_cost_cents`, `entry_spread_ticks`, `horizon_deadline_ns`, the three moves in
  cents, the three extremes, the position side's `RailOrientation` and the shared rail flags,
  unaltered. Cleans nothing, defaults nothing.
- `DeRiskRequirement` (at most one live requirement at a time; a REJECTED ack is re-emitted
  per G11, D-106; `END_OF_TAPE` emits none, D-84): `source_layer="POSITION"`, slice-scoped,
  reason one of `ADVERSE_EXCURSION`, `HORIZON`, `INVALIDATION`, `FAVORABLE_EXCURSION`,
  quantity = full slice, order type MARKET [A-12]. (D-98, D-106)
  `order_id = cell_id + "|EXIT|" + attempt`, attempt counting from 1. Side is the side that
  reduces the cell (`LONG` → `SELL`, `SHORT` → `BUY`).
- `PositionClosed`, once, write-once: `correlation_id` (the closing event's id, D-197);
  `cell_id`, symbol, strategy, side; every entry fill
  (price, qty, ts, seq); `entry_spread_ticks`; `horizon_deadline_ns`; drawn stop level;
  exit reason; `triggered_paths` (each path triggered on the deciding event, its proposed
  price and trigger); proposed price; every exit fill (price, qty, ts, seq; in both fill
  lists seq is the fill-ack sequence, D-245); the three extremes and the `sequence` that
  set each; flags `closed_on_stale_data`, `exited_on_unusable_data`,
  `lived_through_feed_gap`, `first_event_exit`, `stop_inside_round_trip`; `uncalibrated`;
  `supersedes`. **Raw prices only. No net figure, no winner flag, no fee applied.**
  *Reason:* the audit must be recomputable without asking the engine.

**Forbidden to read.** Wall clock; the raw quote feed (rail outputs only); mid; any other
cell's state or P&L; any fee schedule beyond the declared fee figure; the count of events
seen; any random source not seeded from the tape.

**Forbidden to do.** Buffer or queue emissions; clean, default or fill a flag; amend a
written record (a correction writes a superseding record); store the drawn stop level.

---

## 3. Favorable-excursion gate (engine 13) — fail-passive

**Asserts.** Where expected further return, given distance already moved in the position's
favor, stops accruing. Measured upstream on the signal, never tuned on results.

| Archetype | Declared shape | Consistent form |
|---|---|---|
| `liquidity_provision` | steep decay, zero after a short move | `fixed`, near, not trailing |
| `informed_flow_following` | persistent, decaying late | far `fixed`, or `trailing` |
| `declared_other` | stated and defended | shown consistent with the shape |

**Hard blocks, checked before any comparison:** `valuation_side_absent`; `crossed`;
`feed_gap_before`; not `dwell_window_clean`; not `warmed_up`; `symbol_quiet_ns > Q`.
**Does not block:** `valuation_age_ns` however large (an unmoved but still-confirmed price is
the firmest price there is); `locked` (allowed, recorded).
*Reason:* a phantom take-profit reads as a winning trade and nothing in the log says so; a
missed one shows up as a worse number and is bounded by the other exits.

**Forms.**
- `fixed`: fire when `move_now_cents ≥ X × size`.
- `trailing`: armed only when `best_clean.cents > (R + round_trip_ticks) × size`; then fire
  when `move_now_cents ≤ best_clean.cents − R × size`. (D-83) `R = max(1, floor(k × entry_spread_ticks))`,
  with `k` parsed as an exact fraction from its configured string (no float on the decision path). Optional
  ceiling `C` only where the measured curve's sample runs out.
- `round_trip_ticks = entry_spread_ticks + fee_round_trip_ticks` (declared config).
- `X`, `R`, `C` are per-share ticks; every comparison multiplies by `size` (tick = 1 cent).
- `X` and `C` are the block's ticks, or converted from its spread multiples by D-285
  (§9 Spread-multiple levels); one unit per block.

**Emits** a `GateDecision`: `fire | none | suppressed(reason, flag state)`, form, proposed
price (`dwelled_exit_mark`, always), reference fired against (`X`, or peak + `R` with the
peak's sequence), `event_sequence`. (D-80) `GateDecision` carries `suppressions`: the ordered
tuple of every failing favorable token (D-43 order); `reason` is its first element. The schema
field is `suppressions` (landed in P-22a1). Holds no state. Never reads the adverse gate,
`forced_exit_mark`, `worst_side_mark` or `paying_mark`.

---

## 4. Adverse-excursion gate (engine 13) — fail-safe

**Asserts.** The same measured curve, read on the adverse side of entry.
`liquidity_provision` rises then falls (crossing late); `informed_flow_following` declines
from the start (crossing early). A level tighter than the crossing is insurance, and its
premium (expected return given up, bps per trade) must be declared.

**Never skips.** Every rail event, every open cell, a recorded decision: `fire` or `hold`.
*Reason:* "never declines" is only auditable if the holds are written down.

**Comparison** on `move_worst_cents`: fire when `move_worst_cents ≤ −L × size` [A-09, A-16].

| Condition | Handling |
|---|---|
| crossed | none needed; `worst_side_mark` is already the worse side |
| side absent / name quiet | evaluate on the held price, unchanged |
| either for longer than `A` | fire unconditionally, trigger `BLIND`, flag `exited_on_unusable_data` |
| feed gap | evaluate on the visible price; flag `lived_through_feed_gap`; never infer an unobserved breach |
| locked | nothing special; recorded |

**Level.** `L` drawn once per cell from a flat distribution over the whole-tick band
`[centre − B/2, centre + B/2]`, seeded by SHA-256 of `cell_id`; **recomputed** each event
from `cell_id` and frozen run config, never stored, never re-drawn. The decision-path draw
is the integer form in §9 (D-83). `centre`, `B`, `lo` and `hi` are the block's ticks, or
converted from its spread multiples by D-285 (§9 Spread-multiple levels). The band must lie inside
`[lo, hi]` (checked at load, never clamped). *Reasons:* a fixed level lands on shared focal
points and fills worse (congestion, any size) and becomes an inferable footprint (predation,
at size); clamping rebuilds the focal point at the edge.

**Emits** a `GateDecision`: `fire | hold`, `L`, trigger (`LEVEL` / `BLIND`), proposed price
(`forced_exit_mark`, always), flag state, `event_sequence`. Holds no state. Never reads the
favorable gate or `dwelled_exit_mark`.

---

## 5. Exit plan and routing (engine 9)

- A `DeRiskRequirement` with `source_layer="POSITION"` is accepted by the same copy path as
  engine 8's requirements, slice-scoped, MARKET, through `check_order` [A-12].
- Every engine-13 exit is routed aggressive in this campaign, including FAVORABLE and
  INVALIDATION. *Reason:* the passive fill-eligibility audit has not passed; a passive
  take-profit inherits a bias that is optimistic, not noisy.
- `ADVERSE_EXCURSION` joins the stop-slippage reason set; `HORIZON`, `INVALIDATION` and
  `FAVORABLE_EXCURSION` do not [A-13].

## 6. Entry admission (engine 9) [A-04]

For an owned alpha, an **entry** order is refused, with a recorded reason, when the latest
rail update for the name shows: paying side absent (`NO_PAYING_PRICE`); crossed
(`CROSSED_AT_BIRTH`); or decision time at or past the session cutoff
(`CUTOFF_ALREADY_PASSED`). Also refused: any same-side increase while the slice's cell is
OPEN or EXITING (`NO_SCALE_IN`). Refusals are counted by reason and reported with results.
*Reason:* the entry price is the origin every later number counts from; refusals cluster in
stress, so a silent refusal is survivorship.

Order and record (D-222, D-223, D-224): `CROSSED_AT_BIRTH`, then
`NO_PAYING_PRICE` (also when the name has no rail update yet), then
`CUTOFF_ALREADY_PASSED`, then `NO_SCALE_IN`. A crossed book is absent on both
sides (D-62), so crossed is checked first. A refusal is an `Alert` named
`position_entry_refused` that carries the reason (D-222). The same-side test
reads the slice quantity and the working orders, not the cell (D-223).

## 7. Sink

An object that reads engine outputs and cannot affect any engine output is a sink, not a
component. Delete it and every number is identical. The per-event decision log and the
closing-record store are sinks; in code, `PositionRecordSink` (`position/engine.py`), which
subscribes to `PositionSnapshot`, `GateDecision` and `PositionClosed` and has no publish path.
Checked by battery member 1 (a run with sinks detached is byte-identical on every non-sink
output).

## 8. Test seams (D-31)

- `PositionEngine` accepts `gate_order`, a tuple of gate names, default
  `("ADVERSE", "FAVORABLE")`. Gates are pure functions of the same snapshot, so every order
  must produce byte-identical outputs. Battery member 1 runs the reversed order.
- Attaching `PositionRecordSink` is optional. A run without it must publish byte-identical
  events on the bus (§7).
- Fresh-process runs, canonical record serialisation and feed-gap injection are test-side:
  they need no production hook.
- (D-96) The recorder advances its attribution cursor from a `MarkRailUpdate` type handler
  registered before the engine attaches. A record carrying `rail_sequence` must be attributed
  to that sequence; the recorder raises on mismatch.
- (D-97) The harness calls `engine.finalize()` (if defined) after replay. Records published
  then carry replay index `N = len(replay)` and attribution cursor `EOT`. They are never
  attributed to a quote and never fall inside a replay-index prefix.
- (D-213) `PositionEngine` accepts keyword-only `session_bounds`
  (`TradingSessionBounds | None`, default `None`), the session close fact of
  §2 [A-11]. Every engine the harness can select accepts it.

## 9. Definitions closed at P-21c (D-40..D-47)

- **S and D (A-07).** Platform config `position_rail_slippage_ticks: int = 0` (S, ticks) and
  `position_rail_dwell_ns: int = 0` (D, ns); omitted from the config snapshot when at default.
  Load check (L8 platform half): S ≥ 0, D ≥ 0. Implemented at P-40. (D-40)
- **Dwell window.** Holds every quote with `exchange_timestamp_ns` in `(t − D, t]` and always
  the current quote. With D = 0 it holds only the current quote: `dwelled_exit_mark` equals
  `valuation_mark` and `warmed_up` is true from the first quote. (D-41)
- **Blind limit A.** `A = adverse.blind_limit_seconds` (ns on the manifest). The adverse gate
  fires `BLIND` when, for the cell's orientation, `paying_absent_for_ns > A`,
  `valuation_absent_for_ns > A`, or `symbol_quiet_ns > A`. (D-42)
- **Favorable suppression reasons**, checked in this order, the first failing one reported,
  all six recorded in the flag state: `VALUATION_SIDE_ABSENT`, `CROSSED`, `FEED_GAP`,
  `DWELL_NOT_CLEAN`, `NOT_WARMED_UP`, `SYMBOL_QUIET`. (D-43)
- **Band draw.** `cell_id` = `symbol|strategy_id|birth_fill_sequence|side`.
  `h = int.from_bytes(sha256(cell_id.encode("utf-8")).digest()[:8], "big")`.
  `L = (centre − B//2) + (h mod (B + 1))`.
  `B//2` is integer floor division, so the draw has no float. Recomputed each event from
  `cell_id` and frozen config; never stored. (D-44, D-83)
- **Give-back R** (D-83, D-101). `R = max(1, floor(k × entry_spread_ticks))`, with
  `k = Fraction(repr(giveback_spread_multiple))` (shortest round-trip decimal; exact; no float
  on the decision path).
- **Spread-multiple levels (D-285, D-286).** A spread-form block converts each level from its
  multiple `m` with `s` = the cell's frozen entry spread (`entry_spread_ticks`, D-215):
  `ticks(m) = max(1, floor(m × s))` for centre, fixed target and ceiling;
  `band_t = 2 × max(0, floor(b/2 × s))` for band multiple `b`. `m` is
  `Fraction(repr(v))` for a float and `Fraction(v)` for an int; no float on the decision path
  or in load checks. A tick-form block passes through unchanged.
- **Deadline without session bounds.** When no session close resolves,
  `horizon_deadline_ns = birth_fill_ts + T`. (D-45)
- **Exit reasons (closed set).** `ADVERSE`, `HORIZON`, `INVALIDATION`, `FAVORABLE`,
  `END_OF_TAPE`, `EXTERNAL:SIGN_FLIP`, `EXTERNAL:SAFETY` (engine 8), `EXTERNAL:OTHER`.
  Requirement reasons map ADVERSE→ADVERSE_EXCURSION, HORIZON→HORIZON,
  INVALIDATION→INVALIDATION, FAVORABLE→FAVORABLE_EXCURSION. (D-47)
- **Closing-record flags** (at the deciding rail event unless stated):
  `closed_on_stale_data` — valuation side absent, or `symbol_quiet_ns > Q`;
  `exited_on_unusable_data` — trigger `BLIND`;
  `lived_through_feed_gap` — any rail event in the cell's life had `feed_gap_before`;
  `first_event_exit` — the deciding event is the cell's first rail event after birth;
  `stop_inside_round_trip` — drawn `L ≤ round_trip_ticks`;
  `target_inside_round_trip` — the fixed form was disarmed at birth (L1 runtime clause).
  For `END_OF_TAPE`, flags are evaluated at the last usable rail update (D-84). (D-47)
- **Result and cost (battery; not an engine output).** Per closed cell, from raw prices, no
  fee: `result = sign × (Σ exit fill price × qty − Σ entry fill price × qty)`;
  `displacement = sign × size × (valuation mark at the quote of the exit fill − valuation mark
  at the quote of the entry fill)`, taken from the tape; `cost = displacement − result`.
  Fees never enter engine figures; `fee_round_trip_ticks` enters only `round_trip_ticks`.
  The sums are integer cents taken from the legs (D-76). (D-46)
- **Rail side usability (D-62).** For every quote the rail publishes an update. A side the
  orchestrator mark path refuses for the store is marked absent on the rail, and its absence
  clock runs from the last usable value. `symbol_quiet_ns` measures feed silence only and
  resets on any quote. Crossed and locked books are absent on both sides. The mark path
  (`orchestrator.py` 4293–4322) calls `update_mark` with both bid and ask only when
  `classify` (`quote_quality.py` 19–29) returns `VALID`; every other class calls
  `mark_stale` and writes neither side. Classification is computed once in that mark path
  and passed to both store and rail; there is no second `classify` call site (P-40).

  | Class | Store bid | Store ask | Rail bid | Rail ask |
  |---|---|---|---|---|
  | VALID | updated | updated | present | present |
  | NONPOS (bid) | refused | refused | absent | absent |
  | NONPOS (ask) | refused | refused | absent | absent |
  | CROSSED | refused | refused | absent | absent |
  | LOCKED | refused | refused | absent | absent |
  | ZERO_SZ (bid) | refused | refused | absent | absent |
  | ZERO_SZ (ask) | refused | refused | absent | absent |

- **Whole-cent prices** (D-78). Prices are whole cents. A non-whole-cent price raises (fail
  loudly). Reg NMS Rule 612 bars sub-penny quotes at or above $1, and the universe is midcaps
  above $1; a sub-cent price is corrupt data.
- **Absent-side price** (D-82). An absent side republishes its last present price. Before any
  usable value, that side's price is `None` and its absence clock runs from the symbol's first
  quote. When a last usable value exists, the absence clock still runs from that value (D-62).
