# Feelies production review: R8, proof-review round 2

Date 2026-12-24. Reviewed: the book, version 1.1 (claude/feelies-production-book.md). Four new reviewers, separate from each other, without
knowledge of round 1 (completeness excepted, which read the approved repairs). Instructions word for word:
claude/feelies-production-review-R8-instructions-round2.md.

## Result
Version 1.1 does not pass either, but it is much closer.

| | Round 1 | Round 2 |
|---|---|---|
| Points on the design | 100 | 75 |
| Different problems | 64 | 36 |
| of them SAFETY | 35 | 10 |
| Code: findings already on our list | 44 of 57 | 39 of 58 |
| Code: new | 13 (12 SAFETY) | 19 (7 SAFETY) |

- Every approved repair is in version 1.1. Some of the 10 SAFETY problems come from the repairs themselves, where two of them meet.
- Code, dangerous paths (orders, positions, stops, session, feed, broker): 28 of 32 findings were known. The list is nearly complete there.
  Code, parts read for the first time (features, strategy loading, research): 11 of 26 were known. More is to be expected there.
- The list grows to 206 findings, 74 of them SAFETY. Each new one was opened in the code by Claude; effects are INFERRED.
- The reviewers and Claude are similar models and can share blind spots.

## The question of the method: is the design itself the problem?
The method says that the operator decides this when a third round is needed. Claude's view: the design holds, with one weak spot. 5 of
the 10 SAFETY problems (G1 to G5) sit in the special states FREEZE, closing by hand and CLOSE ONLY. FREEZE is the state that collides
with most rules, because it is the only one that forbids an exit, against principle 1.

## The decision: does FREEZE stay? (option A approved by the operator, 2026-12-24)
- Option A: FREEZE goes. Three levels remain: NORMAL, NO ENTRIES, CLOSE ALL.
  - If the platform can no longer trust itself (an order leaves that no engine asked for; the unexplained quantity grows again after it was
    booked), its process ends and CLOSE ONLY starts at once.
  - If a person wants to act by hand, the command is TAKE OVER: the platform cancels its entries, ends and stays off. The broker stops stay.
    From then on the person is responsible, also for the time after the close. The alert repeats every 5 minutes until HAND BACK, which
    starts either CLOSE ONLY or a normal RESTART.
  - This replaces R5, component 2 (four levels) and repair A2 with its option A.
- Option B: FREEZE stays and gets five exceptions: broker stops may be sent; an answer alone does not count; a person's FREEZE is different from
  the platform's; it ends 15 minutes before the close in any case; it can be lifted.

## The design: 36 problems and their repairs (APPROVED 2026-12-24)

| # | Weight | Problem | Repair | Reported as |
|---|---|---|---|---|
| G1 | SAFETY | FREEZE collides with other rules: an unexplained position gets no stop and no exit; an "answered" FREEZE runs past the close with expired stops; it may start CLOSE ONLY against the person; a damaged log during FREEZE has two answers | FREEZE goes. See the decision. An unexplained position follows LNK-10. LNK-11 (buy back a short) stays | contra-1, contra-2, contra-3, contra-26, days-1, days-6, comp-6 |
| G2 | SAFETY | Closing by hand: a platform that is switched off is restarted by the watchdog; the page forgets an exit that is still working | New command TAKE OVER: the platform ends and stays off until HAND BACK. The page: TAKE OVER; then stock by stock: cancel every order, wait until all are final, read the position, sell | contra-4, days-2, days-3 |
| G3 | SAFETY | CLOSE ONLY gives up after 20 seconds, places no stop, has no duty at the close, nobody watches it, and it may repeat an exit of the dead platform | CLOSE ONLY never gives up: after 10 attempts it calls a person and tries every 30 seconds. While it can not sell it keeps a broker stop. What is left at the close gets the lasting stop of OUT-10 and the mark OVERNIGHT. A sell order it finds is treated as the earlier exit (ORD-8, ORD-11). The watchdog watches and restarts it. A person can start it. The platform writes the day's close into the watchdog's file. In the long-only step every buy order is an entry | contra-5, days-7, days-19, days-26, comp-3, comp-17 |
| G4 | SAFETY | "Nothing is sent during a halt" also forbids the broker stop, exactly when a halt over the close needs it | During a halt no exit is sent. Cancels and broker stops are sent; if the broker refuses, again every 30 seconds | contra-6, days-12 |
| G5 | SAFETY | After a failed exit a new group starts although the old stop may still rest: both can sell | A new group starts only when the broker shows the old stop as ended. Otherwise, and always after UNKNOWN, the next exit joins the old group. This is the stated exception to "one exit at a time" in ORD-7 | contra-7, contra-16, days-4 |
| G6 | SAFETY | A position held over night has nobody to sell it when the morning start is refused | If the DAY START fails or is not done by the open while the broker shows a position, the watchdog starts CLOSE ONLY at the open. It needs no switching on by a person | contra-24, days-5 |
| G7 | SAFETY | No rule for an error in the position engine itself; entries would go on | Every engine has a rule. Strategy, engines 2 and 4: CLOSE ALL for that strategy. Engines 1, 3 and 13: CLOSE ALL for the account. Engines 7 to 10 and the kernel: the process ends and restarts. Engines 5, 11 and 12: alert, NO ENTRIES | days-8 |
| G8 | SAFETY | A fill that arrives after its difference was booked is counted twice | A late fill that explains an ADJUSTMENT reverses it in the same step | days-9 |
| G9 | SAFETY | A platform that is minutes behind only stops entries | Processing above 2 seconds for 30 seconds: CLOSE ALL, the same as feed LATE | days-10 |
| G10 | SAFETY | The size limits ignore what was lost already today; with the platform down the day could cost about 1.3 x D | Dollars in all positions = (D minus loss today) / 0.07; dollars per position = (D minus loss today) / 0.20. The same with what is left of L; the smaller one counts | days-11 |
| G11 | connection | The 10 seconds of ORD-11 are shorter than the time to notice a dead link | It covers every order sent after the broker's last good answer | contra-8, days-17 |
| G12 | connection | A quiet stock: valid or blind? | The blind limit is the time since the last valid quote arrived | contra-9, days-24 |
| G13 | connection | LATE FILL has two owners | Engine 8 | contra-10 |
| G14 | connection | An error in a strategy's safety gate has two owners; a feature that is not ready closes positions | An error in the gate is an error of the strategy (CLOSE ALL for it). A feature that is not ready stops entries and never closes | contra-11 |
| G15 | connection | A held stock without a price: entries stop for the stock or for all? | For the account, because the day's loss is not known | contra-12 |
| G16 | connection | A wrong clock looks like a late feed and closes everything | Receipt is measured with the last good clock carried on by the counter. LATE is not judged while the clock is wrong | contra-13, days-15 |
| G17 | connection | It is not said which alerts need an answer; self-ending events send none | A column "answer needed" in the event table. Yes only for: unexplained difference, order UNKNOWN for more than 1 minute, exit failed 3 times, crash with a position open, position over night. Every level for the account sends an alert | contra-14, days-23, comp-4, comp-5 |
| G18 | connection | Principle 1 names four reasons to hold back an exit; there are more | Fifth reason: the broker position is being confirmed, at most 30 seconds; after a halt or at the open the first confirmed quote, at most 10 seconds | contra-15, days-22 |
| G19 | connection | A position report that arrives before its fill stops the account until a person acts | Own row: not yet explained, NO ENTRIES, ends by itself when explained; after the second check it is an unexplained difference | contra-17, comp-7 |
| G20 | connection | Rows are missing in the event table: CLOSE ONE SYMBOL, short position, failed rebuild, no-entry times | Rows added. After CLOSE ONE SYMBOL no entry on it until a person allows it | contra-18, days-21, comp-11 |
| G21 | connection | The watchdog itself has no failure rule | The platform checks the watchdog; without it NO ENTRIES. The operating system restarts the watchdog | contra-19 |
| G22 | connection | A broker stop that disappears later has no rule; after a restart two answers | The 30 seconds of OUT-5 count from the last confirmation; after a restart from the end of the match | contra-20, days-25 |
| G23 | connection | If the log can not be written, CLOSE ALL can not take effect by our own rules | The platform ends, and CLOSE ONLY starts at once; it needs no log. Simpler than repair D3 | contra-21, days-13 |
| G24 | connection | Every unconfirmed command restarts the platform, SHOW STATUS included | Only STOP ENTRIES, CLOSE ONE SYMBOL and CLOSE ALL. The 10 seconds start when the platform is ready. Such a restart counts as a crash | contra-22, days-18 |
| G25 | connection | A market-wide halt looks like a dead feed | A heartbeat symbol that a source reports as halted does not count as silent | contra-23, days-20 |
| G26 | connection | "Position" in the cap of an exit is not named | The ledger's symbol position; the broker position whenever a match, a difference or an ADJUSTMENT of the day concerns the symbol. A missing quantity is booked against the strategy | contra-25, comp-9 |
| G27 | connection | Two halt sources that disagree hold an exit without limit | The halt is over when the broker says so or a regular trade is seen. A source on a LATE feed does not count | days-14 |
| G28 | connection | A second bad quote is not suspicious | The comparison is with the last valid quote that was confirmed or not suspicious, whatever its age | days-16 |
| G29 | connection | No hard cap on the size of the broker stop | The cap for exits also holds for broker stops | comp-10 |
| G30 | connection | The loss over night may not count | With a position OVERNIGHT the day starts with the equity saved at the close | comp-12 |
| G31 | connection | A cancelled exit fill: at once, or after confirmation? | ORD-8 applies; new group, new stop | comp-8 |
| G32 | connection | TEST has a gap, and its second part needs volumes from the closed window | TEST has two parts without gaps. For the first 20 days of the second part the average volume is that of the last 20 open days before the window; the first day only calibrates | comp-1, comp-2 |
| G33 | connection | The verdict leaves out a second limit that nobody approved | Kept, and put to the operator: with the limit on all dollars in force, the first verdict would again count only about three positions | comp-13 |
| G34 | connection | New numbers and rules in version 1.1 that no repair names | Put to the operator, list below | comp-14 |
| G35 | wording | Numbers missing in section 20; unclear marks; small losses | Corrected | comp-15, comp-16, comp-18, comp-19, comp-20 |
| G36 | wording | Small wording | Corrected | contra-27, contra-28, contra-29 |

### Details in version 1.1 that no repair had named (G34), APPROVED 2026-12-24
A command must be confirmed within 10 seconds. CLOSE ONLY recognises halts by the broker's Halted tick. Ctrl+C and a terminate signal only set a mark that
the main loop reads; a second Ctrl+C does not skip the closing. The broker stop is triggered by a trade in regular hours. Quotes older than
the last one are dropped. An unknown setting name is refused. Fees stay ESTIMATED in paper if the broker sends none.

## Code: what is new

| Id | SAFETY | Campaign | Where | What |
|---|---|---|---|---|
| F-R8-14 | yes | B2 | kernel/orchestrator.py 4712, 4783 | A reversal that is refused (loss limit, no shares to borrow, halt, end of day) also loses its closing part; the old position stays open |
| F-R8-15 | yes | B4 | kernel/orchestrator.py 4478, 1325, 3090 | An invalid quote still drives signals, order size and the cost check. The refusal of crossed quotes exists only for strategies with an exit policy |
| F-R8-16 | yes | B2 | kernel/orchestrator.py 4378 | A wish to open may wait up to one full decision interval for the next quote and is then carried out. The book has no age limit for it: proposal 5 seconds (ASSUMED) |
| F-R8-17 | yes | B4 | alpha/registry.py 306, 325; bootstrap.py 1522, 1552, 1922 | Signals of all strategies are connected, their state (research, paper, live) is ignored. Their hazard and age exits are connected only for active ones, so a strategy can trade without them |
| F-R8-18 | no | B2 | execution/passive_limit_router.py 794 | A resting buy order fills in the simulator when the ask is 0, at price 0 |
| F-R8-19 | yes | B1 | core/trading_session.py 76 | If the configured day is a short day or a holiday, every other day of a run counts as one too |
| F-R8-20 | no | B1 | sensors/horizon_scheduler.py 278 to 326 | After a pause all missed decision times are sent at once and judged on the present data. The book has no rule: proposal, missed decision times are recorded and skipped |
| F-R8-21 | no | B0 | harness/backtest_runner.py 348 to 404 | A day that is not in the cache is downloaded without asking. Nothing in the code blocks the closed window 2026-07-23 to 2026-10-30; one mistyped date could use up FINAL. Proposal: fixed in B0, right after PAPER is blocked |
| F-R8-22 | no | B7 | platform.yaml (quote_hazard_rate, quote_flicker_rate, quote_replenish_asymmetry); sensors/impl/quote_hazard_rate.py 100 to 108 | Data older than 5 seconds is dropped, but the feature is ready only when its data spans at least 5 seconds. That needs a quote exactly 5 seconds old, so it is practically never ready. Nothing reports it. The book has no rule: proposal, a feature that is not ready for 30 minutes of a session raises an alert, and one that is never ready on a test day fails the check |
| F-R8-23 | no | B7 | features/impl/sensor_passthrough.py 66; features/aggregator.py 446 | When a sensor stops being ready, its last value stays in use for up to one decision interval |
| F-R8-24 | no | B7 | sensors/impl/micro_price.py 85; services/regime_engine.py 442 | Features and the regime engine accept locked quotes and quotes with size zero |
| F-R8-25 | no | B7 | sensors/impl/hawkes_intensity.py 104; trade_through_rate.py 80 | Features use every trade report, late and average-price ones included. The book has no rule: proposal, a list of trade conditions that count, by date |
| F-R8-26 | yes | B4 | signals/horizon_engine.py 305, 447, 474 | An error in a strategy's code is only logged; a required feature that is missing counts as ready |
| F-R8-27 | yes | B3 | signals/horizon_engine.py 249, 345 | A feature that is not ready forces the gate off and closes the position |
| F-R8-28 | no | B4 | alpha/discovery.py 88; bootstrap.py 1626 | A strategy file that can not be read is skipped and the rest runs; a strategy's own stock list is not enforced |
| F-R8-29 | no | Later | composition/turnover_optimizer.py 264; risk/sized_intent_orders.py 118 | Portfolio strategies: a stock whose target becomes zero is never sold. Not used in S2 |
| F-R8-30 | no | B7 | forensics/edge_calibration.py 39; cli/forensics.py 182 | The realized edge is averaged over entries and exits, so it shows about half; a demotion ordered by command changes nothing that is saved |
| F-R8-31 | no | B7 | research/forward_ic.py 97 to 111; promotion/lifecycle.py 649 | The significance test treats overlapping returns as independent and counts a strong loss as significant too; promotion still accepts evidence filled in by hand |
| F-R8-32 | no | B7 | platform.yaml 183 | spread_z_30d looks back 6,000 quotes, not 30 days |

Already known: 1: F-R1-32; 2: F-R1-10; 3: F-R2-6; 4: F-R1-30; 5: F-R1-25, F-R8-5; 6: F-R2-32; 7: F-R1-21; 8: F-R1-20, F-R5-10; 9: F-R5-7, F-R1-38; 10: F-R5-8; 11: F-R1-33; 12: F-R1-28, F-R2-24; 13: F-R2-2, F-R2-8; 14: F-R3-1; 15: F-R3-5; 16: F-R8-2; 17: F-R1-22, F-R5-4; 18: F-R4-16, F-R3-19, F-R2-7; 20: F-R1-38, F-R4-25; 21: F-R1-34, F-R4-10 to F-R4-13; 22: F-R4-3 to F-R4-5; 23: F-R4-1, F-R4-7; 24: F-R8-10; 25: F-R1-35, F-R8-12; 26: F-R8-6; 29: F-R5-1; 31: F-R2-5; 32: F-R4-6, F-R8-11; 33: F-R1-12; 34: F-R2-14, F-R5-12; 35: F-R2-9, F-R2-11; 36: F-R2-20, F-R2-23; 37: F-R1-37, F-R2-17 to F-R2-19; 39: F-R2-13, F-R1-30; 41: F-R4-22; 42: F-R4-20; 44: F-R4-21, F-R6-10; 46: F-R6-8, F-R6-10; 50: F-R4-9.

### F-R8-22 and an earlier record
sig_inventory_revert_v1 needs two of the three features that can practically never become ready (quote_replenish_asymmetry and
quote_hazard_rate). D-308 and D-309 explain its missing signals in campaign 14E by its own thresholds; D-308 calls that INFERRED. A
defect of the platform settings is now a second possible cause, and enough by itself. This is read, not measured. It says nothing about
whether the strategy has an edge. The record needs a correction entry (LOCK step). The switch-on result does not change, because no
other strategy uses these features.

## Next
1. The operator decides on FREEZE and the repairs.
2. Claude writes version 1.2.
3. Round 3 is small: contradiction and bad days only, with new reviewers. No code review: the remaining parts are read in the campaign that
   touches them (B4 for loading, B7 for features and research), as its first step.
4. The review ends when round 3 finds no new SAFETY problem. Connection problems found there are repaired without another round.
   This relaxes the stop rule, because each round will always find something smaller.
