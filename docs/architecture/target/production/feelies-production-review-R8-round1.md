# Feelies production review: R8, proof-review round 1

Date 2026-12-24. Reviewed: the book, version 1.0 (claude/feelies-production-book.md). Four reviewers, separate from each other,
instructions word for word in claude/feelies-production-review-R8-instructions.md.

## Result
Version 1.0 does not pass. It is not ready to be built from.

| Reviewer | Points |
|---|---|
| Completeness (comp) | 32 |
| Contradiction (contra) | 40 |
| Bad days (days) | 28 |
| Code | 57 |
| Total | 157 |

- The 100 points on the design are 64 different problems: 35 SAFETY, 26 on how parts connect, 3 wording. 23 were found by
  more than one reviewer. Claude checked each against the text of the book and of R1 to R7 and found none plainly
  wrong. Claude is the author, so this is not an independent check.
- Of 22 bad days, 6 end safely, 7 do not, 9 are unclear.
- The 57 points on the code: 44 were on the list of 174, 13 are new (12 SAFETY). The list grows to 187 findings, 67 of them SAFETY.
- About one in four findings of a fresh reader was new to us. So more are likely to be missing. The code reviewer did not
  fully cover portfolio construction, promotion, research, single sensors and most tests.
- Test of the reviewers: Claude knew three problems beforehand (P-1 to P-3) and did not tell them. P-1 and P-3 were found; P-2
  only in part.
- Two kinds of cause. Some rules were lost when Claude wrote the book (for example comp-2, comp-6, comp-9, comp-11, comp-26). The others are in
  the approved contracts themselves.
- Correction: F-R2-29 said that the simulator fills the end-of-day flatten from quotes after the close. With the default
  setting it never fires in backtest (F-R8-4).

"Reported as" gives the reviewer and the number in that report.
"Connection" = changes how parts connect.

## The design: 64 problems in six groups

### A. Exits that the platform itself blocks

| # | Weight | Problem | Reported as |
|---|---|---|---|
| A1 | SAFETY | A normal late entry fill during CLOSE ALL counts as "position grows" and triggers FREEZE, which forbids the exit | contra-1, days-2 |
| A2 | SAFETY | FREEZE has no end, overrules CLOSE ALL and the flatten, and leaves working entries alive | days-19, contra-16 |
| A3 | SAFETY | After a reconnect exits wait until everything agrees, account values included; no tolerance, no time limit | days-3, contra-4, comp-20 |
| A4 | SAFETY | A halt can not be seen to end while the feed is down; HALTED says wait, DOWN says close | days-4, contra-5 |
| A5 | SAFETY | The hard cap per order also refuses exits; a grown position is above it | contra-14 |
| A6 | SAFETY | Cancel first or exit first: two rules disagree when an entry is working | contra-15 |
| A7 | SAFETY | After a restart exits wait for a first quote, although deadlines and the feed rule must not | days-22, contra-21 |
| A8 | SAFETY | A working exit whose cancel is never carried out blocks the new exit without limit | comp-7 |
| A9 | SAFETY | Order time limits have no numbers | comp-8 |
| A10 | connection | The urgency EXIT has no user any more | comp-21, contra-31 |
| A11 | connection | A halted stock is also quiet; the blind limit may turn a halt into a forced sale | contra-29 |

### B. Selling twice, and the stop at the broker

| # | Weight | Problem | Reported as |
|---|---|---|---|
| B1 | SAFETY | A stop at the broker that is UNKNOWN blocks every other exit | days-5, contra-3 |
| B2 | SAFETY | The second check for differences may never count, because the stop is always a working order | days-9, contra-2 |
| B3 | SAFETY | The stop fills, our exit is cancelled by the group, the fill message is late: a new exit goes out | days-8 |
| B4 | SAFETY | Closing by hand while the platform is alive: both sell; the books never join the two entries | days-6, contra-9 |
| B5 | SAFETY | A crash between sending and writing SENT reads as "not sent" | days-7 |
| B6 | SAFETY | The rule for an order sent in the last seconds before an outage was lost; ORD-8 does the opposite | comp-2 |
| B7 | SAFETY | The stop at the broker has no owner; no result is given if it is rejected, missing after a restart, or left over (cases 21 to 24) | contra-17, days-10, comp-5 |
| B8 | SAFETY | Assumptions about IBKR and their fallbacks are missing; changing an order in place is not on the paper list | comp-6, comp-10 |
| B9 | connection | The kind of order group is not chosen; a partial exit may remove the stop | days-25 |
| B10 | connection | An exit fill cancelled later by the exchange brings the position back without an exit | days-26 |
| B11 | connection | The simulator has no stop order, so the cases for it can not run there | contra-32 |
| B12 | wording | Entries stop at once or after 5 seconds while the stop is unconfirmed | comp-28 |

### C. Positions that nobody looks after

| # | Weight | Problem | Reported as |
|---|---|---|---|
| C1 | SAFETY | A position still open after the close: no rule for the night and the next morning, and the stop at the broker has expired | days-1, contra-12 |
| C2 | SAFETY | SES-7, CLOSE ONLY and the procedure by hand cancel the protection before the position is closed | days-20 |
| C3 | SAFETY | CLOSE ONLY after a FREEZE starts sending again; it ignores log, gateway and hard caps | contra-10 |
| C4 | SAFETY | UNASSIGNED positions have a safety stop without a distance | days-11, contra-8, comp-1 |
| C5 | SAFETY | An alert that nobody answers changes nothing | days-18 |
| C6 | SAFETY | Flatten 5 minutes before the close plus 5 minutes until a person: too late by seconds | contra-11 |
| C7 | connection | Commands to lift a level, allow entries, confirm books or close one position are missing | days-27 |

### D. Restart, log, disk, clock

| # | Weight | Problem | Reported as |
|---|---|---|---|
| D1 | SAFETY | A restart with positions open meets start checks that need a person | days-21, comp-3, contra-6 |
| D2 | SAFETY | A damaged log both refuses the start and does not | days-12, comp-4, contra-7 |
| D3 | SAFETY | Full disk: no rule; write first then blocks every exit | days-13 |
| D4 | SAFETY | A wrong clock stops entries only, but every exit time depends on it | days-14 |
| D5 | SAFETY | The main loop must never end, and must end on purpose for an error in the ledger | days-28, contra-13 |
| D6 | connection | The log lacks version, dated inputs and the last second of market data, so a replay can not always agree | comp-23, contra-37 |
| D7 | connection | Loss since live started has no saved starting point | contra-36 |
| D8 | connection | Adjustments break the rules that count only fills | contra-30 |

### E. Data quality and the stop ladder

| # | Weight | Problem | Reported as |
|---|---|---|---|
| E1 | SAFETY | "Valid quote" is not defined; one bad quote can sell a position or end the day; the first quote after a halt is acted on | days-15, days-16 |
| E2 | SAFETY | A feed that is late but not silent never escalates; the same for one unreadable symbol | days-17, contra-22 |
| E3 | SAFETY | A silent heartbeat no longer means that the feed is down | comp-11 |
| E4 | SAFETY | Bad data: section 9 closes the position, sections 12 and 17 keep it | comp-12, contra-19 |
| E5 | SAFETY | Strategy error or high costs: NO ENTRIES, yet "its position is closed"; no owner | comp-13, contra-20 |
| E6 | SAFETY | Halts and bad data need a person to lift the block, or not | contra-18, days-23, comp-15 |
| E7 | connection | The regular match stops entries in one place and not in the other | contra-23, days-24, comp-14 |
| E8 | connection | End of day is a CLOSE ALL that a person must lift every morning | contra-24 |
| E9 | connection | The event table is incomplete; "emergency stop" is not defined | contra-25 |
| E10 | connection | Slow processing: alert only, or no entries | contra-26, comp-16 |
| E11 | connection | The order rate of one symbol stops the whole account | contra-27 |
| E12 | connection | Quote age: a quiet stock looks like a late feed; entries would stop after 2 seconds without a new quote | contra-28 |
| E13 | connection | The short-sale block also stops long entries | comp-17 |
| E14 | connection | The safety stop is independent of the engine, yet its width comes from the engine | comp-19 |
| E15 | connection | The engine may read only fills, prices and time, yet must react to signals | comp-18 |

### F. Build order, data, strategy test, wording

| # | Weight | Problem | Reported as |
|---|---|---|---|
| F1 | connection | B3 and B4 must prove things that B4, B5 and B6 bring | contra-33 |
| F2 | connection | Pinned results will also move in B5 on ordinary days | contra-38 |
| F3 | SAFETY | "Measured in paper before the first live day" was lost for eight numbers | comp-9 |
| F4 | connection | Values are missing: shares per order, simulator delays, cancel share, allowances | comp-27 |
| F5 | connection | 250 consecutive days can not be had around the closed window; long only needs more | comp-24, contra-34 |
| F6 | connection | The strategy test needs D before D has to exist | contra-35 |
| F7 | connection | Two different bars for whether the exits help | comp-25 |
| F8 | connection | The rule about results by market group was lost | comp-26 |
| F9 | connection | "At once or not at all" reads like all or nothing; the simulator lets such orders rest | comp-22 |
| F10 | wording | Gates of campaigns and releases, changed decisions, rule for numbers, small sentences lost in the book | comp-29, comp-30, comp-31, comp-32 |
| F11 | wording | Smaller texts that can not both hold; words with two meanings | contra-39, contra-40 |

## Code: what is new

57 findings: 44 are on the list of 174 already, 13 are new. Each new one was opened in the code by Claude; effects
are INFERRED unless stated.

| Id | SAFETY | Campaign | Where | What |
|---|---|---|---|---|
| F-R8-1 | yes | B5 | broker/ib/router.py 68 | IBKR status Inactive is treated as final and the order is forgotten. Code VERIFIED; that such an order can come back is general knowledge |
| F-R8-2 | yes | B3 | risk/stop_exit.py 243; ingestion/massive_normalizer.py 428 | The platform stop uses the raw middle price without a quality check. A quote with bid 0 is let in, so it can fire the stop. Marks do have the check |
| F-R8-3 | yes | B4 | kernel/orchestrator.py 1325 | Entry size uses the same raw middle price. A bid of 0 gives half the price, so about twice the shares |
| F-R8-4 | yes | B3 | harness/backtest_prep.py _in_rth; core/trading_session.py 128, 150 | With the default of 0 seconds the end-of-day flatten can never fire in backtest: data from 16:00 on is removed first. Corrects F-R2-29, which said the simulator fills it after the close |
| F-R8-5 | yes | B2 | kernel/orchestrator.py 1616 | A passive reduction that is REJECTED gets no market order in its place; only cancelled and expired ones do |
| F-R8-6 | yes | B1 | storage/submitted_order_journal.py 140; kernel/orchestrator.py 1555 | If the journal can not be written (full disk), the exit is marked rejected and not sent |
| F-R8-7 | yes | B4 | kernel/orchestrator.py 5906 | A loss-limit breach found while a stop order is checked is not acted on for the other positions |
| F-R8-8 | yes | B6 | scripts/run_paper_soak.py 60 | The soak script ends the platform with a terminate signal, which is not handled: no closing, no cancelling |
| F-R8-9 | yes | B4 | core/order_admission.py 164 | There is no long-only setting; the first live step requires one |
| F-R8-10 | yes | B5 | ingestion/massive_normalizer.py 820 | A quote older than the last one is accepted and becomes the current price; only exact repeats are dropped |
| F-R8-11 | yes | B5 | kernel/orchestrator.py 1130, 5388 | A halt cancels all working orders of the symbol, exits included |
| F-R8-12 | yes | B6 | scripts/run_paper.py 223; kernel/orchestrator.py 3811 | Ctrl+C resets the platform's state inside a signal handler, possibly in the middle of handling a quote or order |
| F-R8-13 | no | B2 | core/platform_config.py 1280; bootstrap.py 571; core/position_manager.py 299, 317 | Settings that fail quietly: a misspelled key only warns; volatility sizing has no data; the cost gate doubles the stated edge on one path and not on reversals |

Already known (number in the report: our finding): 1: F-R1-10; 2: F-R1-10; 3: F-R2-3; 4: F-R1-32; 5: F-R2-4; 7: F-R2-8; 8: F-R2-6; 9: F-R1-11, F-R4-10; 10: F-R4-11, F-R4-12; 11: F-R1-29, F-R2-34; 12: F-R1-8; 13: F-R1-28; 16: F-R1-33; 17: F-R2-29; 19: F-R4-22; 20: F-R1-30; 21: F-R1-25; 23: F-R2-28; 24: F-R3-1, F-R3-2; 25: F-R3-3; 26: F-R3-6; 27: F-R2-32; 29: F-R1-38, F-R5-7; 30: F-R1-26, F-R5-21; 31: F-R4-1, F-R4-7; 32: F-R1-22; 34: F-R1-23; 35: F-R1-21; 36: F-R4-25; 37: F-R1-38; 39: F-R5-1 to F-R5-3, F-R1-27; 40: F-R3-19, F-R1-41; 41: F-R1-12; 43: F-R1-33, F-R4-4; 44: F-R4-3; 45: F-R4-5; 47: F-R4-6; 49: F-R1-35; 51: F-R1-35; 52: F-R2-7, F-R1-39, F-R4-19; 53: F-R1-15, F-R3-16 to F-R3-18; 54: F-R2-9 to F-R2-11; 55: F-R1-37, F-R2-17 to F-R2-26; 57: F-R1-7, F-R5-8.

## Repair plan (APPROVED 2026-12-24)
One group per turn, A to F. The operator decides; then the book becomes version 1.1. Rules lost in the book are put back without a
new decision, because they were approved. Then round 2 reads what changed and what it touches, and a second code reader
covers what the first did not.

## Repair A: exits that the platform itself blocks (APPROVED 2026-12-24, option A)

One principle: an exit that makes a position smaller may always be sent. Only four things may hold it back: trading in the stock
is halted; the broker link is down; an earlier exit can still fill; FREEZE.

| # | New rule |
|---|---|
| A1 | When one of our own entries fills late, that quantity gets closed, as ORD-7 says. FREEZE is triggered only by quantity that no order of ours explains, after the second check, or by an order that no engine asked for |
| A2 | FREEZE cancels working entries and sends nothing else. The stop at the broker stays. The operator's CLOSE ALL ends a FREEZE. What happens if nobody answers: see the decision |
| A3 | The match needs fills, orders and positions to agree. A difference in account values only alerts. It works per symbol: exits on a symbol are free as soon as that symbol agrees. After 30 seconds exits go on the broker's quantity, never more than it. If the broker does not answer, the link is DOWN |
| A4 | A halt source that is down does not count. If neither source can answer, the exit is sent; the broker holds or rejects it if the stock is still halted (ASSUMED, on the paper list) |
| A5 | Caps on dollars and shares per order apply to entries. For an exit the only cap is the position |
| A6 | The exit goes at once and the entry is cancelled at the same moment. Only another exit that can still fill must end first |
| A7 | After a restart, exits because of time, CLOSE ALL or a missing feed need no quote. Exits because of price need a valid one |
| A8 | If the broker says that the earlier exit is still working, it stays the exit for that position: alert, and ask again every 5 seconds. A resting exit is changed in place |
| A9 | Entries: at once, the rest is dropped by the broker. Exits: valid until the close; if not filled after 10 seconds the platform asks the broker and alerts (10 seconds ASSUMED) |
| A10 | Two urgencies: ENTER and MUST EXIT. EXIT goes; it may come back with passive orders |
| A11 | The blind limit does not run during a halt. The deadline does |

### A FREEZE that nobody answers (option A chosen by the operator, 2026-12-24)
FREEZE is for the case where sending orders is itself the danger. The stop at the broker protects the position during the day, but
it ends at the close.
- Option A: if nobody has answered by 15 minutes before the close, the watchdog restarts the platform in CLOSE ONLY. That
  start runs without strategies and position engine, sends one closing order per position, and never more than the
  broker shows.
- Option B: FREEZE stays until a person acts, also over the close.

## Repair B: selling twice, and the stop at the broker (APPROVED 2026-12-24, option A)

IBKR documentation, read 2026-12-24 (order groups; position updates; list of API functions; order page on groups):
- A group "with block" routes only one of its orders at a time. Type 2 reduces the others when one fills in part.
- The page on one-cancels-all orders says that cancelling one order of a group cancels the others as well. So a failed exit can take the
  stop with it. Version 1.0 did not know this.
- The broker reports every change of a position by itself after one request.
- An API client can not cancel a single order of another client or of a person; it can only cancel all orders.
What IBKR does in rare cases is not described. It is ASSUMED until the recording before B5.

One principle: the first exit goes at once. Every further attempt goes only after the broker has confirmed what we hold, and never
for more than that.

| # | New rule |
|---|---|
| B1 | The stop at the broker is a protection, not an exit in the sense of ORD-7 and ORD-8. Its state never holds back an exit. An exit always joins the group of the stop |
| B2 | "Order in progress" means an order that is sent, being cancelled, or due to trade at once. A resting stop is not in progress. The second check may be put off by 30 seconds at most; then the difference counts |
| B3 | After an exit that ended without closing everything, the platform asks for the fills of the exit and of the stop, and for the position. Only when they add up does a new attempt go out, for what is left. No answer after 5 seconds: UNKNOWN; repair A3 applies |
| B4 | The page for closing by hand starts with FREEZE, or with switching the platform off if it does not react. As a second net, the platform follows the broker's position reports. A change that no fill of ours explains stops entries at once, and an exit on that symbol first needs the broker's confirmed quantity. Fills by hand are booked to the strategy that holds the symbol, up to its quantity, reason CLOSED BY HAND; only the rest goes to UNASSIGNED. This changes OUT-7 |
| B5 | After a restart an order in state RECORDED counts as UNKNOWN |
| B6 | An order sent in the last 10 seconds before the link was lost, and of which the broker shows nothing, may still trade. The platform waits 30 seconds after reconnecting and asks again. A new exit then joins the same group as the lost one, so that only one of them can fill. If the lost order still fills and we become short, LNK-11 buys back |
| B7 | Owner: engine 8 decides price and quantity of the stop, engine 9 plans the order, engine 10 sends it and watches it. After a restart a missing stop is placed as soon as the match is done. Results for cases 21 to 24 below |
| B8 | The list of assumptions about IBKR goes into the book, each with what happens if it is wrong. They are tested in the recording before B5, not first in PAPER: the group with a partial exit, a cancelled exit, a rejected stop, changing a stop in place, an order during an outage |
| B9 | Group type 2, "reduced with block". If an exit is cancelled or rejected, the stop counts as gone until the broker shows it. A new attempt gets a new group with a new stop for what is left |
| B10 | If an exit fill is cancelled later, the quantity that returns is closed at once, reason FILL CANCELLED. After the close repair C applies |
| B11 | The simulator gets a stop order and the group, in B5. Cases 21 to 24 run on both venues |
| B12 | While the stop is not confirmed: no entry on that symbol at once, no entry on the account after 5 seconds |

| Case | Expected |
|---|---|
| 21 the stop fires while the platform is down | the match books the fill; position closed, reason STOP AT BROKER |
| 22 the stop fires while an exit is being sent | together they never fill more than the position; both have a final state |
| 23 the stop is rejected | alert; one new attempt after the broker has answered; then see the decision |
| 24 the stop remains after the position is closed | cancelled at once; no entry on the symbol until the cancel is confirmed |

Still possible after this repair: a person sells by hand without FREEZE, and our exit goes out before the broker's report
arrives. The time is probably a second or less (not measured). The result is a short position, which LNK-11 buys back.

### A position whose stop at the broker is not accepted (option A chosen by the operator, 2026-12-24)
- Option A: 30 seconds after the fill without a confirmed stop, the platform closes that position.
- Option B: it keeps the position under its own safety stop and alerts a person.

## Repair C: positions that nobody looks after (APPROVED 2026-12-24, option A)

IBKR documentation, read 2026-12-24 (support pages on trading outside regular hours; API pages on cancelling and open orders):
- Market and stop orders for US stocks work only from 9:30 to 16:00. Outside these hours only limit and stop-limit orders work.
  So no stop order protects a position during the night; it works again from the open.
- A program can cancel a single order only with the client id that sent it. Otherwise it can only cancel all orders of the account.

One principle: every position has at every moment a named owner, a protection or a stated reason why there is none, and a time at
which it ends.

| # | New rule |
|---|---|
| C1 | A position still open at the close gets the state OVERNIGHT, owner engine 8. A stop at the broker that stays valid until cancelled is placed for it. It works again from the next open. An alert asks for an answer. The session ends with the result OPEN POSITION, never as complete. The next session starts without entries until that position is closed and the books match. What the platform does with it: see the decision. A loss over night counts for the new day and for L |
| C2 | The protection stays until the position is closed. SES-7: entries are cancelled first; the exit joins the group of the stop; a stop is cancelled only when the position is zero. CLOSE ONLY cancels only entries (in the long-only step every buy order is one) and sends each exit into the group of the stop it finds at the broker. If it can not tell the group, it cancels that one stop, waits for the confirmation and sells at once. By hand: FREEZE, cancel buy orders, then stock by stock: cancel the stop, sell |
| C3 | CLOSE ONLY runs with the client id of the platform, and only when the platform is surely ended. It uses the gateway of engine 10 and writes its own small log with its own run number. Its own hard caps: one exit per symbol at a time, never more than the broker shows, 10 attempts per symbol, then a person. The watchdog keeps the mark FREEZE on disk. A third crash during a FREEZE does not start CLOSE ONLY; only a person or the rule "15 minutes before the close" does |
| C4 | A position without a loss limit of the engine (UNASSIGNED) gets fixed distances from the price at which it was found: safety stop 2%, stop at the broker 3% (ASSUMED). An exit policy without a loss limit is refused at build |
| C5 | An alert that needs an answer has steps. After 5 minutes without one: NO ENTRIES for the account. After 15 minutes with a position open: CLOSE ALL. This also holds for an unexplained difference, where so far only a person decides (R4, component 2). For FREEZE repair A2 applies. If the broker does not answer, the platform keeps asking and alerting; nothing else is possible |
| C6 | The end of the day starts earlier: engine 13 closes 20 minutes before the close (so far 10), the safety flatten follows 15 minutes before (so far 5). Entries still end 30 minutes before |
| C7 | Commands: STOP ENTRIES, CLOSE ONE SYMBOL, CLOSE ALL, FREEZE, ALLOW ENTRIES, LIFT A LEVEL, CONFIRM BOOKS, CONFIRM ALERT, SHOW STATUS. All go through the watchdog, which writes them down. Commands that make things stricter, and CONFIRM ALERT, must work from a phone. Commands that allow more work only at the trading computer, by name and with a reason, and are refused while the cause is there. The outside monitor also watches the watchdog |

The times of C6, worked out for a close at 16:00: flatten 15:45:00; no answer from the broker, UNKNOWN and alert 15:45:05; a person
reached by 15:50:05. That leaves almost 10 minutes to close by hand. With the old times it was 5 seconds too late.
Price of C6: trades end earlier, and strategies lose the last 10 minutes. The strategy test uses the same times.

### What happens to a position that is open after the close (option A chosen by the operator, 2026-12-24)
Typical causes: the stock is halted at the close, or the broker can not be reached.
- Option A: keep it and sell at the next open, with the first valid quote. A person can sell earlier by hand.
- Option B: the platform also tries to sell after the close, until 20:00, with a limit order not more than 2% below the last
  valid price. What is left is sold at the next open.

## Repair D: restart, log, disk, clock (APPROVED 2026-12-24, option A)

One principle: when something the platform depends on fails, opening stops at once and closing goes on by the simplest way that
still works.

| # | New rule |
|---|---|
| D1 | Two kinds of start. DAY START: all checks of SES-3. RESTART, when this day's session had begun: only three checks can stop it: another copy is running; the broker shows a different account; the log is damaged (D2). Everything else on the list only keeps entries off. The watchdog always starts the version that ran at the start of the day. An alert is sent, no confirmation is awaited |
| D2 | A broken last line is cut off, as before. Damage elsewhere: see the decision. At a DAY START a damaged log means no start and a person; if the broker shows a position, that person can use CLOSE ONLY |
| D3 | Disk. At start at least 20 GB free. Below 5 GB: alert, NO ENTRIES, and the recording of market data stops. A reserve file of 1 GB is kept for the session log and released when needed. If an exit still can not be written, it is sent all the same: the only exception to LOG-2. The watchdog's file on a second disk gets a short note, an alert goes out, and CLOSE ALL follows. That log then counts as damaged. An entry that can not be written is never sent |
| D4 | Clock. Lengths of time (deadlines, waiting times, blind limit) are measured with the computer's internal counter, which does not jump when the clock is set. For the time of day there are three sources: the computer's clock, the exchange time on the quotes, the broker's time. Error above 250 milliseconds, or no check against the time server for 10 minutes: alert and NO ENTRIES. For closing at the end of the day the source that is furthest ahead counts, if it is confirmed by a second source to within 5 seconds; otherwise the computer's clock as it was at the last good check, carried on by the counter |
| D5 | The main loop never ends because of a limit, bad data or a stop while a position is open. There is one exception: an error in ledger, orders, risk or kernel. If a fill can not be applied, the ledger is first rebuilt once from the log. If that fails, the process ends on purpose and the watchdog restarts it. That counts as a crash. After the close the session may end with the state OVERNIGHT (C1) |
| D6 | The log also holds the version of code and settings, and every dated input of the day with its checksum. Every decision record carries the quote and the values it used, so a replay agrees even if the last second of market data was lost. The watchdog has its own small file for commands, marks and crashes; the kernel copies its content into the log. ARC-9 then reads: a decision uses only what is in the log or in an input named there |
| D7 | A small file for the live period: equity at its start, date, L, result of each day, deposits and withdrawals. Loss since live started = equity at the start, plus deposits, minus withdrawals, minus equity now. No deposits or withdrawals during a session. In backtest this limit is worked out over the days afterwards (RUN-1) |
| D8 | The ledger has entries of five kinds: FILL, CORRECTION, ADJUSTMENT, HOLDING COST, CASH. Rebuild, checks and tests use all of them. A position changes only by the first three. In backtest there is no ADJUSTMENT unless a test puts one in |

20 GB, 5 GB, 1 GB, 10 minutes and 5 seconds are ASSUMED.

### The log is damaged at a restart with positions open (option A chosen by the operator, 2026-12-24)
The platform then no longer knows its deadlines, its reasons, or the day's loss.
- Option A: CLOSE ONLY at once. Everything is closed; no more trading that day.
- Option B: the platform starts without the log. It takes the positions from the broker, books them under UNASSIGNED and keeps them
  under the fixed stops of C4 until a person decides, at the latest until the end of the day.

## Repair E: data quality and the stop ladder (APPROVED 2026-12-24, option A)

One principle: one table says for every event what stops, who is affected and how it ends. Nothing else may say it a second time.

### The complete event table (replaces the one in section 17)

| Event | Level | For | Ends |
|---|---|---|---|
| feed late or down; processing delay above 2 seconds; clock wrong | NO ENTRIES | account | by itself |
| broker link down; match after a lost link | NO ENTRIES | account | by itself, after the match |
| stop at the broker not confirmed | NO ENTRIES | symbol at once, account after 5 seconds | by itself |
| ledger being rebuilt | NO ENTRIES | account | by itself, when it agrees |
| halt; near a price band; no valid quote; cancel or order UNKNOWN | NO ENTRIES | symbol | by itself; after a halt 5 minutes later |
| short-sale restriction | no short entries | symbol | by itself |
| order rate of a symbol | NO ENTRIES | symbol | person |
| order rate of the account; 3 rejects in a row; more filled than ordered; unexplained difference; first loss step; disk below 5 GB; alert unanswered for 5 minutes; after a crash; STOP ENTRIES | NO ENTRIES | account | person |
| costs far above plan | NO ENTRIES | strategy | person |
| error in a strategy's code | CLOSE ALL | strategy | person |
| second loss step; loss since live started; feed late or down longer than the grace time; third crash; damaged log; log can not be written; alert unanswered for 15 minutes; operator | CLOSE ALL | account | person, by the rules of STP-6 |
| end of day | CLOSE ALL | account | by itself, when the broker shows zero |
| quantity that no order of ours explains and that grows; order that no engine asked for; operator | FREEZE | account | person, or A2 |
| slowest 1% of decisions above 3 milliseconds | alert only | | |

### The rules

| # | New rule |
|---|---|
| E1 | A quote is valid when bid and ask are above zero, the bid is below the ask and both sizes are above zero. A valid quote is SUSPICIOUS when its price is more than 3% away from the last valid one of the last 10 seconds, or its spread is above 2% and above 5 times its median of the last 5 minutes. What a suspicious quote may do: see the decision. After a halt the first quote is always suspicious. Entry size, stops, limits and values use only valid quotes |
| E2 | A feed that is LATE for 30 seconds counts as DOWN with its grace time used up: CLOSE ALL. The blind limit counts the time without a valid quote, whatever the reason, except a halt. So a symbol with unreadable messages is closed after 60 seconds |
| E3 | Two heartbeat symbols. If both are silent for 5 seconds, the feed is DOWN, even if other messages arrive |
| E4 | Bad data alone never closes a position. Only the blind limit and the feed rules do. "Bad data" leaves the table in section 9 |
| E5 | Error in a strategy's code: engine 8 closes the position of that strategy. High costs: no new entries, the open position keeps its normal exit, because closing early saves nothing |
| E6 | How each level ends is in the table. RST-2 means only levels that a person ends |
| E7 | The regular match does not stop entries |
| E8 | The end of the day needs no person the next morning |
| E9 | "Emergency stop" goes as a word; it is CLOSE ALL |
| E10 | Slow decisions alert. Entries stop only when a quote waits more than 2 seconds inside the platform |
| E11 | The order rate of one symbol stops that symbol |
| E12 | Three different times. Delivery: from the exchange to us; above 2 seconds at two clock signals in a row the feed is LATE, below it for 10 seconds it is LIVE again. Processing: from arrival to decision. Quiet: time since the last quote; an unchanged quote of a live feed stays valid for entries up to 60 seconds |
| E13 | The short-sale restriction stops only short entries |
| E14 | Engine 8 takes the loss limit from the approved settings file, not from engine 13, and fixes the width of both stops at entry. A strategy whose widest loss limit is above 3% is refused at build, so the stop at the broker is never more than 6% away |
| E15 | Engine 13 also reads signals, the market state and the strategy's safety gate. It never reads order messages |

All new numbers (3%, 10 seconds, 2%, 5 times, 5 minutes, 30 seconds, 60 seconds for entries, 3% loss limit) are ASSUMED and
are checked on recorded days before paper: how often a quote is suspicious, and how often the next ones confirm it.

### May a suspicious quote trigger a stop? (option A chosen by the operator, 2026-12-24)
- Option A: it must be confirmed first: by a second valid quote at that level at least half a second later, or by a trade there.
  After 2 seconds without a better quote it counts as confirmed.
- Option B: it counts at once, like every other quote.

## Repair F: build order, data, strategy test, wording (APPROVED 2026-12-24, option A)

| # | New rule |
|---|---|
| F1 | A campaign proves only what exists at its end. What comes later is put in by the test and is proven again for real: feed, link, match, halts and the stop at the broker in B5; crash, restart, watchdog, commands, disk and clock in B6. B3 covers the exits of engine 13, the safety stop and the end-of-day flatten. The table of rules shows for each trigger "simulated in" and "real in". The recording before B5 also tests the assumptions about IBKR (B8) |
| F2 | Pinned results may move in B1 to B5, each time as a declared break that is predicted before it is measured. B6 may not move them |
| F3 | Eight values must be measured in paper before the first live day: entry price cap, entry orders per minute, gap between exit attempts, time until UNKNOWN, feed LATE, feed DOWN, broker link check, watchdog |
| F4 | Missing values, all ASSUMED. Shares per order: dollars per order divided by the price, never above 0.1% of the 20-day average volume (entries only, A5). Simulator delays: 100 milliseconds each for data, order, cancel and report. Share of cancels ahead of us in BASE: half. Allowance: 2 bps for passive orders, none for orders that trade at once, because their spread and impact are in the price and the test uses 1.5 x costs |
| F5 | Days. DESIGN has 60 days; the first, 2025-11-03, only calibrates. TEST needs about 293 days for a long-only strategy (component 1 of R7), so about 353 without FINAL. "No gaps" holds inside each set. The closed window is not fetched before FINAL is opened. Average volume comes from daily volumes of the 20 days before. Target for one pass: 300 days in one night |
| F6 | The sheet that is committed before TEST names D and the position size that follows. So D is needed before TEST or before PAPER, whichever comes first. If D changes later, the same trades are worked out again with the new costs and limits and must still pass. That is not a new version |
| F7 | One verdict, option A below |
| F8 | Back in the book: results are also shown for calm and stormy days and for tight and wide spreads. If only one group is positive, the strategy is limited to it and counts as a new version |
| F9 | The order type for entries has its name: immediate-or-cancel. What trades at once is kept, the rest is dropped, also in the simulator. Only orders that are meant to rest can rest |
| F10 | Back in the book: the rules for ending a campaign and for a merge to main; tier 4 before each stage; no strategy design before B3; the change rule for numbers; the nine scripted strategies; the earlier decisions that change and where the older sheets stand; the small sentences of comp-32; a list of what is still open |
| F11 | Wording. "Position" always says whose: strategy, symbol or broker. Loss limit of a trade (engine 13) and loss limit of the account (engine 8) are two terms. Dollars in all positions: D / 0.07 exactly. A mode may set smaller limits; everything else is the same. Resubmission may be on only during the recording and the paper test for it. A price finer than 1/10,000 dollar is kept as reported beside the rounded one, and the cash of the fill is taken from the broker's amount |

### How the exits of the engine are judged (option A chosen by the operator, 2026-12-24)
R3 says that every strategy must beat the same strategy with a plain time exit, by fixed thresholds, before it trades live. R6 lets a
strategy pass if nobody claims that the exits help.
- Option A: one verdict. The strategy with its exits must pass TEST. The comparison with a plain time exit is shown beside it. If
  the time exit is clearly better (the interval of the difference lies above zero), the strategy does not go live.
- Option B: two verdicts. The strategy must pass TEST, and its exits must also be clearly better than a plain time exit.

## Round 2 (APPROVED 2026-12-24)
1. Claude writes the book, version 1.1, with repairs A to F.
2. Four new reviewers, as in round 1, separate and without knowledge of round 1:
   completeness (are all approved repairs in the book, and nothing else changed); contradiction; bad days (the 22 cases of round 1
   and new ones); code (first the parts that the first reader did not cover, then the most dangerous paths again).
3. Sorting and repair as before. The review is finished when no new SAFETY or connection problem is found.
