# Feelies production architecture: the book

Version 1.4, LOCKED by the operator on 2026-12-24. This is the text to build from. Changes only by REL-2 and NUM-1. Each rule has an id. Every rule is approved by the operator.
Code commit it applies to: arch/exec 025bd0bec67821c005c07f0387c47467f2230808.

Feelies trades US midcap stocks within the day, on decisions from seconds to minutes, using the best bid and ask and the trades
(Massive) and Interactive Brokers (IBKR). Aim of this version: S2, live trading with minimum size and few symbols, after a paper
stage. "Campaign" names the build step that brings a section (section 26). "Proof" names how it is shown.

Six principles stand above the single rules:
1. An exit that makes a position smaller may always be sent. Only four things may hold it back: a halt; a broker link that is down; an
   earlier exit that can still fill; a short check, which lasts at most 30 seconds for the broker position and at most 10 seconds for the
   first confirmed quote after a halt or at the open.
2. The first exit goes at once. Every further attempt goes only after the broker has confirmed what we hold, and never for more.
3. Every position has at every moment a named owner, a protection or a stated reason why there is none, and a time at which it ends.
4. When something the platform depends on fails, opening stops at once and closing goes on by the simplest way that still works.
5. One table says for every event what stops, who is affected and how it ends (section 17).
6. No strategy result is evidence for an architecture decision.

## 1. Words

| Word | Meaning |
|---|---|
| entry / exit | an order that opens a position / closes it. A position is opened once and closed once; no adding, no partial reduction by choice |
| target zero | the lasting request that a position must become zero |
| strategy position / symbol position / broker position | what the ledger shows for one strategy and symbol / the sum over strategies and UNASSIGNED / what IBKR reports |
| trade loss limit / account loss limit | the widest loss engine 13 allows for one position / the limits of section 16 |
| venue | the simulator or IBKR |
| broker stop | the stop order that rests at IBKR as protection of a position. It is a protection, not an exit |
| order group | a one-cancels-all group at IBKR, type 2: "reduced with block" |
| session | one trading day of the platform |
| match | comparing our orders, fills and positions with the broker's |
| ledger | the one book of positions |
| session log | the one file that records everything in order |
| UNASSIGNED | the account in the ledger for quantities that belong to no known order |
| CLOSE ONLY | a small start of the program that does nothing but close all positions (RST-7) |
| in charge | exactly one of PLATFORM, CLOSE ONLY, PERSON, NOBODY; only the one in charge may send orders (section 14) |
| TAKE OVER / HAND BACK | commands by which a person takes charge / gives it back (OUT-12) |
| OVERNIGHT | the state of a position that is still open at the close (OUT-10) |
| valid / suspicious quote | defined in DAT-12 |
| D, L, E | most accepted loss in one day; in the whole first live period; money in the account |
| billed fees / allowance | what the broker charges / what we add out of caution in research |

## 2. Structure (B1 to B4; proof: ownership check, import check)

ARC-1. Engines decide. The kernel only runs the steps in order and writes the session log. It decides nothing. It is the only writer
of the log; engines hand it their records. The watchdog has its own small file (OUT-3), which the kernel copies into the log.
ARC-2. Owners:

| Engine | Owns |
|---|---|
| 1 Market data | whether data is good, late, quiet, halted or gone; valid quotes; calendar; market facts per symbol and day |
| 2 State and features | features, warm or cold |
| 3 Regime | the market state, as a fact |
| 4 Alpha | the wish to open, with expected edge. No cost filter, no exits |
| 5 Governance | which strategy version may run in which mode |
| 6 Portfolio construction | not used in S2; refused in paper and live |
| 7 Accounting | the one ledger |
| 8 Risk | account limits, the stop ladder, safety exits, price and size of the broker stop, positions in OVERNIGHT and UNASSIGNED |
| 9 Execution decision | order type, limit price, time limit, retry, cost gate |
| 10 Orders and venue | the order record, sending, broker link, matching, hard caps |
| 11 Observability | alerts, sign of life, reports |
| 12 Research and forensics | tests, verdicts, daily replay |
| 13 Position | every strategy exit |

ARC-3. Engines 9 and 10 are separate packages.
ARC-4. BACKTEST, PAPER and LIVE run the same rules, engines and limits. They differ only in where data comes from, where orders go, and
which clock runs. A mode may set smaller limits.
ARC-5. The simulator is only a venue. Any rule that decides something belongs to the platform and runs in every mode.
ARC-6. S2 runs one strategy per symbol; more is refused at build. Contracts are written per strategy, so this can be lifted.
ARC-7. S2 runs signal strategies only. A portfolio strategy is refused in paper and live.
ARC-8. The first live step trades long only.
ARC-9. A decision uses only what is in the session log or in a dated input named there.
ARC-10. The part that brings something new also removes the old part it replaces, in the same campaign.

## 3. Life of an order (B2; on the broker side B5; proof: venue cases)

States: RECORDED (in the log, not sent), SENT (no answer yet), WORKING (venue confirmed), CANCEL ASKED, UNKNOWN (no answer in time, or
link lost), and the final states FILLED, CANCELLED, REJECTED, EXPIRED. In SENT, WORKING, CANCEL ASKED and UNKNOWN the order can still
fill. After a restart RECORDED counts as UNKNOWN. A partial fill is a quantity, not a state.

ORD-1. Engine 10 keeps the order record and is the only writer of order state. Others send it requests.
ORD-2. A venue message is either a fill or a status, never both. Orders change positions only through fills. Each fill has a unique id; a
repeat is ignored, a correction replaces the original.
ORD-3. Only the venue can end an order. It is closed when the venue gave a final status and our fills add up to the quantity the venue
reports. Otherwise it stays open and the platform asks the venue.
ORD-4. A real fill is always booked, even after the order was closed. That also raises an alert. If it explains an ADJUSTMENT that was
booked before, that ADJUSTMENT is reversed in the same step.
ORD-5. Silence is never read as accepted, rejected or cancelled. No answer in time makes the order UNKNOWN; the platform asks the
venue. While an order on a symbol is UNKNOWN, no entry on that symbol.
ORD-6. An order is written to the log in full before it is sent: id, symbol, side, quantity, type, strategy, reason. Our id goes to
the broker as a label. The broker's permanent id is stored.
ORD-7. Never sell more than is held. Only one exit per symbol at a time. An exit always joins the order group of the broker stop, so that
both together count once. An exit goes at once, also when an entry is working; that entry is cancelled at the same moment, and what it
still fills is closed too. Only another exit that can still fill must end first. Exception: while an earlier exit is UNKNOWN the next one may
go as ORD-8 says, always in the same group.
ORD-8. A second or later attempt to close a symbol goes out only when the platform has the fills of the earlier exit and of the broker
stop, and the broker position, and these add up. It is for what is left. This also holds after an exit that was cancelled, rejected
or UNKNOWN. Which group it joins is said in OUT-11.
- The venue says the earlier exit is still working: it stays the exit; alert; ask again every 5 seconds. An exit that rests is
  changed in place to trade at once. An exit that is still working after 60 seconds without a halt: alert that needs an answer; it is cancelled, and
  when the cancel is confirmed a new attempt goes out.
- No answer after 5 seconds: UNKNOWN, alert. 30 seconds after sending, a new exit goes on the broker position if the broker answers that much
  (LNK-5), in the group of the UNKNOWN one. If the broker does not answer at all, the link is DOWN and only a person can act.
ORD-9. One gateway for every order, whatever caused it: tracked, booked to its real strategy, never more than the position when it is an exit,
published only when sent. Cost and admission gates apply to entries only.
ORD-10. Every run has a number that is part of every order id. An id never repeats.
ORD-11. An order sent after the broker's last good answer before the link was lost, and of which the broker shows nothing, may still
trade. The platform waits 30 seconds after reconnecting and asks again. A new exit then joins the same order group as the lost one. If the
lost order still fills and the account becomes short, LNK-11 applies.
ORD-12. If the venue cancels an exit fill later, the quantity that returns gets target zero, reason FILL CANCELLED. The exit follows
ORD-8 and gets a new group with a new broker stop. After the close OUT-10 applies.

## 4. Fill record and costs (B1; proof: fee examples of IBKR, one real statement in S2, ledger rebuild)

FIL-1. One fill record per execution, saved, only added to, the same shape from both venues: execution id, order id, broker's
permanent id, strategy, symbol, side, reason; quantity, price, maker or taker; times of decision, sending, execution, receipt; bid,
ask and sizes at decision and at arrival; billed fees (commission, exchange, regulatory, other), each ESTIMATED or CONFIRMED;
origin and versions of fill model and fee table. A correction is a new record that names the one it replaces.
FIL-2. Three places for cost, never mixed: what the market takes is in the price; what the broker charges is in billed fees; allowances
are a separate line. Extra slippage and impact move the price.
FIL-3. Positions, equity, loss and limits use price and billed fees only. Every research verdict uses the result after allowances.
Reports show both.
FIL-4. One fee calculator with a dated table, applied per order. It serves the cost gate, the simulator and paper. In live it is the
first estimate; the broker's report replaces it, and a difference above the limit (section 20) raises an alert. In paper, fees stay
ESTIMATED if the broker sends none.
FIL-5. Execution cost is measured one way in every mode: fill price against the mid at decision, plus billed fees. The disclosed cost
of a strategy, the cost alarm and the forensics use this definition.
FIL-6. Stress applies separately to spread and impact, fees, allowances, and delay.
FIL-7. Holding costs are booked to the position by day, not to a fill.
FIL-8. Prices are kept in whole units of 1/10,000 dollar. Tick size is data per stock and date. A finer price is kept as reported beside
the rounded one, flagged, and the cash of the fill is taken from the broker's amount. It never stops anything.

## 5. Simulator (B2, broker stop and order group B5; proof: hand-made tapes; truth only from live orders)

SIM-1. One simulator. The venue sees only what a broker sees: symbol, side, size, type, limit or stop price, time limit, order group, our
label. No reason, no strategy.
SIM-2. Market orders are priced on the quote at arrival and walk past the displayed size. More slippage depends on spread, displayed
size and volatility, never on our reason. An unusable quote makes the order wait.
SIM-3. Resting orders: the queue ahead is the displayed size at our price at arrival; only exchange trades at our price reduce it; we
fill only from volume beyond it, share by share, each share once; a trade through our price fills us; the price is our limit,
never better.
SIM-4. An immediate-or-cancel order trades what it can on arrival; the rest is dropped. Any other limit order that does not cross on
arrival rests.
SIM-5. Delays exist and are above zero for data, order, cancel and fill report.
SIM-6. Three settings, always run together for resting orders: STRICT (full queue, no cancels ahead), BASE (full queue, a share of the
drop in size is cancels ahead), GENEROUS (half the queue, all of the drop). A passive result must hold under all three.
SIM-7. Each order stores its predicted fill chance.
SIM-8. Closing-auction orders are refused in every mode until the official price is used.
SIM-9. Every setting has a source (MEASURED, PUBLISHED, ASSUMED) and a date. A setting without effect, and an unknown setting name, are
refused at build.
SIM-10. The simulator can produce on demand: late answers, a fill during a cancel, partial fill then cancel, rejects, silence,
disconnects, a later cancelled fill.
SIM-11. The broker stop is triggered by a trade at or through its price in regular hours and then is a market order.

## 6. Order decisions (B2; proof: venue cases, scripted strategies)

PLN-1. Engine 9 receives one request and answers with an order plan. Requests are: ENTER (symbol, strategy, quantity), TARGET ZERO (symbol,
strategy, reason), PROTECT (symbol, whole quantity, stop price; from engine 8 only; one per symbol). It is the only place that chooses an order type.
PLN-2. Two urgencies. MUST EXIT, for every exit, keeps trying until the position is closed. ENTER gives up; the strategy must ask again.
PLN-3. Time limits: entries are immediate-or-cancel. Exits and broker stops are valid until the close. If an exit is not filled after
10 seconds, the platform asks the broker and alerts.
PLN-4. An exit is never given up silently. After a reject, cancel, expiry or remainder a new attempt follows ORD-8, with a minimum gap,
and an alert after a set number. Engine 9 alone retries.
PLN-5. A reversal is two decisions: the exit closes first; the entry is then checked again as new.
PLN-6. The end-of-day flatten starts a set time before the close. Zero is refused at build.
PLN-7. A resting entry is withdrawn when the strategy no longer wants it.
PLN-8. One cost gate, in engine 9, on entries only, with the shared fee calculator, the real position size and the price of the plan it
chose. Strategies state the expected edge of the whole trade and do not filter on cost.
PLN-9. When a resting exit must trade at once, changing it in place is preferred to cancel and resend.
PLN-11. A wish to open is carried out within 5 seconds or dropped with a recorded reason. A refused entry never takes an exit with it: in a
reversal the closing part always goes (PLN-5).
PLN-10. First live step: entries are limit orders of the type immediate-or-cancel with a cap on the price. Exits are market orders. The
broker stop is the only resting order. Passive orders come in a second step, first of all to measure the fill model.

## 7. Venue cases (cases 1 to 20: B2 on the simulator, B5 on the real adapter with recorded messages; 21 to 24: B5 on both)

| # | Case | Expected |
|---|---|---|
| 1 | filled at once, no "accepted" message first | booked once, order closed |
| 2 | several partial fills, then done | position right after each |
| 3 | same fill reported twice | booked once |
| 4 | fill corrected later | position corrected, alert |
| 5 | partial fill, then cancel confirmed | partial kept |
| 6 | fill between cancel request and confirmation | booked |
| 7 | cancel confirmed before the last fill message | order stays open until fills add up |
| 8 | cancel refused because already filled | booked as filled |
| 9 | entry rejected | no position |
| 10 | exit rejected | new attempt by ORD-8, alert after the set number |
| 11 | broker cancels our order | exit: new attempt by ORD-8; entry: dropped |
| 12 | warning on a live order | stays live |
| 13 | no answer | UNKNOWN, venue asked, no entry on the symbol |
| 14 | fill after the order was closed | booked, alert |
| 15 | more filled than ordered | booked, alert, NO ENTRIES for the account |
| 16 | market order while the quote is unusable or the stock is halted | waits, then fills |
| 17 | order changed while filling | total never above its size |
| 18 | entry working when an exit is needed | exit now, entry cancelled, late fill closed |
| 19 | time limit reached | ends, also when the platform is down |
| 20 | link lost with a working order | UNKNOWN |
| 21 | broker stop fires while the platform is down | the match books the fill; position closed, reason STOP AT BROKER |
| 22 | broker stop fires while an exit is being sent | together never more than the position; both have a final state |
| 23 | broker stop rejected | alert; one new attempt after the broker has answered; then OUT-5 |
| 24 | broker stop left after the position is closed | cancelled at once; no entry on the symbol until confirmed |

VEN-1. Both venues pass the same cases. After each: the ledger equals the sum of its entries, no order without a known state, no exit lost.

## 8. Position engine (B3; proof: switch-on gate)

ENG-1. It decides when and why a position ends, not how. It sets target zero with a reason. The target is not a quantity, is never
withdrawn, and stays until the position is zero.
ENG-2. It reads fills (through the ledger message), prices, time, signals, the market state, the strategy's safety gate and the symbol
states of engine 1. It never reads order messages.
ENG-3. Its quantity always equals the strategy position in the ledger. A difference raises an alert; the ledger wins.
ENG-4. A fill from an entry whose position already ended opens a record with reason LATE FILL; engine 8 asks for target zero at once, engine
13 only records it.
ENG-5. Time is an input: a regular clock signal, the same interval in backtest from the simulated clock. Deadlines and the blind exit work
without quotes.
ENG-6. A corrected fill updates the quantity and writes a new record in place of the old one.
ENG-7. A position ended by someone else is closed with that reason.
ENG-8. It keeps only its own decision state: deadline, best and worst move, reason, state. Size and cost come from the ledger.
ENG-9. The deadline is fixed at entry and cannot be moved. It runs during a halt.
ENG-10. The blind limit is the time since the last valid quote of the symbol arrived, whatever the reason. It does not run during a
halt.

## 9. Who may end a position (B3)

| Cause | Owner |
|---|---|
| signal flat or reversed, hazard spike, the safety gate says off | engine 13, "reason gone" |
| maximum age; trade loss limit; trailing stop and profit target; blind limit; engine's cutoff before the close | engine 13 |
| safety stop; end-of-day flatten; every CLOSE ALL of section 17; no confirmed broker stop; LATE FILL, FILL CANCELLED, OVERNIGHT, UNASSIGNED; operator | engine 8 |
| broker stop | the broker, for engine 8 |

EXI-1. Every strategy declares an exit policy with a trade loss limit of at most 3%; otherwise the build refuses it.
EXI-2. Only engines 13 and 8 may ask for a position to be closed. Both ask for target zero. Several requests are one target. The first
starts the exit; later ones are recorded.
EXI-3. The closing reason is the one that started the exit, with all others listed.
EXI-4. The safety stop is independent: it reads the ledger and the last valid quote itself and uses nothing of engine 13.
EXI-5. Engine 8 takes the trade loss limit from the approved settings file and fixes the width of the safety stop and of the broker
stop at entry. The safety stop is always wider than the trade loss limit, except when the price of an UNASSIGNED quantity is
nearer; the broker stop is always wider than the safety stop. If the safety
stop fires first, that is an alert. Positions without a trade loss limit (UNASSIGNED) get the fixed distances of section 20 from the
price at which they were found. A symbol has one safety stop and one broker stop for its whole symbol position, at the nearer of the prices. An
unknown symbol is subscribed at once; without a valid quote the broker's last price counts, then the average cost.
EXI-6. Exit settings that are not calibrated are allowed for test strategies in backtest and paper, refused in live.
EXI-7. A signal that asks to add or to reduce is refused with a recorded reason.
EXI-8. Bad data alone never closes a position; only the blind limit and the feed rules do. A feature that is not ready stops entries; it
never switches a gate off and never closes a position.

## 10. Ledger (B1; proof: rebuild and compare)

LED-1. One ledger, engine 7. Entries of five kinds: FILL, CORRECTION, ADJUSTMENT (a confirmed difference with the broker that no fill
explains), HOLDING COST, CASH. Only the first three change a position. Nothing else does. In backtest there is no ADJUSTMENT unless a
test puts one in.
LED-2. Kept per strategy and symbol. The symbol total is worked out, never stored.
LED-3. For each entry: save, apply, publish one message with the new state. If applying fails, entries stop and the ledger is rebuilt once
from the log. If that fails too, the process ends and counts as a crash. If the rebuild works but differs from the running ledger, NO ENTRIES until a
person lifts it.
LED-4. The message carries strategy, symbol, entry, quantity and cost after it, realized profit, fees. Everyone else listens; nobody keeps
their own position arithmetic.
LED-5. First in, first out, in exact whole numbers.
LED-6. Readers get a fixed copy.
LED-7. A fill that belongs to no known order goes to UNASSIGNED. It counts in the symbol position and in risk, stops entries on the
account and raises an alert. Exception: fills of a close by hand (OUT-7).
LED-11. If the broker holds less than the ledger and no fill explains it, the missing quantity is booked against the strategy that holds the
symbol, reason ADJUSTMENT; its position ends or shrinks. If the broker holds more, the extra quantity goes to UNASSIGNED.
LED-8. Rebuilt from its saved entries and compared at the end of every backtest and session and after every restart. A difference stops
entries.
LED-9. The day's starting equity and the profit since then are saved. In paper and live the starting equity comes from the broker. A
small file for the live period holds equity at its start, date, L, the result of each day, deposits and withdrawals. No deposits or
withdrawals during a session.
LED-10. Always true: strategy positions and UNASSIGNED add up to the symbol position; the symbol position equals the sum of its signed
entries; the change of cash equals the cash of all entries; the engine's size equals the ledger's.

## 11. Switch-on of the position engine (end of B3)

SWI-1. Decided by scripted strategies and rules only, never by profit. In order: (1) the test battery with new members for cancelled and
expired exits, late entry fills, dropped requests, sub-cent prices, silence and corrected fills, each with a broken engine it must
catch; (2) every way an exit starts that exists at the end of B3 (engine 13, safety stop, end-of-day flatten) against every venue
case from 1 to 20 that can happen to an exit; (3) 3,000 random sequences without a broken rule; (4) the engine is made to fail: the
safety stop and the end-of-day flatten still close; (5) recorded in-sample days: no rule broken, two runs identical; (6) then the old
exits are removed.
SWI-2. Checked after every event: the position equals the sum of its ledger entries; once an exit is decided the target stays zero; no exit is
larger than the position; no position outlives its deadline by more than one clock interval without a working exit, a stated reason
that holds the exit back, or an alert; every closed position has one starting reason; same input, same output.
SWI-3. No claim that the engine improves results may be made from the switch-on.
SWI-4. Scripted strategies; they read no market signal:

| Strategy | What it forces |
|---|---|
| Hold | the deadline |
| Loser | the trade loss limit, including a gap through it |
| Winner, fixed and trailing | both profit rules |
| Reason gone | flat signal, hazard spike, safety gate off |
| Reverser | exit first, then a fresh entry |
| Quick re-entry | a late fill from the position before |
| Late entry | refusal near the close, and the end-of-day flatten |
| Two at once | two symbols, two strategies, one account loss (put in by the test; real in B4) |
| Quiet stock | exits with no quotes arriving |

## 12. Market data (B5; formats in B1; proof: recorded messages with faults put in)

| State | Known by | Open positions |
|---|---|---|
| Feed LIVE | messages arrive and are young | normal |
| Feed LATE | delivery slower than the limit at two clock signals in a row, judged with the last good clock (DAT-5); ends after 10 good seconds | exits continue; after 30 seconds CLOSE ALL |
| Feed DOWN | disconnected; no message at all for 5 seconds; or both heartbeat symbols silent for 5 seconds | grace time of 30 seconds, then CLOSE ALL; the grace time stops at the first good message (DAT-16) |
| Symbol QUIET | feed live, no quote of this symbol for 60 seconds | blind limit |
| Symbol SUSPECT | several unreadable messages in a short time | exits continue on the last valid quote; blind limit |
| Symbol HALTED | MKT-2 | exits wait (MKT-3) |

What each state does to entries is in section 17.

DAT-1. Engine 1 owns these states and publishes them in the same queue as quotes.
DAT-2. Sequence numbers only sort and drop repeats and quotes that are older than the last one. A gap is a disconnect, a queue overflow, or a
late or missing confirmation.
DAT-3. Heartbeat: two very active symbols that we do not trade are always subscribed, and the broker's Halted tick is watched for them too. If both
are silent, the feed is DOWN, even if other messages arrive. While both are halted only a disconnect counts as DOWN.
DAT-16. LATE and DOWN share one timer. It stops at the first good message, entries wait for 10 good seconds. If the feed is LATE or DOWN again before
these are over, the timer runs on. Without any good clock that day LATE can not be judged; then entries stay off (clock wrong).
DAT-4. A clock signal comes at a fixed interval whatever the feed does.
DAT-5. Three times are measured and never mixed. Delivery: from the exchange to our receipt; the receipt is taken from the last good clock,
carried on by the internal counter. Processing: from receipt to decision. Quiet: since the last quote. An unchanged quote of a live feed stays
valid as a price; the blind limit runs all the same (ENG-10).
DAT-6. After an interruption a symbol is good at its first valid quote. Features with history are cold; entries wait until they are warm;
exits do not wait.
DAT-7. One unreadable message is counted and dropped. One symbol's trouble never stops the others.
DAT-8. Trouble with data never ends the main loop.
DAT-9. The halt and price-band channel is subscribed and recorded.
DAT-10. Backtest replays the same states; faults can be put in.
DAT-11. One live session is recorded, later fetched from history, both are run, and every difference in signals explained.
DAT-12. A quote is valid when bid and ask are above zero, the bid is below the ask and both sizes are above zero. A valid quote is
suspicious when its mid is more than 3% away from the last valid quote that was confirmed or not suspicious, whatever its age, or when its spread is above 2% and
above 5 times its median of the last 5 minutes. The first quote after a halt is always suspicious. Entry size, stops, limits, marks and
features use only valid quotes. A suspicious quote opens nothing. It may trigger a stop or a loss step only when confirmed: by a second
valid quote at that level at least half a second later, or by a trade there. After 2 seconds without a better quote it counts as
confirmed. Until then it triggers no exit of any kind and does not change the best or worst move. The broker stop does not wait for this.
DAT-14. Trades: a dated list says which trade conditions count for prices, features, fills in the simulator and stops. Others are recorded only.
DAT-15. A feature that is not ready for 30 minutes of a session raises an alert. One that is never ready on a test day fails the check. Its
last value is not used after it stops being ready.
DAT-13. Clock. Lengths of time are measured with the computer's internal counter, which does not jump. The time of day has three sources: the
computer's clock, the exchange time on the quotes, the broker's time. An error above 250 milliseconds, or no check against the time
server for 10 minutes, is "clock wrong". For closing at the end of the day the source that is furthest ahead counts, if a second
source confirms it to within 5 seconds; otherwise the computer's clock as it was at the last good check, carried on by the counter.

## 13. Broker link (B5; proof: recorded messages; pulled cable in paper)

States: UP (both links answer, books match). DOWN (closed, code 1100, or no answer to the regular check): exits are kept as target, not
sent. MATCHING (link back, not yet compared): exits by LNK-5.

LNK-1. The broker is asked for its time at a fixed interval. No answer in time means DOWN.
LNK-2. While DOWN nothing is sent and nothing is queued. Every order without a final status becomes UNKNOWN. After reconnecting, engine 9
decides again.
LNK-3. The gateway's resubmission setting is off; this is a start condition. (It may be on only in the recording and in the paper test
that compares both settings.)
LNK-4. Reconnecting is automatic, with growing pauses and the same client id.
LNK-5. The match, in this order: executions since midnight, open orders, positions, account values. Missing fills are booked first. It
works per symbol: exits on a symbol are free as soon as its fills, orders and position agree. After 30 seconds exits go on the
broker position, never for more than it. Orders at the broker are taken over by CHG-3. If the broker does not answer, the link is DOWN. Entries are free when all symbols agree. A
difference in account values only alerts.
LNK-6. It runs at start, after every reconnect, at a fixed interval, when an order becomes UNKNOWN, and at the end. The regular match does
not stop entries; only a lost link or a found difference does.
LNK-7. A difference counts only if it is still there in a second check 5 seconds later with no order in progress on that symbol. In
progress means: sent, being cancelled, or due to trade at once. A resting broker stop is not in progress. The second check may be put
off by 30 seconds at most; then the difference counts.
LNK-8. The broker position is the truth about what we hold. Our fill record is the truth about why.
LNK-9. The account is used by Feelies only. No manual trades in a session except the close by hand.
LNK-10. A difference that is still unexplained after the second check is booked by LED-11, stops all entries and alerts. The platform keeps
an UNASSIGNED quantity under the safety stop, the broker stop and the end-of-day flatten; a person decides whether to close it earlier and
confirms the books. Without an answer OUT-1 applies. If the unexplained quantity grows again after that, STP-7 applies.
LNK-11. While the platform is long only, a short position at the broker is an error: after the second check engine 8 has it bought
back, entries stop, alert.
LNK-12. The gateway's daily restart is outside market hours. The weekly login needs a person and is on the start checklist.
LNK-13. The platform follows the broker's own position reports. A change that no fill of ours explains yet stops entries at once, and an exit
on that symbol first needs the confirmed broker position, at most 30 seconds. When a fill explains it, the stop of entries ends by itself.
After the second check of LNK-7 it is an unexplained difference.

## 14. Session log and restart (log B1, restart B6; proof: 300 random kills)

LOG-1. One session log on disk, only added to, in order of arrival: version of code and settings, every dated input of the day with its
checksum, orders, broker answers, ledger entries, decisions, state of engine 13, the day's equity, levels and blocks, operator commands,
clock signals, data states, halts. Every decision record carries the quote and the values it used.
LOG-2. Write first, act second. Order before it is sent, fill before it is applied, level before it takes effect; forced to disk.
LOG-3. Market data is recorded in batches; losing the last second is acceptable.
LOG-4. Every record has a number and a checksum. A broken last line is cut off at start. Damage elsewhere is a damaged log (RST-5).
LOG-5. State is rebuilt by reading the log with the same code that handles live events.
LOG-6. Disk. At start at least 20 GB free. Below 5 GB: alert, NO ENTRIES, and the recording of market data stops. A reserve file of 1 GB is
kept for the log and released when needed. If the log still can not be written, CLOSE ONLY takes charge at once; it needs no session log and
writes to the second disk. That session log then counts as damaged.
LOG-7. A damaged log is closed by a person, by name and with a reason, when the broker shows zero positions and orders. The new log begins from the
broker's books. Levels that a person must end are also kept in the watchdog's file.
LOG-8. The small log of CLOSE ONLY is read in as fill records before the first match of the next start.

### Who is in charge

Exactly one of four is in charge. The mark stands in the watchdog's file on the second disk and survives every restart, also of the computer.

| In charge | What runs | Who may send orders | Begins | Ends |
|---|---|---|---|---|
| PLATFORM | the platform | the platform | DAY START; HAND BACK with RESTART | when another one takes charge; when the session ends with zero |
| CLOSE ONLY | CLOSE ONLY | CLOSE ONLY | third crash; damaged log at a restart; log can not be written; platform can not trust itself (STP-7); DAY START refused or not done one minute before the open; a person | when the broker shows zero positions and zero orders; or at a DAY START of a later day that succeeds (OUT-10) |
| PERSON | nothing; the watchdog alerts | the person, by hand | TAKE OVER, from the platform or from CLOSE ONLY; wrong account (SES-2) | HAND BACK |
| NOBODY | nothing | nobody | only when the broker shows zero positions and zero orders | next DAY START |

CHG-1. For every change the mark is changed first. Then the program that ran is ended, and the watchdog confirms that it has ended. Only then may the next
one act.
CHG-2. Whoever begins, after a change or after a crash, waits until 30 seconds have passed with a good link, then reads orders and position from the
broker, then acts. That holds for CLOSE ONLY after a CLOSE ONLY as well.
CHG-3. Orders found at the broker are taken over, known to the log or not: a sell stop within the position becomes the broker stop, with its group; any
other sell order counts as the earlier exit (ORD-8); a buy order is cancelled. If there is more than one stop on a symbol, all but one are cancelled and
confirmed before an exit goes out.
CHG-4. During the session the watchdog always starts whatever is in charge. After the close it does so until that program has noted a planned end:
zero positions and zero orders at the broker, or the lasting stop of OUT-10 confirmed. In the second case it stays in charge without running.
CHG-5. With PERSON in charge nothing starts, not in the morning either.
CHG-6. After a third crash, a damaged log, a log that can not be written, or a platform that can not trust itself, the platform does not run again that day.
CHG-7. Commands go to the one in charge. The 10 seconds of OUT-4 hold only while PLATFORM is in charge. With CLOSE ONLY in charge the watchdog answers
STOP ENTRIES and the CLOSE commands itself: they are already being carried out.

RST-1. Only one copy of the platform can run on an account.
RST-2. All levels survive a restart. Those that a person ends (section 17) are lifted only by a person.
RST-3. The watchdog always starts the version that ran at the start of the day.
RST-4. RESTART means: this day's session had begun and PLATFORM is in charge. Only three things can stop it: another copy is running; the broker shows a
different account; the log is damaged. Everything else on the list of SES-3 only keeps entries off. Steps: read the log and rebuild; connect to
the broker; CHG-2 and CHG-3; match; place missing broker stops; connect the feed. Exits because of time, CLOSE ALL or a missing feed need no quote;
exits because of price need a valid one. Anything overdue acts now. An alert is sent; no exit waits for its answer, and OUT-1 applies to it.
Entries stay off until a person allows them.
RST-5. Damaged log at a RESTART: CLOSE ONLY takes charge, also when the broker shows zero at that moment, because an entry may still fill. At a
DAY START: no start, a person is called; OUT-10 applies.
RST-6. After the third crash in a day CLOSE ONLY takes charge.
RST-7. CLOSE ONLY: no strategies, no position engine, no session log needed. It runs with the platform's client id, through the gateway of engine 10, and
writes its own small log with its own run number on the second disk, each order before it is sent. Steps:
- Ask the broker which account it is (SES-2). A different one: send nothing, PERSON takes charge.
- CHG-2 and CHG-3. While the link is down it keeps trying to connect. In the long-only step every buy order is an entry and is cancelled.
- Send one exit per symbol into the order group of the broker stop. If it can not tell the group, it cancels that stop first. If that cancel has no
  answer after 30 seconds it asks for orders and position again and sells only when the stop is no longer shown; otherwise it calls a person.
  Never more than the broker position. Every exit has a group.
- An exit that is still working after 60 seconds without a halt is handled as ORD-8 says.
- Halts: by the broker's Halted tick.
- It never gives up: after 10 attempts on a symbol it calls a person and tries every 30 seconds. While it can not sell, it keeps a broker stop in place:
  at the price of the old one, or without an old one 3% below the broker's last price, or below the average cost if there is no price.
- What is left at the close gets the lasting stop of OUT-10 and the mark OVERNIGHT in the watchdog's file.
- A short position in the long-only step is bought back.
- It ends when the broker shows zero positions and zero orders, or after the close when the lasting stop is confirmed (CHG-4), and calls a person. The watchdog watches it and restarts it when it dies or hangs.

## 15. A session (B6; proof: every check forced to fail; daily replay)

SES-1. One settings file for strategy and limits, for all modes. A mode's small file may set only connection, account and smaller limits.
SES-2. The PAPER or LIVE file names the exact account. Every program that can send orders first asks the broker which account it is. If it is a different
one it sends nothing, PERSON takes charge, and an alert goes out.
SES-3. DAY START, before the first order, checked by the platform:

| Check | If it fails |
|---|---|
| trading day; official open and close known | no start |
| account matches | no start; PERSON takes charge |
| login valid; resubmission off | no start |
| log readable; only one copy; disk space | no start |
| books match; no unknown position or order; no position in OVERNIGHT | no entries |
| no level left from before that a person must lift | no entries until a person lifts it |
| feed live, heartbeats seen, clock correct | no entries |
| calibration and event files of today | strategies that need them stay off |
| test alert confirmed by a person | no start |
| approved version of code and settings | no start |
| PLATFORM may take charge (not PERSON, CHG-5) | no start |

If the start is refused or not done one minute before the open, CLOSE ONLY takes charge then (CHG-5 excepted), so that the wait of CHG-2 is over at
the open. It asks the broker itself and ends if all is
zero.

SES-4. The calendar is a dated file for the whole year with short days. A date not covered refuses the start. The broker's hours for the
day are compared with it. (Calendar built in B1.)
SES-5. Decision times count from the official open in every mode. Decision times that were missed (pause, restart, late start) are recorded and
skipped.
SES-6. Values from earlier days are a saved input with date and checksum, the same file in every mode. Missing or old: the strategies
that need it do not trade.
SES-7. End, counted from the real close: entries stop; engine 13 closes at its cutoff; the safety flatten follows. Entries are cancelled
first. A broker stop is cancelled only when its position is zero. A last match shows zero positions and zero orders; only then
disconnect. If a position is left at the close, OUT-10 applies and the session ends with the result OPEN POSITION, never as complete.
SES-8. Stop by hand: STOP ENTRIES or CLOSE ALL. Ctrl+C and a terminate signal mean CLOSE ALL, then the steps of SES-7. A second Ctrl+C
does not skip them. A signal only sets a mark that the main loop reads.
SES-9. After the session the recorded day is replayed through the backtest with the real fills. Decisions must be the same. A difference
is explained before the next live session.
SES-10. A short report: orders, fills, costs against the model, alerts, differences, open questions.
SES-11. LIVE is switched on by a person for one day at a time, after seeing the checks and the day's limits. It switches off at the end of
the session.

## 16. Account limits (B4; proof: each reached on every order path, an exit still passes)

| Limit | Applies to | Checked by | When reached |
|---|---|---|---|
| loss today, first step | account | 8 | section 17 |
| loss today, second step | account | 8 | section 17 |
| loss since live started | account | 8 | section 17 |
| dollars per position (falls with the loss, LIM-11) | symbol, entries | 8 and 10 | entry reduced or refused |
| dollars in all positions (falls with the loss, LIM-11) | account, entries | 8 and 10 | entry reduced or refused |
| open positions | account | 8 | entry refused |
| buying power: the smaller of ours and the broker's | account, entries | 8 | entry reduced or refused |
| dollars and shares per order | entry | 10 | refused |
| share of normal volume | entry | 8 | entry reduced |
| limit price too far from the last valid quote | entry | 10 | refused |
| quantity not above the position (LIM-6) | exit, broker stop | 10 | cut to the position |
| entry orders per minute and per day | symbol, account | 10 | section 17 |
| rejects in a row | account | 10 | section 17 |

LIM-1. Engine 8 decides whether and how much. Engine 10 checks hard caps again just before sending, with its own code and no model; no
path can skip it.
LIM-2. Limits are in dollars, fixed before the session. During it they can only be lowered.
LIM-3. Loss today = equity at the start of the day minus equity now; open positions at the price they could be closed at, by valid quotes, billed
fees included; saved. With a position OVERNIGHT the day starts with the equity saved at the close before, so the loss over night counts.
LIM-4. Tested on every fill, every valid quote of a held stock and every clock signal. While a held stock has no valid price (halt, blind) the last
known loss stays and no entry is allowed on the account.
LIM-5. A working entry counts as filled.
LIM-6. An exit is never refused by a limit. Its only cap is the position: the ledger's symbol position. If a match of that day found a difference on
the symbol, or a change by LNK-13 is not yet explained, the cap is the broker position of the last report plus our fills booked since. The same cap holds for a broker stop. Exits more often
than the minimum gap raise an alert.
LIM-7. A model may make a new entry smaller. It is not part of a limit.
LIM-8. Same limits and same reaction in every mode. In backtest a day that reaches the second step ends there and is counted. Loss since live
started is worked out over the days afterwards (RUN-1). The first verdict of STR-5 is the one exception.
LIM-9. A loss limit is not a guarantee: a price can jump past it.
LIM-11. Dollars per position = R / 0.20 and dollars in all positions = R / 0.07, where R is the smaller of D minus loss today and L minus loss since
live started. A profit does not raise R above D, and R never rises during a day: the largest loss of the day counts. Never above E.
LIM-10. Loss since live started = equity at the start of the live period, plus deposits, minus withdrawals, minus equity now.

## 17. Stop ladder (B4; proof: each trigger simulated in B4 with a position open and with an order in flight; real where the last column says)

| Level | Entries | Exits | Applies to |
|---|---|---|---|
| NORMAL | yes | yes | |
| NO ENTRIES | no; working entries cancelled | as usual | symbol, strategy or account |
| CLOSE ALL | no; working entries cancelled | target zero for everything until reached | symbol, strategy or account |

NO ENTRIES. "Itself" = ends by itself when the cause is gone.

| Event | For | Ends | Answer needed | Real in |
|---|---|---|---|---|
| feed LATE or DOWN | account | itself | no | B5 |
| processing above 2 seconds | account | itself | no | B4 |
| clock wrong; watchdog gives no sign of life | account | itself | no | B6 |
| broker link DOWN, or MATCHING after a lost link | account | itself, after the match | no | B5 |
| position change not yet explained by a fill (LNK-13) | account | itself, or becomes an unexplained difference | no | B5 |
| broker stop not confirmed | symbol at once, account after 5 seconds | itself | no | B5 |
| ledger being rebuilt | account | itself, when it agrees | no | B4 |
| held stock without a valid price | account | itself | no | B5 |
| halt | symbol | itself, 5 minutes after the halt | no | B5 |
| near a price band; no valid quote; QUIET; SUSPECT; a needed feature not ready; an order UNKNOWN; a broker stop left over | symbol | itself | no | B5 |
| first 5 and last 30 minutes of the day | account | itself | no | B3 |
| short-sale restriction (short entries only) | symbol | itself | no | later step |
| entry order rate of a symbol; after CLOSE ONE SYMBOL; after a position was closed because its broker stop was not confirmed | symbol | person | no | B4, stop B5 |
| entry order rate of the account; 3 rejects in a row; first loss step; ledger differs after a rebuild; error in engine 5, 11 or 12 | account | person | no | B4 |
| more filled than ordered; fill of no known order; unexplained difference; short position in the long-only step | account | person | yes | B5 |
| disk below 5 GB; STOP ENTRIES | account | person | no | B6 |
| after a crash | account | person | yes, with a position open | B6 |
| an alert that needs an answer, unanswered for 5 minutes | account | person | it is one | B6 |
| costs far above plan | strategy | person | no | B4 |

CLOSE ALL.

| Event | For | Ends | Real in |
|---|---|---|---|
| operator's CLOSE ONE SYMBOL | symbol | when it is zero; then NO ENTRIES as above | B6 |
| error in the code of a strategy, its safety gate, or engine 2 or 4 | strategy | person | B4 |
| second loss step; loss since live started | account | person, by STP-6 | B4 |
| processing above 2 seconds for 30 seconds; error in engine 1, 3 or 13 | account | person | B4 |
| feed LATE for 30 seconds, or DOWN longer than the grace time | account | person | B5 |
| an alert that needs an answer, unanswered for 15 minutes with a position open; operator's CLOSE ALL | account | person | B6 |
| end of day | account | itself, when the broker shows zero | B3 |

The process ends.

| Event | What follows | Real in |
|---|---|---|
| error in engine 7, 8, 9, 10 or the kernel; ledger can not be rebuilt | the watchdog restarts it; counts as a crash | B6 |
| third crash; damaged log at a restart; log can not be written; the platform can not trust itself (STP-7) | CLOSE ONLY takes charge; no more trading that day; a person | B6 |
| TAKE OVER; different account | PERSON takes charge | B6 |
| planned end of a session or by Ctrl+C | noted in the watchdog's file; neither restarted nor counted as a crash | B6 |

Alerts that need an answer, besides those marked above: an order UNKNOWN for more than 1 minute (a resting broker stop during a link outage does not count); an exit that failed 3 times or is still working after 60 seconds without a halt; a position in OVERNIGHT.
Alert only: slowest 1% of the last 100 decisions above 3 milliseconds; fee difference; difference in account values.

STP-1. Engine 8 owns the ladder. The strictest active level counts. Any part may ask for a stricter level, none for a looser.
STP-2. The main loop never ends because of a limit, bad data or a level while a position or an order is open. It ends only as the third table
says, or after the close when every position in OVERNIGHT has its lasting stop confirmed.
STP-3. The closing part of CLOSE ALL lasts until the broker shows zero. It works through engine 9. Entries stay off until the level ends as the
table says.
STP-4. Before a process ends on purpose it writes why, in the log and in the watchdog's file.
STP-5. Levels are tested on fills, valid quotes and clock signals. Every change is in the log before it takes effect: who, when, why.
STP-6. A person lifts a level by name and with a reason; it is refused while the cause is present. After CLOSE ALL for a loss not before the
next day; after the loss since live started only with a written review.
STP-7. The platform can not trust itself when an order leaves that no engine asked for, or when an unexplained quantity grows again after it was
booked. Then CLOSE ONLY takes charge at once.

## 18. Outside the platform (broker stop B5, the rest B6; proof: practised in paper)

OUT-1. Every level for the account, every CLOSE ALL except the normal end of day, every crash, restart and end of the process sends an alert to a phone, over
two separate channels, outside the main loop. It says what happened, what is held and what the platform is doing. Which alerts need an answer
is said in section 17. Those are repeated every minute. Unanswered for 5 minutes: NO ENTRIES for the account. Unanswered for 15 minutes with a
position open: CLOSE ALL. While the platform is not running, the watchdog sends and repeats the alerts, over the same two channels.
OUT-2. An outside monitor on another computer expects a sign of life from the platform and from the watchdog during a session and calls
the person when one stops. While PLATFORM is not in charge it watches only the watchdog.
OUT-3. A watchdog, a small separate program, starts the platform and CLOSE ONLY as section 14 says, checks their sign of life, restarts them when they
hang or die, and counts crashes. It has its own small file, on a second disk: who is in charge, OVERNIGHT, commands, crashes, planned ends, levels that
a person must end, and the official open and close of the next 10 trading days, which the platform renews at every DAY START. Without a time for the
day it calls a person. It never sends orders and holds no trading logic. The operating system restarts the watchdog when it dies; the platform
checks its sign of life.
OUT-4. Commands: STOP ENTRIES, CLOSE ONE SYMBOL, CLOSE ALL, TAKE OVER, HAND BACK, ALLOW ENTRIES, LIFT A LEVEL, CONFIRM BOOKS, CONFIRM ALERT, SHOW
STATUS, START CLOSE ONLY. All go through the watchdog, which writes them down first. If the platform does not confirm STOP ENTRIES, CLOSE ONE SYMBOL
or CLOSE ALL within 10 seconds, it is restarted and carries out the command first; that counts as a crash. During a start the watchdog keeps
commands and hands them over first; the 10 seconds begin when the platform is ready. If the restart fails, a person is called. STOP ENTRIES, the
CLOSE commands, TAKE OVER and CONFIRM ALERT must work from a phone. Commands that allow more work only at the trading computer.
OUT-5. When an entry fills, engine 8 asks for a broker stop for the whole symbol position, valid for the day. A symbol has one broker stop and one order
group. The stop is changed when the quantity changes. If it is not confirmed after 5 seconds: alert and one new attempt after the broker has answered.
If it is not confirmed for 30 seconds, the platform closes that position. The 30 seconds run from the fill, or from the moment the platform learns
that a stop is missing; they do not run while the link is DOWN or MATCHING and start anew after a match.
OUT-6. Closing by hand: a written page, tested in paper before the first live day and monthly. First TAKE OVER. Wait for the message that the
program has ended, then 30 seconds with a good link (CHG-2). Without that message do not sell; switch the trading computer off first. Then stock by stock: cancel every
order, wait until all are final, read the position, sell. Then check that positions and orders are zero. Then HAND BACK. With a second user name,
on a phone with its own connection. The broker's phone number is on paper.
OUT-7. Fills of a close by hand are booked to the strategy that holds the symbol, up to its quantity, reason CLOSED BY HAND; only the rest
goes to UNASSIGNED. A person confirms the books.
OUT-8. LIVE needs a person who can be reached within minutes for the whole session.
OUT-9. Paper and live run on a separate computer that does nothing else, with power backup and a second internet path.
OUT-10. A position still open at the close gets the state OVERNIGHT, owner engine 8. A broker stop that stays valid until cancelled is
placed. No stop works outside regular hours; it works again from the next open. Alert; until the lasting stop is confirmed it says "no stop", and the
program in charge keeps trying (CHG-4). The next session starts without entries, and the position is sold at the open with the first confirmed
quote, at the latest 10 seconds after the open. If DAY START is refused or not done one minute before the open, CLOSE ONLY takes charge then; that
needs no switching on by a person. If it takes charge later, the wait of CHG-2 comes first. A person can sell earlier by TAKE OVER. Entries need a person after that.
OUT-11. When an exit is cancelled or rejected, the broker stop counts as gone until the broker shows it, because IBKR may cancel the whole
group. The next attempt joins the old group if the broker still shows the old stop, or while an earlier exit is UNKNOWN. Only when the broker shows
the old stop and every earlier exit as ended does it get a new group with a new stop for what is left.
OUT-12. TAKE OVER: entries are cancelled if the program in charge still reacts, PERSON takes charge by CHG-1, also from CLOSE ONLY, and the person is told when
the program has ended. The broker stops stay until the close. From then on the person is responsible, also for the time after the close. An alert
repeats every 5 minutes as a reminder. HAND BACK, at the trading computer, gives charge to PLATFORM (RESTART) or to CLOSE ONLY, as the person chooses; on a
day named in CHG-6 only to CLOSE ONLY. If no session has
begun that day: until one minute before the open HAND BACK gives charge to PLATFORM and DAY START follows; later it gives charge to CLOSE ONLY.
OUT-13. Broker stops and cancels may be sent in every level and during a halt, whenever the link is up. If the broker refuses, again every 30
seconds; OUT-5 applies as soon as an exit is possible.

## 19. Market rules (facts B5, use B4; proof: made-up days)

MKT-1. Engine 1 holds the facts, engine 8 applies them to entries. No market rule blocks an exit; a halt makes it wait.
MKT-2. Halts have two sources: the Massive channel (Nasdaq-listed stocks only) and the broker's Halted tick for every symbol held or
tradable. Either starts a halt by a message of change. The halt ends when a source that had reported it reports the end, or with a regular trade later
than its start. A source that is down, or that is on a feed that is LATE, does not count. If neither can answer, the stock does not count as halted for
exits.
MKT-3. During a halt no exit is sent and working exits are not cancelled. The target stays. When the halt is over the exit goes at the first
confirmed quote, at the latest 10 seconds after the end of the halt. Entries wait a set time. The broker stop stays in place (OUT-13).
MKT-4. No entry close to a price band.
MKT-5. The previous official close is a saved input. The short-sale restriction is worked out from it, carried to the next day and
compared with the broker. It stops only short entries.
MKT-6. The day-trading counter is information only, unless IBKR confirms that the old rule still applies to the account.
MKT-7. Symbols with earnings, a split or a new listing that day are not traded in the first live stage. The list is a dated input checked at
start.
MKT-8. Rules and rates carry dates, so a backtest uses those of its day.
MKT-9. Short selling comes later and needs: a fresh answer that shares can be borrowed, and no answer means no; immediate-or-cancel orders; no
short entry under the restriction; borrow fee booked per day; forced buy-backs booked under UNASSIGNED.

## 20. Numbers (one file; every value has a source and date; ASSUMED until measured; a number without a source is refused at build)

E, D and L are set by the operator before TEST or before PAPER, whichever comes first. D is not above L, L not above E.

| Limit | Value |
|---|---|
| loss today, first / second step; since live started | D/2 / D; L |
| dollars per position and per entry order | R / 0.20, so at most 5 x D (LIM-11) |
| dollars in all positions | R / 0.07, so at most 14.3 x D, never above E (LIM-11) |
| shares per entry order | dollars per order divided by the price, never above 0.1% of the 20-day average daily volume |
| open positions | 3 |
| entry price cap (paper) | larger of 1 cent and 5 bps above the ask at decision |
| hard price check on entries | 2% from the last valid mid |
| entry size | not above the displayed size, nor 0.1% of the 20-day average daily volume |
| entry orders (paper) | 4 a minute per symbol, 10 for the account; 100 a day |
| rejects in a row | 3 |
| exit attempts (paper) | 2 seconds apart; alert after 3 |
| exit not filled: ask and alert / cancel and try again | after 10 seconds / after 60 seconds |
| no DAY START: CLOSE ONLY takes charge | 1 minute before the open |
| times of open and close known to the watchdog | the next 10 trading days |
| trade loss limit | at most 3% |
| safety stop / broker stop | 1.5 x / 2 x the trade loss limit |
| UNASSIGNED: safety stop / broker stop | 2% / 3% from the price at which it was found |
| broker stop not confirmed | alert after 5 seconds; position closed after 30 |
| clock signal | every 1 second |
| order or cancel without answer (paper) | UNKNOWN after 5 seconds |
| match not finished: exits on the broker position | after 30 seconds |
| feed LATE (paper) | delivery above 2 seconds at two clock signals in a row; CLOSE ALL after 30 seconds |
| processing | above 2 seconds: no entries; for 30 seconds: CLOSE ALL |
| feed DOWN (paper) / grace time | 5 seconds / 30 seconds |
| symbol QUIET and blind limit | 60 seconds |
| symbol SUSPECT | 3 unreadable messages in 10 seconds |
| suspicious quote | DAT-12 |
| broker link check (paper) | every 10 seconds, answer within 5 |
| match | every 5 minutes; second check after 5 seconds |
| computer clock error | 250 milliseconds; time server at least every 10 minutes |
| no entries | first 5 minutes, last 30 minutes, 5 minutes after a halt, within 1% of a price band |
| engine's cutoff / safety flatten | 20 / 15 minutes before the close |
| watchdog (paper) / outside monitor | restart after 30 seconds / calls after 2 minutes |
| unconfirmed alert | every minute; 5 minutes: no entries; 15 minutes: close all |
| person reachable | within 5 minutes |
| crashes in a day | 3 |
| age of a wish to open | 5 seconds |
| earlier exit still working: ask again | every 5 seconds |
| order without a trace after an outage; every new one in charge | wait 30 seconds with a good link |
| second check of a difference may be put off | 30 seconds at most |
| feed LIVE again | after 10 good seconds |
| two clock sources agree | within 5 seconds |
| exit after a halt or at the open | at the latest after 10 seconds |
| CLOSE ONLY | 10 attempts 2 seconds apart, then every 30 seconds |
| broker stop refused | again every 30 seconds |
| command to the platform not confirmed | restart after 10 seconds |
| feature not ready | alert after 30 minutes |
| free disk | 20 GB at start; 5 GB; reserve 1 GB |
| billed fee differs from estimate | alert above the larger of 5 cents and 10% per order |
| real cost above plan | 1.5 x, over at least 20 fills |
| slowest 1% of the last 100 decisions above 3 milliseconds | alert only |
| simulator delays: data, order, cancel, report | 100 milliseconds each |
| share of cancels ahead in BASE | half |
| allowance | 2 bps for passive orders; none for orders that trade at once |

NUM-1. During a session a limit can only be made stricter. A looser value needs a written reason and takes effect the next day at the
earliest, not the day after the second loss step was reached. Replacing an ASSUMED value by a measured one is a normal change and is
recorded. Backtest uses the same file. A changed number is a new version of the test, except as STR-11 says.
NUM-2. The eight values marked (paper) are measured in paper before the first live day. The quote rules of DAT-12, the 30 seconds of LATE,
the 60 seconds of the blind limit and the trade loss limit of 3% are checked on recorded days before paper: how often each would have acted, and
how often the next quotes confirmed it.

## 21. Tests (B0 onwards)

TST-1. Every rule has an id linked to a test, or to the campaign that will bring it. A label that points to no test fails the check.
TST-2. Every safety rule has a deliberately broken version that its test must catch.
TST-3. A test name says what is checked. A test never copies its expected value from the code it tests.
TST-4. Tiers: 1 fast, every change; 2 whole platform with recorded messages, scripted strategies, faults and restarts, own job of 20
minutes, every change to engines 1, 7 to 10, 13 or the kernel; 3 long, nightly or before a campaign's merge; 4 paper, before each stage
(first live step, passive orders, short selling).
TST-5. The restart test kills the real process at random points, at least 300 times without a difference.
TST-6. A campaign proves only what exists at its end. What comes later is put in by the test and is proven again for real where section
17 says.
TST-7. Who is in charge is checked with a small model that goes through every situation it can reach (feelies-handover-model.py). Five properties: never more
sell orders alive than is held; from every situation a normal course leads to zero; a position always has somebody in charge; a platform that could not
trust itself does not run again that day; no night without a stop unless a person is in charge, or the broker can not be reached
and the program in charge keeps trying with an alert. In B6 the same situations run against the real programs.

## 22. Data (B7a; proof: quality record)

RDY-1. The stock list (about 40) is fixed by a written rule before any fetch, from price, volume and spread before the sample starts.
Stocks that disappeared stay in. No stock is chosen by a strategy's result.
RDY-2. Days under the rules valid since 2025-11-03, whole and without gaps inside each part of section 24. The first day of each part only calibrates.
Average volume comes from the daily volumes of the 20 days before; for the first 20 days from 2026-11-02 it comes from the last 20 open days before
the closed window. A long-only strategy needs about 293 TEST days (if entries on one day correlate 0.05), so about 353 with DESIGN.
RDY-3. A dated table of units, lot sizes, tick sizes and fees. A day outside it is refused. Sizes are stored in shares. A check compares
typical sizes before and after every rule change.
RDY-4. Splits, dividends and symbol changes come from a source. An empty list refuses the run.
RDY-5. Every stock-day has a quality record: gaps, crossed quotes, halts, count against the exchange's volume. Limits are fixed beforehand; a
failing day is left out with its reason for all strategies alike.
RDY-6. Raw data is kept as received with checksums on a second disk; processed data is in a format that is quick to read, with a checksum.
Every fetch needs the operator's authorisation; a missing day is an error, never downloaded by itself. The window 2026-07-23 to 2026-10-30 is not
fetched and not read before FINAL is opened; the loader refuses it (second code change of B0). Days recorded live are kept and compared with history.

## 23. Runs (B7b)

RUN-1. One run is one day with all stocks and one strategy version. Results over several days are worked out afterwards, in order.
RUN-2. Target: 300 days and 40 stocks in one night (12 hours), 8 at a time, below 24 GB together. Measure first, then improve; results stay
identical.
RUN-3. At least 100 GB free before the fetch. An interrupted run continues.
RUN-4. The busiest recorded minute at 10 times its speed is handled with processing below 2 seconds.
RUN-5. A run saves: features at each decision, forecast, reason for every refusal, quotes at decision and arrival, mid at fixed times
after, versions of code, data and settings.

## 24. Judging a strategy (B7c; not before B4 is closed)

| Set | Days | Use |
|---|---|---|
| DESIGN | 2025-11-03 to 2026-01-29 for all stocks; everything of the 8 old stocks up to 2026-07-22 | free, but strategy design only after B3 |
| TEST (two parts) | 2026-01-30 to 2026-07-22 for the new stocks; from 2026-11-02 for all | read once per version; every reading counts |
| FINAL | 2026-07-23 to 2026-10-30, all stocks | opened once, for a version that passed TEST, by the operator |

STR-1. Before TEST a sheet is committed: mechanism, who is on the other side, measured quantity, rule, settings, stocks, D and the position
size that follows, smallest edge worth having, what would prove it wrong.
STR-2. Main measure: net result per trade in bps after billed fees and allowances, with the engine's exits, one number per day, tested over
days.
STR-3. TEST is read only when there are enough days to see the smallest edge with 80% power, worked out from DESIGN.
STR-4. Passes TEST when all hold: lower end of the one-sided interval above zero at level 5% / (k (k + 1)) for the k-th version; average above
zero with 1.5 x costs and with 2 x delay; for passive orders under all three fill settings; average over ten shifts of the decision
times (1 to 10 seconds) above zero and at least 8 of 10; no day and no stock above a quarter of the total.
STR-5. Verdict on every trade the strategy asks for at the planned size, without any account limit of section 16. Then
the same days with all account limits, which must also be above zero. This and LIM-8 are the only places where a limit is left out.
STR-6. A strategy for the first live step is tested long only.
STR-7. FINAL: average above zero after costs and inside the interval of TEST. A failed FINAL ends the idea. No repair after TEST; a
changed strategy is a new version.
STR-8. Results stay hidden until all runs of a list are complete and checked.
STR-9. Cross-validation only when settings are fitted, with a new fit in each split.
STR-10. Shown with every result: calm and stormy days, tight and wide spreads, and the note that old and new stocks share market days. If only
one group is positive, the strategy is limited to it and counts as a new version.
STR-11. If D changes after TEST, the same trades are worked out again with the new costs and limits and must still pass. That is not a new
version.
STR-12. The exits are judged with the strategy: one verdict. The same strategy with a plain time exit (and the same safety stops) is shown beside it. If
the time exit is clearly better, that is, the interval of the difference lies above zero, the strategy does not go live.

## 25. Paper and live

PAP-1. PAPER refuses to start until B6 is closed (first code change of B0).
PAP-2. Paper proves operation, not profit: the paper test list, then 300 orders of scripted strategies over at least 10 sessions without a
mismatch. A mismatch, or a change to orders, ledger, position engine, safety or kernel, starts the count again.
PAP-3. Before PAPER: E, D, L; the separate computer; second user name; alert channels; outside monitor; an employer's rules if its
equipment is used.
PAP-4. Before LIVE: PAPER done; the eight values of NUM-2 measured; a strategy that passed TEST and FINAL; IBKR's answer on the day-trading
rule; the procedure practised; one confirmed test alert.
PAP-5. The first live period measures costs and fills. It ends at L or after a number of trades fixed beforehand.
PAP-6. Paper test list: order of messages for fills, cancels, rejects; immediate-or-cancel orders; commission reports and sub-cent fills;
codes 1100 to 1102 and an order during an outage with resubmission on and off; match after a forced disconnect and a kill; time to
first answer; normal close of the feed; the order group with a broker stop; changing an order in place; the Halted tick; an order sent
to a halted stock; a stop that stays valid until cancelled; how fast position reports arrive; the procedure by hand; a killed process
and a pulled cable.

## 26. Build order

| Step | Content | Must hold at its end |
|---|---|---|
| B0 | groundwork; PAPER and the closed window blocked in code | every rule has an id and a test or a campaign; the 206 findings of the review and the 48 older ones placed |
| B1 | records, ledger, log, clock signal, calendar | ledger rebuilt from its entries equals the running one; one ledger |
| B2 | orders, simulator | venue cases 1 to 20 on the simulator; one place chooses, one sends |
| B3 | position engine, safety stop, end-of-day flatten | switch-on gate passed; two exit owners |
| B4 | limits, ladder, rest of the kernel cut | every limit and event of section 17 simulated; kernel decides nothing |
| B5 | feed, broker, broker stop | cases 1 to 24 on both venues, the adapter with recorded messages; events marked B5 real |
| B6 | session, restart, watchdog, alerts, CLOSE ONLY | 300 kills; every start check forced to fail; replay equal; events marked B6 real; TST-7 against the real programs |
| B7 | a data after B1; b runs after B2; c verdict after B3 and B4 | sections 22 to 24 |

BLD-1. Before B5 a small separate tool records real messages in the named paper account and one session of market data. No platform code, no
strategy. The operator runs it. It also tests what we assume of IBKR (section 28).
BLD-5. The first step of B4 reads the code for loading and promoting strategies, the first step of B7 the code for features and research, because the
review covered them only in part.
BLD-2. A gap is closed by a test that fails first, then the change, then the test passes; its entry gets the commit and the test id. New
findings join the list with a campaign and are not fixed on the way. A campaign ends only when its list is empty, or the operator moves an
entry with a written reason. A safety gap cannot move past PAPER.
BLD-3. Pinned results may move in B1 to B5, each time as a declared break that is predicted first. B6 may not move them.
BLD-4. The data work runs beside the engine work, one merge at a time, no file changed by both at once.

## 27. Release and change

REL-1. main changes after each campaign by a merge done by the operator: full check run, all review threads answered, tiers 1 to 3 green as
far as they exist. PAPER and LIVE run only from a tagged version on main. Going back means running the tag before, not during a session
with an open position.
REL-2. A contract changes only by a decision of the operator with a reason, the rules touched and a new version. A strategy's result is
never the reason. Numbers follow NUM-1 instead. A step that cannot be built as written stops and reports.
REL-3. Where this book differs from an older design sheet, this book wins. Earlier decisions that change:

| Decision | Change |
|---|---|
| D-17, evaluation.md 4 | the engine is switched on by scripted tests; exits are judged with each strategy (STR-12) |
| D-78 | prices in 1/10,000 dollar |
| D-106, D-217 | the engine no longer retries |
| A-02 | the engine may run in paper and live after B6 |
| one update per quote | the clock is a second input |
| RT.KILL_SWITCH "holds its book" | CLOSE ALL closes positions; only TAKE OVER leaves them to a person |
| D-309 item 6 | 250 days is too few |
| D-308, D-309 item 3 | the missing signals of sig_inventory_revert_v1 have a second possible cause: two of its features can practically never become ready |
| promotion thresholds in the code | replaced by section 24 |
| G40 "no god orchestrator" | reopened, measured by ownership |
| pinned reference results | move by declared breaks |
| the day's peak equity; safety before strategy requests | no longer used: limits count from the start of the day; all exits have one urgency |

## 28. What we assume of IBKR (tested in the recording before B5, then in paper)

| Assumed | If wrong |
|---|---|
| orders in one group never fill more than the position together, also with a partial exit | the broker stop is reopened as a design question |
| cancelling or rejecting one order of a group cancels the others | nothing: OUT-11 covers both |
| after 30 seconds with a good link the broker shows every order that can still fill | a longer wait in CHG-2 and ORD-11 |
| a broker stop can be changed in place | it is cancelled and placed anew |
| immediate-or-cancel behaves as named | another way to limit an entry's price |
| with resubmission off an order from an outage does not trade later | ORD-11 already covers it |
| the broker holds or rejects a market order in a halted stock | exits with no halt source must wait for a person |
| the Halted tick arrives without extra cost | another second halt source |
| position reports arrive within about a second | the page for closing by hand stays the only protection against a double sale |

## 29. Still open

E, D and L; the separate computer; alert channels and outside monitor; how commands reach the watchdog from a phone; stock rule; smallest edge worth
having; interval method; how market conditions map to slippage; which groups of orders to measure live; time to force records to disk;
download time and disk use; all ASSUMED values. None of these may change how parts connect.
