# Feelies production review: R8, proof-review round 3

Date 2026-12-24. Reviewed: the book, version 1.2. Two new reviewers without knowledge of earlier rounds; instructions word for word in
claude/feelies-production-review-R8-instructions-round3.md. Decisions of round 2, approved by the operator on 2026-12-24: FREEZE goes
(option A), repairs G1 to G36 with the details of G34, the looser stop rule.

## Result
The stop rule is not met: round 3 found new SAFETY problems.

| | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| Design problems | 64 | 36 | 27 |
| of them SAFETY | 35 | 10 | 12 |
| The 22 bad days of round 1: end safely / unclear / not | 6 / 9 / 7 | not comparable | 19 / 3 / 0 |

Reading the table:
- The ordinary dangerous day is now covered. Of all 30 cases given, 24 end safely, 4 are unclear, 2 do not (a refused morning start; an exit
  that is accepted but never filled).
- 8 of the 12 SAFETY problems (H1, H2, H5 to H8, H10, H12) sit in one place: the change of control between the platform, CLOSE ONLY, the
  person and the watchdog. That part was written newly in version 1.2. The rules for it were spread over six sections.
- One SAFETY problem was made by a repair of round 2: H11, from G16.

## A stronger check for the change of control
Prose can not be checked completely, a small model can. Claude wrote one (claude/feelies-handover-model.py): one stock, long only, up to two
units, with crashes, lost orders, lost links, cancelled groups, hanging exits, TAKE OVER, HAND BACK, night and refused starts. A program goes
through every situation that can be reached and checks five properties:
1. All sell orders alive can together never sell more than is held.
2. From every situation a normal course leads to position zero.
3. A position always has somebody in charge.
4. A platform that could not trust itself does not run again that day.
5. No night without a stop, unless a person is in charge.

Result: with the rules below all five hold in all 10,452 situations. As a counter-check, 11 rules were taken out one at a time; every time
the program found the fault. It also found one gap that no reviewer had named exactly: a crash shortly before the close, after which nobody starts
anything until the morning (now part of H12).
What the model does not cover: HAND BACK with RESTART (only with CLOSE ONLY), halts, several stocks, two stop orders on one stock (H3), wrong account (H2), late position reports of the
broker, a person who does not follow the page. It assumes that a group at IBKR behaves as documented.

## The new rule: who is in charge (APPROVED 2026-12-24; the valid text is in the book, section 14)

Exactly one of four is in charge. The mark is in the watchdog's file, on the second disk, and survives every restart.

| In charge | What runs | Who may send orders | Begins | Ends |
|---|---|---|---|---|
| PLATFORM | the platform | the platform | DAY START; HAND BACK with RESTART | see the other rows; or flat after the session |
| CLOSE ONLY | CLOSE ONLY | CLOSE ONLY | third crash; damaged log; log can not be written; platform can not trust itself; refused or missing morning start; by a person | the broker shows zero positions and zero orders |
| PERSON | nothing; the watchdog alerts | the person, by hand | TAKE OVER, from the platform or from CLOSE ONLY; wrong account | HAND BACK |
| NOBODY | nothing | nobody | only when the broker shows zero positions and zero orders | next DAY START |

Rules for every change:
1. The mark is changed first. Then the program that ran is ended, and the watchdog confirms that it has ended. Only then may the next one act.
2. Whoever begins, after a change or after a crash, waits until 30 seconds have passed with a good link, then reads orders and position from the
   broker. That holds for CLOSE ONLY after a CLOSE ONLY as well.
3. Orders found at the broker are taken over, known or not: a sell stop within the position becomes the broker stop, with its group; any other
   sell order counts as the earlier exit; a buy order is cancelled.
4. The watchdog starts whatever is in charge, also after the close, until the broker shows zero or the lasting stop is confirmed.
5. With PERSON in charge nothing starts, not in the morning either. The alert repeats.
6. After a third crash, a damaged log or a platform that can not trust itself, the platform does not run again that day. HAND BACK then offers
   only CLOSE ONLY.

This table is also the test plan for B6: the same model runs against the real programs, with the same five properties.

## All 27 problems and their repairs (APPROVED 2026-12-24)

| # | Weight | Problem | Repair | Reported as |
|---|---|---|---|---|
| H1 | SAFETY | A TAKE OVER still set in the morning starts CLOSE ONLY against the person | Table above, rule 5 | contra-1, days-6 |
| H2 | SAFETY | Logged in to another account, CLOSE ONLY sells what is there | Every program first asks for the account. A different one: send nothing, PERSON is in charge, alert | contra-2, days-2 |
| H3 | SAFETY | A strategy position and an UNASSIGNED quantity on one stock have two stops | One stop and one group per stock, for the whole broker position, at the nearer of the two prices. More than one stop found: all but one are cancelled and confirmed first. An unknown stock is subscribed at once; without a quote the broker's last price counts, then the average cost | contra-3, days-14 |
| H4 | SAFETY | After an UNKNOWN exit two rules name two groups | A new group only when the broker shows the old stop and every earlier exit as ended | contra-4 |
| H5 | SAFETY | The watchdog does not know the time of the open when the start fails | Its file holds open and close of the next 10 trading days. No start by the open: CLOSE ONLY always starts and asks the broker itself; it ends if all is zero. Later than those 10 days: a person | contra-5, days-8 |
| H6 | SAFETY | TAKE OVER does not end CLOSE ONLY; commands during CLOSE ONLY or TAKE OVER start the platform | Table above. The 10-second rule for commands holds only while the platform is in charge | contra-9, days-1 |
| H7 | SAFETY | Orders and fills of CLOSE ONLY are unknown to the platform next morning | Rule 3. The log of CLOSE ONLY is read in as fill records before the first match | contra-12, days-3 |
| H8 | SAFETY | CLOSE ONLY after its own crash sells again; waits for a cancel without limit | Rule 2. Every exit has a group and is in its small log first. A cancel without an answer after 30 seconds: ask for orders and position again; sell only when the stop is no longer shown; otherwise a person | contra-16, days-4 |
| H9 | SAFETY | An exit that is accepted but never filled has no end | After 60 seconds without a halt: alert that needs an answer; cancel, and when that is confirmed a new attempt by ORD-8. The same in CLOSE ONLY | days-5 |
| H10 | SAFETY | Damaged log, flat at the broker, but an entry is still on its way | CLOSE ONLY always runs in this case | days-7 |
| H11 | SAFETY | While the clock is wrong a late feed is not noticed (from repair G16) | Back: LATE is always judged, with the last good clock carried on by the counter. Only without any good clock that day it is not | contra-19, days-9 |
| H12 | SAFETY | Link or platform down over the close: no lasting stop | Rule 4. A program with a position OVERNIGHT ends only when the lasting stop is confirmed. Until then the alert says "no stop" | days-10, model |
| H13 | connection | CLOSE ALL ends at zero, or only by a person | The closing ends at zero; entries stay off until the level ends as the table says | contra-6 |
| H14 | connection | After an outage of 30 seconds every broker stop counts as not confirmed | The 30 seconds do not run while the link is DOWN or MATCHING; after a match they start anew | contra-7, days-12 |
| H15 | connection | The cap by the broker position can cut a needed stop to zero just after a fill | The broker position counts only after a match found a difference, plus our fills since that report | contra-8 |
| H16 | connection | HAND BACK on a day when the platform must stay off, or on a later day | Rule 6. Before a session has begun, HAND BACK only removes the mark | contra-10, days-18 |
| H17 | connection | Nobody sends alerts while the platform is not running | The watchdog does, over the same two channels | contra-11 |
| H18 | connection | Ledger error: two rules point at each other | Second failure: the process ends, counts as a crash. A rebuild that works but differs: NO ENTRIES, person | contra-13 |
| H19 | connection | A market-wide halt can still look like a dead feed | The Halted tick is watched for the heartbeat symbols too. While both are halted only a disconnect counts as DOWN | contra-14, days-13 |
| H20 | connection | Halt sources: start and end can fall together | A halt ends when a source that had reported it reports the end, or with a regular trade later than its start. Only a new message starts a new one | contra-15, days-19 |
| H21 | connection | A stock whose stops are always refused is opened again and again | Closed for lack of a broker stop: NO ENTRIES for that stock until a person allows it | contra-17 |
| H22 | connection | The first verdict of a strategy still runs with the account's loss limits | It runs without any account limit and at the planned size; the second one runs with all | contra-18 |
| H23 | connection | That CLOSE ONLY is in charge is forgotten after a reboot | The mark in the table above | days-11 |
| H24 | connection | No way out of a damaged log | When the broker shows zero, a person closes the damaged log by name and with a reason. The new one begins from the broker's books. Levels that need a person are also in the watchdog's file | days-15 |
| H25 | connection | One bad high price can still sell through the profit target or the trailing stop | An unconfirmed suspicious quote triggers no exit and does not change best or worst move | days-16 |
| H26 | connection | It is not said when feed DOWN ends | The grace time stops at the first good message; entries wait for 10 good seconds. If the feed drops again before that, the grace time runs on. LATE and DOWN share one timer | days-17 |
| H27 | wording | A planned end counts as a crash; two time limits without a start; one scripted strategy needs B4 | Corrected: a planned end is noted for the watchdog; the 30 seconds of ORD-8 count from sending; "put in by the test" | contra-20, contra-21, contra-22 |

## The decision: how does the review end? (option A approved by the operator, 2026-12-24)
- Option A: version 1.3 with these repairs and the table. Then one last check by one new reviewer: are all repairs in, and does the model say
  the same as the text? If yes, version 1.3 is locked. What is found later, while building, is a normal change of the contract (REL-2).
- Option B: version 1.3, then another full round with two new reviewers, until a round finds no SAFETY problem.
