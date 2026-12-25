# Feelies production review: R2 orders and fills

Source: the same snapshots as R1 (arch/exec 025bd0bec67821c005c07f0387c47467f2230808). Read, not run.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. PROPOSED = awaiting the
operator. Paths are under src/feelies/.

## R2 breakdown (all five components accepted; R2 CLOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Life of an order | What states can an order be in, who changes them, and what counts as final? |
| 2 | Fill record and costs | What is recorded per fill, and how are price, billed fees and modelled charges kept apart? |
| 3 | Fill model | What does the simulator assume, and how could each assumption be measured? |
| 4 | Order decisions | Order type, limit price, time limit, retry: who decides, and where is the line between engines 9 and 10? |
| 5 | Venue test set | The difficult cases both venues must pass, with traces A to C walked through |

## Component 1: the life of an order (accepted 2026-12-23)

Broker source: IBKR Campus article "Order states and partial fills on the IBKR API" and the TWS API
"Order Status" page, both read 2026-12-23.

### Findings

F-R2-1 (VERIFIED). The platform never records that it asked for a cancel. The state CANCEL_REQUESTED
is entered only in execution/order_lifecycle.py cancel_order, which nothing in src or scripts calls.
The cancels the platform really sends (_cancel_resting_for_symbol, orchestrator.py 5390) call the
router directly and leave the order state unchanged.

F-R2-2 (VERIFIED). The state table is incomplete. From CANCEL_REQUESTED it allows only CANCELLED and
FILLED (core/order_state.py). A partial fill, a reject or an expiry while a cancel is pending has no
allowed move.

F-R2-3 SAFETY. A partial fill before a cancel can be lost without any alert. On broker code 202 (cancel
confirmed) the router reports CANCELLED with no quantity and forgets the order (broker/ib/router.py,
_fill_to_ack). Any later message for that order, including one carrying the filled quantity, is
dropped silently ("not our order"). VERIFIED in code. That the 202 can arrive first is INFERRED. IBKR
says to check the filled quantity after a 202. This is a second way to reach F-R1-10.

F-R2-4 SAFETY. A cancel that arrives too late can hide a fill. IBKR code 161 means the cancel came when
the order could no longer be cancelled, often because it had filled. The router treats 161 as a
reject and forgets the order. VERIFIED in code; the effect depends on message order (INFERRED). A
concrete case of F-R1-32.

F-R2-5 SAFETY. Fills are read only from orderStatus (broker/ib/connection.py; execDetails is not
implemented). IBKR says orderStatus is not guaranteed for every change, and that a market order that
fills at once may produce none. Such a fill would never be booked. Code VERIFIED; effect INFERRED.
Stops and flattens are market orders, so they are the most exposed.

F-R2-6 SAFETY (VERIFIED path). The kernel can close an order that is still live. If an emergency flatten
is sent and a later step fails, _force_order_terminal_after_pipeline_error (orchestrator.py 5467)
marks it rejected or cancelled locally. A fill that then arrives is refused as fill_for_unknown_order
and the position is not updated.

F-R2-7 (VERIFIED). Our records cannot be matched to the broker's after a restart. The order journal
stores only an order id and "attempt" or "reject": no symbol, side, quantity, broker id or outcome
(storage/submitted_order_journal.py). Orders carry no label of ours (orderRef) and the broker's
permanent id (permId) is discarded.

F-R2-8 (VERIFIED). An order that was never confirmed looks accepted, and nothing times out. The router
reports ACKNOWLEDGED when the order is put in a local queue. No rule asks what happened to an order
that gets no answer.

### Contract (APPROVED by the operator, 2026-12-23, with option A for rule 7: the stop waits)

States. Partial is not a state; it is a filled quantity above zero.

| State | Meaning | Can it still fill? |
|---|---|---|
| RECORDED | written to the durable journal, not yet sent | no |
| SENT | handed to the venue, no answer yet | yes |
| WORKING | the venue confirmed it | yes |
| CANCEL ASKED | we asked for a cancel, not confirmed | yes |
| UNKNOWN | no answer in time, or the link was lost | yes, assume so |
| FILLED, CANCELLED, REJECTED, EXPIRED | the venue said it is over | see rule 3 |

Rules:
1. One owner. Engine 10 keeps the order record and is the only writer of order state. Every other part
   sends it a request (submit, cancel) and reads the result.
2. Two kinds of venue message, never mixed: a fill (what traded) and a status (what state the order is
   in). Positions change only from fills. Each fill has a unique id, so a repeat is ignored and a
   correction replaces the original.
3. Only the venue can end an order. It is closed when the venue has given a final status and the fills
   we hold add up to the quantity the venue reports. If they do not add up, the order stays open and
   the platform asks the venue.
4. A real fill is always booked, even if it arrives after the order was closed. It also raises an alert.
5. Silence is never read as accepted, rejected or cancelled. An order with no answer in time becomes
   UNKNOWN and the platform asks the venue. While any order on a symbol is UNKNOWN, no new entry is
   allowed on that symbol.
6. An order is written to the journal in full before it is sent: our id, symbol, side, quantity, type,
   strategy and reason. Our id travels to the broker as its label, and the broker's permanent id is
   stored when it arrives.
7. Exits never oversell. The working exit quantity on a symbol may not exceed the position.
   - If another exit is already working, the new one waits until that order is closed.
   - If only an entry is working, the exit goes at once, the entry is cancelled, and any late entry
     fill is closed too.

The simulator follows the same rules and sends the same two kinds of message.

Open points, by phase: the time limits for SENT and CANCEL ASKED (R4); what happens if a cancel is
never confirmed while a stop is waiting (R5); whether changing the existing order in place is better
than cancel and resend (component 4).

### Cost of rule 7, and the alternative

A stop that follows a working exit is delayed by one cancel round trip. The position is exposed to the
price during that time. The alternative, sending the stop at once as today, is faster but can sell the
position twice and open a new one in the other direction. IBKR advises waiting for a final state
before a replacement is sent.

## Component 2: fill record and costs (accepted 2026-12-23)

External sources, read 2026-12-23: IBKR stock commission page (US section), SEC Fee Rate Advisory for
fiscal year 2026, IBKR Campus article on order states.

### Findings

F-R2-9 (VERIFIED). One number holds three different things. OrderAck.fees and cost_bps carry billed
fees, simulated price effects and modelled allowances added together. The cost model computes the
parts and the ack keeps only the total, so they cannot be separated afterwards.

| Part | Kind | Today |
|---|---|---|
| Commission, exchange, regulatory | billed by the broker | in fees |
| Half-spread and impact on market fills | price | in the fill price |
| Extra stop slippage | price | in fees |
| Minimum spread cost, 0.3 bps | already paid in the price | in fees |
| Adverse selection on passive fills, 2 or 5 bps | an allowance, billed by nobody | in fees |

F-R2-10 (VERIFIED). Normal market fills pay a second, invented spread charge. The price already crosses
the spread. market_fill.py passes a half-spread of zero, but cost_model.compute then applies the
floor cost_min_spread_bps (0.3 in platform.yaml), so 0.3 bps is added as a fee. This corrects F-R1-12,
which called market fills sound: the price is, the fee is not. TradeRecord.net_pnl states that fees
carry no spread cost, which is wrong while the floor is above zero.

F-R2-11 (VERIFIED). The minimum commission is charged per fill, not per order. An order that walks past
the displayed size is split into two fills and pays 0.35 dollars twice. IBKR applies the minimum per
order. The per-order cap on the FINRA activity fee is applied per fill as well.

F-R2-12 (VERIFIED). Fee rates have no dates.
- The regulatory rate is fixed at 0.5 bps. The SEC rate has been 20.60 dollars per million (0.206 bps)
  since 2026-04-04 and was zero before that, so the fixture day 2026-03-26 is overcharged.
- The FINRA activity fee is fixed at 0.000166 per share. IBKR lists a fee holiday, at zero, from
  2026-10-01 to 2026-12-31.
- Clearing and audit-trail fees are not modelled.

F-R2-13 (VERIFIED). The cost stress test does not stress the main cost. cost_stress_multiplier scales
fees and allowances. The half-spread and impact on market fills are in the price, which it does not
touch. A 1.5x stress therefore leaves the spread at 1x.

F-R2-14 (VERIFIED). The realized-cost alarm compares different things. The alpha's disclosed cost
includes half-spread, impact and fees (core/cost_arithmetic.py). The realized cost_bps on a market
fill leaves out the spread and impact already in the price. The alarm therefore fires late or not at
all. In paper it cannot fire, because cost_bps is zero (F-R1-12).

F-R2-15 (VERIFIED). Real execution quality cannot be measured. TradeRecord stores no quote at decision
or at arrival, no execution id and no venue time, and it records the signal time and the submit time
as the same value. Without these, stage S2 could not compare real fills with the model.

F-R2-16 (VERIFIED). Forensics describes the P&L wrongly. forensics/cost_survival.py says gross P&L is
mid-to-mid and that fees include the spread. The opposite is true for market fills.

Direction of the errors: 10, 11 and 12 mostly overcharge, by small amounts. For a 10,000 dollar market
sale, 10 adds about 0.30 dollars and 12 about 0.29. 13 and 14 point the other way: they make a
strategy look more robust than it is.

### Contract (APPROVED by the operator, 2026-12-23, with option A: allowances stay outside the account and inside every research verdict)

One fill record per execution, durable, append-only, the same shape from both venues.

| Group | Fields |
|---|---|
| Identity | execution id, our order id, broker permanent id, strategy, symbol, side, reason |
| What traded | quantity, price, maker or taker |
| Times | decision, sent, venue execution time, received |
| Market around it | bid, ask and sizes at decision, and at arrival |
| Billed fees | commission, exchange, regulatory, other; each marked ESTIMATED or CONFIRMED |
| Origin | simulator or broker, and the fill-model and fee-table versions |

Rules:
1. Three places for cost, never mixed. What the market takes is in the price. What the broker charges
   is in billed fees. What we add out of caution is in a separate allowance line.
2. Positions, equity, drawdown and risk limits use price and billed fees only. They then mean the same
   thing in backtest, paper and live.
3. Every research verdict uses the result after allowances. The report always shows both numbers.
4. Extra stop slippage and impact move the fill price. They are not fees.
5. One fee calculator with a dated fee table, applied per order. It serves the entry cost gate, the
   simulator and paper. In live it gives the first estimate; the broker's report replaces it, and a
   difference beyond a set limit raises an alert.
6. Execution cost is measured one way in every mode: fill price against the mid at decision, plus
   billed fees. The disclosed cost, the alarm and the forensics all use that definition.
7. Stress applies to each part separately: spread and impact, fees, allowances, latency.
8. Holding costs (borrow, interest) are booked to the position by day, not attached to a fill.

Consequence: rules 1 and 4 change simulated prices and booked fees, so the pinned reference results
will move once. That is a declared break in the build campaign, not a defect.

Open points: size of the alert limit in rule 5 (R5); whether paper accounts send commission reports
(R4); whether the allowance values can be measured (component 3).

## Component 3: the fill model (accepted 2026-12-23)

External sources, read 2026-12-23: IBKR pages on paper account limitations.

### Sound, keep
- A market order is priced on the quote in force when it arrives, after a delay. It buys at the ask
  and sells at the bid.
- An order cannot be filled by a quote or trade from before it was live.
- Random draws come from the tape itself, so a run repeats exactly.

### Findings: errors that flatter passive orders

F-R2-17 (VERIFIED in code; market reasoning is general knowledge). Resting orders get prices better
than their limit. When the ask drops below a resting buy, the simulator fills at the lower ask
(passive_limit_router.py, _check_resting_orders, "through"). A resting order trades at its own price,
because the incoming seller reaches it first. The unit tests lock this behaviour in as broker price
improvement, which applies to incoming orders, not resting ones.

F-R2-18 (VERIFIED). Too much volume counts as clearing the queue. on_trade adds every trade at or
through our price and does not look at the venue or the condition codes. Off-exchange trades never
touch an exchange queue, but they count. The fields to exclude them exist on the Trade event.

F-R2-19 (VERIFIED). The queue is not the market's queue. It is 200 shares whatever size is displayed.
Once 200 have traded, the whole order can fill, whatever its own size (extends F-R1-37).

F-R2-20 (VERIFIED). A marketable limit order can fill at a price nobody offered. On arrival the router
checks only that the mid is within the limit, then fills at the limit even if the ask is above it.
If the mid is beyond the limit it rejects the order. In a real market both would rest.
BacktestOrderRouter ignores the order type and does the same clamp for every limit order.

### Findings: other

F-R2-21 (VERIFIED). A trade through our price does not guarantee a fill. It only adds to the volume
count, and the order then waits for a 50% draw on each quote. Such fills are normally certain, and
they are the ones that hurt.

F-R2-22 (VERIFIED). Three settings have no effect as shipped. With passive_queue_position_shares at
200, passive_fill_delay_ticks, passive_require_trade_for_level_fill and the book-imbalance rule are
never reached (_fill_hazard returns first).

F-R2-23 (VERIFIED). The simulator knows why we trade. Extra slippage and thinner depth apply only when
the order's reason is one of five names (execution/_fill_helpers.py). Others, such as
SESSION_FLATTEN, sell into the same market at a better simulated price. A broker never sees the
reason.

F-R2-24 (VERIFIED). A market order that arrives on a crossed, locked or empty quote is rejected. A real
one waits. IBKR says its own paper simulator holds such an order until a quote arrives.
Together with F-R1-28 this turns one bad quote into an exit that is never sent again.

F-R2-25 (VERIFIED). A resting order can use the same displayed shares again on every new quote, because
nothing records what it already took.

F-R2-26 (VERIFIED). Closing-auction orders fill at the middle of the first quote after the close, not at
the auction price. The backtest and paper settings also differ: adverse selection is 2.0 bps in
platform.yaml and 0.3 in configs/paper_smoke_rth.yaml.

F-R2-27 (VERIFIED). The fill statistics are never reported. passive_fill_stats has no caller in src or
scripts, so nobody sees the simulated fill rate.

### What L1 data cannot show
The real queue, our place in it, orders cancelled ahead of us, hidden orders, which exchange the broker
chose, and how others would react to our order. No setting fixes this. Paper does not either: IBKR
simulates paper fills from the top of the book and sends nothing to an exchange.

### Contract (APPROVED by the operator, 2026-12-23, with option A: a passive result must hold under all three settings)

1. One simulator. The separate market-only router goes. Whether to use market or limit orders is an
   order decision (component 4), not a venue mode.
2. The venue sees only what the broker would see: symbol, side, size, type, limit, time in force. No
   reason, no strategy.
3. Market orders: price at arrival, walk past displayed size, as today. Slippage beyond that depends
   on market conditions (spread, displayed size, recent volatility), never on our reason. An unusable
   quote makes the order wait, not fail.
4. Resting orders:
   - The queue ahead is the size displayed at our price when the order arrives.
   - Only exchange trades at our price reduce it.
   - We fill only from volume beyond the queue, share by share. Volume used once is gone.
   - A trade through our price fills us.
   - The fill price is always our limit, never better.
5. Limit orders that no longer cross the market on arrival rest. They are not filled at an invented
   price and not rejected.
6. All delays exist and are above zero: market data, order, cancel, fill report.
7. Three fill settings, always run together: STRICT, BASE, GENEROUS.

| Setting | Queue ahead at arrival | Cancels ahead of us | Volume that counts |
|---|---|---|---|
| STRICT | full displayed size | none | exchange trades at our price |
| BASE | full displayed size | a share of the drop in displayed size | same |
| GENEROUS | half the displayed size | all of the drop in displayed size | same |

   A trade through our price fills us in all three.
8. Each order stores the model's predicted fill chance, so live results can be compared with it.
9. The closing auction is not simulated until its official price is used. Until then, closing-auction
   orders are refused in every mode.
10. Every setting has a source: MEASURED, PUBLISHED or ASSUMED, with a date. A setting with no effect
    is refused at build.

### How each assumption can be measured

| Assumption | Backtest data | Paper | Small live orders |
|---|---|---|---|
| Order, cancel and report delays | no | yes, our side of it | yes |
| Slippage of small market orders | partly | no | yes |
| Queue ahead and fill chance | no | no | only here |
| Price move after a passive fill | no | no | only here |
| Rejects, partial fills, message order | no | partly | yes |

Sample size: to know a fill rate to within 10 percentage points at 95% confidence takes about 96
orders per group (1.96^2 x 0.25 / 0.1^2), if orders are independent. Orders close together are not,
so plan for more.

Open points: the share of cancels assumed ahead of us in BASE (ASSUMED until live data); how market
conditions map to slippage (campaign design); which groups to measure in S2 (R7).

## Component 4: order decisions (accepted 2026-12-23)

External sources, read 2026-12-23: IBKR TWS API pages on modifying orders and on order fields.

### Findings

F-R2-28 SAFETY (VERIFIED). In the shipped setting an ordinary exit rests as a passive order with no
backup. platform.yaml uses execution_mode passive_limit. _resolve_order_route (orchestrator.py 2021)
is told the order is an exit, but passes that only to the minimum_cost policy, so in passive_limit it
returns a limit at the near side. The market fallback is registered only for trims (line 5019). In
backtest the exit expires after 8000 quotes; in paper nothing ends it before the close. Platform stops
and flattens still go out as market orders.

F-R2-29 SAFETY (VERIFIED). The end-of-day flatten starts at the close, not before it.
session_flatten_seconds_before_close defaults to 0 and platform.yaml does not set it, so the trigger is
the first quote at or after 16:00. In a real market the regular session is over by then, so the
position could stay open overnight (INFERRED). The simulator fills it from quotes after the close.
Four 14E configs set 60 seconds.

F-R2-30 (VERIFIED). Time limits are counted in quotes. 8000 quotes were about 36 minutes on the APP
fixture day (87,899 quotes in 390 minutes) and would be far longer on a quiet stock.

F-R2-31 (VERIFIED). Order type is chosen in eight places: the route function, two portfolio leg
builders, the reversal exit, the forced exit, the passive fallback, the bad-data flatten and the
emergency flatten. Portfolio orders are always market orders, whatever execution_mode says.

F-R2-32 (VERIFIED). A reversal sends the new entry without waiting for the exit to fill. If the exit is
rejected or slow, the entry is already working. This conflicts with the approved order contract.

F-R2-33 (VERIFIED). A resting order is never reviewed. Its price is the near side at decision time, and
nothing reprices it or withdraws it when the reason for the trade has gone.

F-R2-34 (VERIFIED). Every order is sent to the broker as DAY. If the platform dies, a resting entry
stays live until the close with nobody watching it.

### Contract (APPROVED by the operator, 2026-12-23, with option A for the first live stage)

Who decides what:

| Question | Owner |
|---|---|
| Do we want to hold, change or close, and how urgent is it? | strategy side (engines 4, 6, 13) |
| May we? How much at most? | engine 8 |
| Order type, limit price, time limit, retry, one order or several? | engine 9 |
| Send, track, cancel, report | engine 10 |
| When does each step run? | kernel, which decides nothing |

Rules:
1. Engine 9 receives one request: symbol, strategy, target change, reason, urgency. It answers with an
   order plan: type, limit, time limit, what to do if unfilled. It is the only place that chooses an
   order type.
2. Three urgency levels.

| Urgency | Used for | If not filled |
|---|---|---|
| MUST EXIT | stops, safety, end of day, position engine | keeps trying until the position is closed |
| EXIT | ordinary strategy exits | becomes MUST EXIT after its time limit |
| ENTER | opening or adding | gives up; the strategy must ask again |

3. Every order has a time limit in seconds of market time, set by engine 9. It is also given to the
   broker, so a resting order ends even if the platform has died.
4. An exit is never given up silently. After a reject or an unfilled remainder, engine 9 sends a new
   attempt for the quantity still held, with a minimum gap between attempts, and alerts after a set
   number.
5. A reversal is two decisions. The exit must close first. The entry is then checked again as a new
   entry on the current quote.
6. End of day: the flatten starts a set time before the close. Zero is refused at build.
7. A resting entry is withdrawn when the strategy no longer wants it.
8. One cost gate at run time, in engine 9, on entries only, using the shared fee calculator and the
   price of the plan it chose. Alphas state their expected edge; they do not filter on cost.
9. Changing an order in place is preferred to cancel and resend when an exit becomes urgent. One order
   cannot fill more than its size, so it cannot oversell. IBKR supports changing price, size and time
   in force on a live order. This settles the open point from component 1; to be proven in paper.

First live stage (option A chosen by the operator, 2026-12-23):
- Option A: S2 starts with orders that trade at once or not at all. Entries are limit orders priced to
  trade immediately, with a cap on the price paid; anything unfilled is dropped. Exits are market
  orders. Passive orders come in a second step, after the order handling has proven itself, and
  their first purpose is to measure the fill model.
- Option B: passive orders are allowed from the first live day.

Open points: the length of the time limits, the gap between attempts, the price cap and the
end-of-day lead time (R5); whether the immediate-or-cancel order type behaves as expected in paper (R4).

## Component 5: the venue test set (accepted 2026-12-23)

### Findings

F-R2-35 (VERIFIED). No test runs the platform against the broker adapter. Tests that use IBOrderRouter
check the adapter alone, its wiring, or its reset. The path from broker message to position is tested
only with simulators and stubs, so F-R1-10 and F-R2-3 to F-R2-5 could not have been caught.

F-R2-36 (VERIFIED). The partial-fill test does not test a partial fill. test_partial_fill_then_cancel
(tests/broker/ib/test_ib_functional.py 492) passes on any of cancelled, rejected, filled or partly
filled. The tests that need a broker are switched off unless FEELIES_BROKER_TESTS=1, so an ordinary run
skips them.

F-R2-37 (VERIFIED). An ordinary exit does not cancel a working entry. If only an entry is pending, the
exit is sent and the entry stays live (orchestrator.py 4993). It can fill afterwards and reopen the
position. The approved order contract (component 1, rule 7) already forbids this.

### The traces under the new contracts

Trace A, market entry and normal exit:
1. The strategy asks to open. Risk allows. Engine 9 plans a limit order that trades at once, with a
   price cap and a time limit.
2. Engine 10 writes the order to the journal, then sends it.
3. Fills arrive with their own ids. Each one updates the position. The status says what is left.
4. An unfilled remainder is dropped. The position is what was filled, not what was asked for.
5. The strategy asks to close. Engine 9 sends a market order for the quantity held.
6. The order closes when the venue's total equals our fills.
Works on both sides.

Trace B, passive entry, partly filled, then cancelled (second step of S2):
1. 100 shares rest. 40 fill. Position 40.
2. A cancel is asked. 20 more fill before it lands. Position 60.
3. The venue confirms the cancel with 60 filled. Our fills add up to 60. The order closes.
4. If our fills show only 40, the order stays open and the platform asks for the missing fill.
Works on both sides, because the simulator now delays cancels.

Trace C, a gap through the stop while another exit is working:
- First step of S2: the working exit is already a market order. The stop finds a must-exit order in
  progress and sends nothing more.
- Second step: the resting exit is changed in place to trade at once. Fills before and after the change
  belong to one order, so the total cannot exceed its size. If the gap leaves a remainder, a new
  attempt is sent for what is still held.
Works on both sides, except for the gap found below.

### One gap between the approved contracts, and the rule that closes it (APPROVED 2026-12-23)
An exit gets no answer and becomes UNKNOWN. Component 1 says a new exit must wait until it is closed.
Component 4 says a must-exit order keeps trying. Together they could wait for ever.
Rule: while an exit is UNKNOWN, no second exit is sent and an alert is raised at once. The platform
asks the venue for the order, the fills and the position. If the venue answers that the order is not
working, and its position equals ours, the order is closed as never executed and a new attempt goes
out. If the venue does not answer, only a person can act. R5 decides how that person closes the
position outside the platform.

### The cases both venues must pass

| # | Case | Expected |
|---|---|---|
| 1 | Filled at once, with no "accepted" message first | booked once, order closed |
| 2 | Several partial fills, then done | position right after each one |
| 3 | Same fill reported twice | booked once |
| 4 | Fill corrected later | position corrected, alert |
| 5 | Partial fill, then cancel confirmed | partial kept, order closed at that quantity |
| 6 | Fill arrives between cancel request and confirmation | booked |
| 7 | Cancel confirmed before the last fill message arrives | order stays open until fills add up |
| 8 | Cancel refused because the order is already filled | booked as filled, not as rejected |
| 9 | Entry rejected | no position, strategy may ask again |
| 10 | Exit rejected | new attempt, alert after the set number |
| 11 | Broker cancels our order by itself | exit: new attempt; entry: dropped |
| 12 | Warning message on a live order | order stays live |
| 13 | No answer at all | UNKNOWN, venue asked, no new entry on the symbol |
| 14 | Fill after the order was closed | booked, alert |
| 15 | More filled than ordered | booked, alert, no new entry on the symbol |
| 16 | Market order while the quote is unusable or the stock is halted | waits, then fills |
| 17 | Order changed in place while it is filling | total never above the order size |
| 18 | Entry still working when an exit is needed | exit goes now, entry cancelled, late fill closed |
| 19 | Time limit reached | order ends, also when the platform is down |
| 20 | Link lost with an order working | UNKNOWN; full case in R4 |

### How they are run

| Level | What runs | Which cases | When |
|---|---|---|---|
| 1. Simulator | whole platform, venue scripted to misbehave | all 20 | every change |
| 2. Broker adapter | whole platform plus the real adapter, fed recorded broker messages | all 20 | every change |
| 3. Paper | real connection to the paper account, scripted test strategies | those that occur or can be provoked | before each stage |

Level 2 is new. The hard cases cannot be ordered from a paper account on demand, so the messages are
recorded once from paper and then rearranged into each case.
One rule for all levels: after every case, position equals the sum of fills, no order is left without a
known state, and no exit is lost.

### Condition for the first live order (option A chosen by the operator, 2026-12-23)
- Option A: levels 1 and 2 pass in full. Then, in paper, at least 300 orders from scripted test
  strategies over at least 10 sessions, with every order and position matching the broker's records.
  Any mismatch resets the count after the fix. With 0 failures in 300 independent orders, the true
  failure rate is below about 1% at 95% confidence (3 / 300).
- Option B: levels 1 and 2 pass, then 10 clean paper sessions, with no minimum number of orders.

### What moves out of the kernel (R2 part of the cut)

| Now in kernel/orchestrator.py | Goes to |
|---|---|
| _resolve_order_route, _try_build_order_from_intent, cost gates, _execute_reverse, passive fallback | engine 9 |
| _submit_tracked_order, _poll_order_router_acks, _apply_ack_to_order, _cancel_resting_for_symbol, _prune_terminal_orders, _force_order_terminal_after_pipeline_error (removed) | engine 10 |
| _reconcile_fills, _distribute_fill_to_strategies | engine 7 (design in R3) |

Engines 9 and 10 get separate packages, so the import check can tell them apart (F-R1-4).

## R2 summary

The simulator and the broker now sit behind one contract: one order record, one fill record, one fee
calculator, one place that chooses orders, one test set. Traces A to C work on paper on both sides with
the UNKNOWN-exit rule above.
Limits: design and reading only. Nothing was run. The broker's exact message order must be confirmed
in paper (R4). The passive fill model stays unproven until small live orders measure it.
Carried forward: fills into positions and the position engine (R3); time limits for answers, restart
and lost links (R4); price cap, retry gap, end-of-day lead time, closing a position by hand (R5).
