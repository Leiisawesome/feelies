# Feelies production review: R3 position engine

Source: the same snapshots as R1 (arch/exec 025bd0bec67821c005c07f0387c47467f2230808). Read, not run.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. PROPOSED = awaiting the
operator. Paths are under src/feelies/. "Design contract" = position_engine/contracts.md.

## R3 breakdown (all four components accepted; R3 CLOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Real order events | Does the engine survive partial fills, rejects, cancels, late fills, silence and real prices? |
| 2 | One owner per exit | Which exits belong to the engine, which to safety, and which old ones go? |
| 3 | The books | How do positions, strategy slices and the engine all follow the one fill record? |
| 4 | Proof and switch-on | How is it proven with scripted strategies, and what must pass before it is switched on? |

## Component 1: real order events (accepted 2026-12-23)

### Sound, keep
- One small state per position, replaced as a whole on each event. Both gates read the same frozen
  picture. The order of precedence is fixed, and at most one exit is asked for at a time.
- Money is counted in whole numbers over the whole position, so averages do not lose cents.
- The entry deadline is fixed at birth and cannot be moved.
- Ordinary exit and reversal signals of an owned strategy are blocked, and reach the engine as
  "reason gone" instead.

### Findings: ways an exit can be lost

F-R3-1 SAFETY (VERIFIED). An exit order that is cancelled or expires is never replaced.
position/engine.py _on_ack reacts to REJECTED only. After a cancel the engine still believes its
order is live and waits for ever, with shares still held. Decision D-106 covered rejects only. No file
in tests/position_engine mentions a cancelled or expired order. This narrows F-R1-28, which said the
engine re-arms: it does so for rejects only.

F-R3-2 SAFETY (VERIFIED). The engine is not told when the kernel drops its exit. In
_on_bus_derisk_requirement (orchestrator.py, last section) the request is dropped when another forced
exit is pending, or when nothing seems left to close. No answer goes back, so the engine waits for
ever. A request cut to a smaller size leaves the rest behind in the same way.

F-R3-3 SAFETY (VERIFIED). A late entry fill during an exit is left behind. The position grows, but the
exit order was sized before the fill. When that order completes, shares remain and nothing asks for
another exit. Market data keeps arriving and the engine stays in EXITING. This is trace B followed by
an exit.

F-R3-4 (VERIFIED). A late entry fill after the position closed starts a new position with a full new time
limit. The approved order contract says such a fill is closed.

F-R3-5 (VERIFIED). The engine's quantity can drift from the real one, silently.
- A same-side fill from a different order is ignored.
- If an exit sells more than the engine holds, the excess is ignored.
- Every fill message carries the strategy's true quantity, but the engine uses it only to test for zero.

### Findings: prices and time

F-R3-6 SAFETY for paper and live (VERIFIED in code). A price that is not a whole cent stops the
calculation. Both the engine and the mark rail raise an error (decision D-78, which calls such a price
corrupt data). Two cases break that belief:
- Real fills can be at half-cents or finer, for example at the midpoint (general knowledge, to be
  confirmed in paper). The simulator rounds to cents, so it never happens there.
- The SEC has adopted a half-cent tick for some stocks. It is not in force: compliance has been
  delayed to November 2027 (Virtu 10-Q for 2026-09-30; SEC exemptive order 34-105656). Quotes would
  then break the mark rail as well.

F-R3-7 SAFETY (VERIFIED). The engine cannot act during silence. The time limit and the "blind" exit are
tested only when a quote arrives. The blind exit measures how long the stock has been quiet, but that
number is itself worked out only on the next quote. So it can fire only after the silence has ended.
This is a design gap, not a coding error: the design contract says one update per quote. Same root as
F-R1-33.

F-R3-8 (VERIFIED). The engine has no way to handle a corrected fill, and its state is in memory only.
Restart is designed in R4.

### Conflict between approved decisions
The position engine design (D-106, D-217) lets the engine re-send its own rejected exit. The R2 contract
(component 4, rule 4) gives retries to engine 9. Two owners of a retry could send two exits. One of the
two has to go.

### Contract (APPROVED by the operator, 2026-12-23, with option A: engine 9 alone retries exits)

1. The engine decides when and why a position ends. It does not decide how, and it does not follow
   orders.
2. When it decides, it sets a target: this strategy's position in this symbol must be zero, with a
   reason and the urgency MUST EXIT. The target is not a quantity, it is never withdrawn, and it stays
   until the position is zero.
3. Engine 9 works the target: size, order, retry after a reject, cancel, expiry or remainder. A late
   entry fill is covered automatically, because the target is still zero.
4. The engine stops reading order messages. It reads fills, prices and time only. D-106 and D-217 are
   replaced by this rule.
5. The engine's quantity always equals the strategy's quantity in the fill record. Every fill counts,
   whichever order it came from. A difference raises an alert, and the fill record wins.
6. A fill from an entry order whose position has already ended opens a record that is closed at once,
   with the reason LATE FILL.
7. Prices are kept exactly as reported, as whole numbers of 1/10,000 dollar. The tick size is data, per
   stock and date. A finer price is recorded and flagged; it never stops the engine. D-78 is replaced.
8. Time is an input. The engine also receives a regular clock signal, so deadlines and the blind exit
   work when no quote arrives. In backtest the signal comes from the simulated clock, at the same
   interval, so both modes behave the same.
9. A corrected fill updates the quantity and writes a new record that replaces the old one.
10. A position ended by someone else is closed with that reason (completes F-R1-44).

What this changes: the approved position engine design needs a written amendment (D-78, D-106, D-217,
one update per quote). Event fields that hold cents change. The independent reference engine and its
tests change with it, so the pinned reference results move once, as a declared break.

Alternative considered (option B): keep the engine's own retry, extend it to cancels, expiries, dropped
requests and remainders, and take retries for these exits away from engine 9. Smaller change to the
approved design, but the engine must then understand every way an order can end, and stops from other
owners would still need a second retry in engine 9.

Open points: length of the clock interval and of the blind limit (R5, component 4); saving and restoring
the engine's state (R4); whether paper reports sub-cent fills (R4).

## Component 2: one owner per exit (accepted 2026-12-23)

### Findings

F-R3-9 SAFETY (VERIFIED). Turning the engine on removes the platform stop for everybody. The build
refuses any platform stop or trailing setting above zero as soon as one alpha declares exit_policy
(bootstrap.py, _check_exit_policy_l6). After that, nothing independent guards a position if the engine
fails or its data stops. Strategies that do not use the engine lose their stop as well.

F-R3-10 (VERIFIED). The engine is optional, so two exit systems live side by side. An alpha without
exit_policy keeps the old authors: platform stop and trail, hazard exit, exit composer, deferral cap,
session flatten. Their removal ("campaign 5") has not started. No shipped alpha uses the engine
(F-R1-6).

F-R3-11 (VERIFIED). A portfolio strategy can end up with two owners. The loader accepts exit_policy on a
PORTFOLIO alpha, and I found no rule that refuses it. Portfolio orders do not check who owns the
position, so rebalancing and the engine could both reduce it.

F-R3-12 (VERIFIED). A wish to reduce an owned position goes nowhere. A same-direction signal with a
smaller target is treated as an exit, blocked because the engine owns exits, and the engine ignores it
because the direction has not changed. Safe, but undocumented and silent apart from a log entry.

F-R3-13 (VERIFIED). The hazard exit belongs to one strategy but closes the whole symbol
(risk/hazard_exit.py, _maybe_emit_exit reads the symbol position). Its age limit is checked only when a
trade prints. No effect with one strategy per symbol.

F-R3-14 (VERIFIED). Two of the old authors have no user. No shipped alpha declares safety_exit_policy,
which is what the exit composer and the deferral cap serve. One shipped alpha declares hazard_exit.

### Who owns each exit (APPROVED by the operator, 2026-12-23, with option A: every strategy uses the engine)

| Exit today | Owner after | Becomes |
|---|---|---|
| Signal goes flat or reverses | engine 13 | "reason gone" |
| Hazard spike | engine 13 | "reason gone"; the regime engine supplies the fact, it does not send exits |
| Error in a strategy's safety gate | engine 13 | "reason gone", at once |
| Maximum age | engine 13 | the deadline fixed at entry |
| Strategy stop loss | engine 13 | adverse limit |
| Trailing stop, profit target | engine 13 | favorable gate |
| Deferral cap, decoupled gate | nobody | removed; no user |
| Trim | nobody | not supported: a position is opened once and closed once |
| Platform stop | engine 8 | safety stop: wide, independent of the engine |
| End-of-day flatten | engine 8 | safety net after the engine's own cutoff |
| Drawdown, bad data, operator flatten | engine 8 | unchanged in purpose; design in R5 |
| Portfolio rebalancing | not in S2 | S2 runs signal strategies only |

Rules:
1. Every strategy must declare an exit policy. Without one, the build refuses it. The engine is then
   always present, and there is one exit system.
2. Two owners only: engine 13 for strategy exits, engine 8 for safety exits. Nobody else may ask for a
   position to be reduced.
3. Both ask for the same thing: position zero. Several requests at once are one target, so they cannot
   add up to two exits. The first request starts the exit; later ones are recorded.
4. A safety request outranks a strategy request. The closing reason is the reason that started the exit,
   with all other triggers listed.
5. The safety stop is independent. It reads the position book and the last valid quote itself. It does
   not use the engine, its price feed or its settings.
6. The safety stop is always wider than the engine's widest loss limit for that position. An entry where
   it is not is refused. If the safety stop fires first, that is an alert: the engine should have acted.
7. Uncalibrated exit settings are allowed for test strategies in backtest and paper, and refused in
   live.
8. A PORTFOLIO strategy is refused in paper and live until its exits are designed.
9. A signal that asks to reduce or to add is refused with a recorded reason.

The old authors (risk/hazard_exit.py, risk/exit_composer.py, risk/deferral_cap.py and the trailing part
of risk/stop_exit.py) are removed in the build campaign, once the engine passes component 4.

Check against the exit gate "no exit has two owners or none": every row above has exactly one owner, or
is removed. One dependency remains: engine 9 must work the target (R2, component 4).

Alternative considered (option B): keep the engine optional, as in the approved design. Existing alphas
keep running unchanged, but both exit systems must be tested, and every safety rule must hold for both.

Open points: width of the safety stop, and whether a copy is held at the broker for the case where the
platform is down (R5). Portfolio strategies (after S2).

## Component 3: the books (accepted 2026-12-23)

### The books today (VERIFIED)

| Book | Written by | Cost method | Read by |
|---|---|---|---|
| Symbol book (portfolio/memory_position_store.py) | kernel, on each fill | average cost | risk, sizing, orders, reports |
| Strategy books (portfolio/strategy_position_store.py) | kernel, separately, on each fill | average cost | per-strategy risk, exits |
| Lot ledger (core/lot_ledger.py) | kernel, separately, on each fill | first in, first out | nobody in src or scripts |
| Engine 13 position | itself, from a kernel event | first in, first out | itself |

### Findings

F-R3-15 (VERIFIED). A failure halfway leaves the books different. _reconcile_fills changes the symbol
book, then the lot ledger, then the strategy book, then publishes. Nothing undoes the first change if a
later step fails. Extends F-R1-15.

F-R3-16 (VERIFIED). The books use two cost methods. After a partial exit the realized profit can differ
between the symbol book and the engine. Once a position is fully closed the totals agree.

F-R3-17 (VERIFIED). The lot ledger has no reader. It is kept up to date on every fill, and only tests
look at it.

F-R3-18 (VERIFIED). Any reader can change the books. A position is a changeable object and the stores
hand out the original, not a copy (core/position.py; memory_position_store.py get, all_positions).

F-R3-19 SAFETY (VERIFIED). A restart forgets the day's loss. Equity is the configured starting amount
plus profit since the process started, and the peak is held in memory (risk/basic_risk.py 907 on). After
a restart the drawdown limit starts again from zero loss.

F-R3-20 (VERIFIED). I found no test that checks the symbol book against the sum of the strategy books,
or either of them against the list of fills, after a run.

F-R3-21 (VERIFIED). Fill booking also carries other jobs: the realized-cost alarm, the day-trade counter,
the kill switch for cost overruns and the trade journal are all inside _reconcile_fills.

### Contract (APPROVED by the operator, 2026-12-23, with option A: one ledger, totals derived)

1. One ledger, owned by engine 7, and one input: the approved fill record (R2, component 2). Nothing else
   can change a position. There is no other way in, including for safety exits.
2. One book, kept per strategy and symbol. The symbol total is the sum, worked out when asked for. It is
   never stored or changed separately.
3. Order of work for each fill: save the fill, apply it, publish one message with the new state. If
   applying fails, no new entry is allowed until the book has been rebuilt from the saved fills.
4. The message carries everything the others need: strategy, symbol, the fill, quantity and cost after
   it, realized profit, fees. Risk, the position engine, the journal, the day-trade counter and the cost
   alarm all listen to it. None of them keeps its own position arithmetic.
5. Engine 13 keeps only what belongs to the decision: deadline, best and worst move, reason, state. Size
   and cost come from the ledger message.
6. One cost method: first in, first out, in exact whole numbers. The lot ledger and the average-cost
   arithmetic go.
7. Readers get a fixed copy that cannot be changed.
8. A fill that belongs to no known order goes to an account called UNASSIGNED. It counts in the symbol
   total and in risk, blocks new entries on that symbol, and raises an alert.
9. Proof: the book can be rebuilt from the saved fills at any time. It is rebuilt and compared at the end
   of every backtest and session, and after every restart. A difference blocks new entries.
10. The day's starting equity, the profit since then and the peak are saved with the ledger, so a restart
    continues the same day. In paper and live the starting equity comes from the broker.

Checks that must always hold:
- strategy books add up to the symbol total;
- the symbol total equals the sum of signed fills;
- cash change equals the sum of fill values and fees;
- the engine's size equals the ledger's size.

What moves out of the kernel: _reconcile_fills, _distribute_fill_to_strategies,
_publish_slice_position_update and _order_owns_one_slice go to engine 7 or disappear. With every order
booked to its real strategy, splitting one fill across strategies is no longer needed.

Alternative considered (option B): keep the symbol book and the strategy books as they are and add a
check that compares them. Smaller change, but there are still two writers, a difference is only found
after it happened, and it is unclear which book is right.

Open points: what to do when the broker shows a position we do not know (R4); the current day-trade rule
(R5); positions held overnight are outside S2 because every position is closed before the end of the day.

## Component 4: proof and switch-on (accepted 2026-12-23, option A: D-17 is amended)

### Sound, keep
- A test battery of 16 members, written before the engine, with an independent reference engine.
- Deliberately broken engines that the battery must catch.
- A test strategy that trades on a fixed schedule and reads no market signal.
- A check that exits do not appear to create profit on a price with no trend.
- Changes to pinned results must be predicted in writing before they are measured.

### Findings

F-R3-22 (VERIFIED). A conflict between approved decisions. evaluation.md section 4 (D-17) says the engine
may replace the old exits only after it beats them out of sample on a real alpha: mean, tail, Sharpe and
strata. D-309 closed that campaign without a switch-on, because no alpha passed feasibility; the engine
was never compared. Component 2 of this phase, accepted today, makes the engine compulsory. That
overrides D-17, and it should have been said when component 2 was presented. It also touches the locked
review rule that alpha results are not evidence for an architecture decision.

F-R3-23 (VERIFIED). The battery does not cover the failures found in component 1: cancelled or expired
exits, late entry fills, dropped requests, sub-cent prices, silence, corrected fills. Its own statement
of limits says it does not cover fill realism (results.md R10).

F-R3-24 (VERIFIED). There is one test strategy. It opens long and short in turn on a fixed schedule with
one set of exit settings. The battery's pinned real session is one symbol on one day.

### Two different questions

| Question | Answered by | Decides |
|---|---|---|
| Does the engine work correctly? | tests with scripted strategies | whether it is switched on |
| Do the exit settings help this alpha? | out-of-sample evidence for that alpha | whether that alpha may trade live |

Mixing them is what blocked the engine: a correct engine could not be used because no alpha had an edge.

### Switch-on gate (APPROVED 2026-12-23)
All must pass, in this order. None of them looks at profit.
1. The battery passes on the engine rebuilt to the approved contracts, with new members for each gap in
   F-R3-23, each with a broken engine it must catch.
2. Scripted strategies: every way an exit can start, against every venue case from R2 component 5 that can
   happen to an exit.
3. Random sequences of quotes, fills, rejects, cancels, silence and clock signals: at least 3,000
   different sequences with no rule broken. With 0 failures in 3,000 independent sequences the true rate is
   below 0.1% at 95% confidence (3 / 3,000).
4. The engine is made to fail on purpose. The safety stop and the end-of-day flatten must still close the
   position.
5. Scripted strategies on the in-sample recorded days already held: no rule broken, and two runs
   identical. Results report rules only, not profit. The out-of-sample window stays unread.
6. Then the old exit authors are removed, and the engine is on in backtest. Paper and live wait for R4 and
   R5, and for the 300-order paper condition.

Rules checked after every event:
- position equals the sum of fills, and the engine's size equals the ledger's;
- once an exit is decided, the target stays zero until the position is zero;
- no exit is larger than the position;
- no position outlives its deadline by more than one clock interval without a working exit or an alert;
- every closed position has one starting reason and a complete record;
- the same input gives the same output.

### Scripted strategies

| Strategy | What it forces |
|---|---|
| Hold | the deadline |
| Loser | the loss limit, including a gap through it |
| Winner, fixed and trailing | both profit rules |
| Reason gone | flat signal, hazard spike, strategy gate error |
| Reverser | exit first, then a fresh entry |
| Quick re-entry | a late fill from the position before |
| Late entry | refusal near the close, and the end-of-day flatten |
| Two at once | two symbols, two strategies, one drawdown event |
| Quiet stock | exits with no quotes arriving |

They read no market signal, and their edge numbers are marked as test values.

### Where the profit bar goes (APPROVED 2026-12-23, an amendment to D-17)
The bar in evaluation.md section 4 is kept for each alpha, before that alpha trades live with calibrated
exits. Its thresholds do not change. One thing must change: it compares against the old exits, which will
no longer exist. The new comparison is the same alpha, same fills model, with a plain time-only exit. It
is fixed now, before any out-of-sample data is read.
No claim that the engine improves results may be made from the switch-on tests.

Alternative considered (option B): keep D-17 as written. The engine stays off until a real alpha shows it
is better. By D-309 that needs in the order of 250 or more usable days. Until then the old exits remain,
with the problems found in R1 and R3, and component 2 would have to be reopened.

## R3 summary

One engine decides strategy exits, one engine decides safety exits, and both ask for position zero. One
part retries. One ledger holds the position. The exit gate "no exit has two owners or none" is met on
paper by the table in component 2.
Amendments needed to earlier decisions: D-17 (switch-on), D-78 (whole cents), D-106 and D-217 (engine
retries), A-02 (backtest only, until R4 and R5 are built), one update per quote.
Limits: read, not run. No engine result on real data is evidence of profit.
Carried forward: saving and restoring the engine and the ledger, positions the broker shows and we do not
know (R4); safety stop width, clock interval, blind limit, day-trade rule, a stop held at the broker (R5).
