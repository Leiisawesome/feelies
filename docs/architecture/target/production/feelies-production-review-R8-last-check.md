# Feelies production review: R8, last check of version 1.3

Date 2026-12-24. One new reviewer; instructions word for word in claude/feelies-production-review-R8-instructions-last-check.md.
Approved by the operator before it: option A, repairs H1 to H27, the table "who is in charge", one new review agent.

## Result: version 1.3 is not locked
| Question | Answer |
|---|---|
| Is every repair H1 to H27 in the text? | YES, all 27, and the table with its six rules |
| Did version 1.3 break something? | NO clean pass: J1, J3 to J6, J10 |
| Does the model say the same as the text? | NO: it hid J1 and J2, and some of its checks were too weak (J7 to J9) |

10 points: 2 SAFETY, 7 connection, 1 wording. Rounds before: 64 / 36 / 27 problems, 35 / 10 / 12 SAFETY.
While writing version 1.3 Claude corrected one line of the approved table: CLOSE ONLY also ends at a DAY START of a later day that succeeds;
otherwise it contradicted OUT-10. The reviewer checked it: needed.

## The 10 points and their repairs (APPROVED 2026-12-24, with the addition below)
| # | Weight | Problem | Repair | Rules |
|---|---|---|---|---|
| J1 | SAFETY | HAND BACK on a day without a session, after the open: the mark goes, DAY START is refused again, nobody sells | Until one minute before the open: PLATFORM, DAY START follows. Later: CLOSE ONLY | OUT-12 |
| J2 | SAFETY | The page for closing by hand has no wait. An exit of the platform that the broker does not show yet and the sale by hand can both fill | TAKE OVER, wait for the message that the program has ended, then 30 seconds with a good link, then cancel and sell. No message: do not sell, switch the trading computer off first | OUT-6 |
| J3 | connection | CLOSE ONLY takes charge at the open, waits 30 seconds, but has to sell within 10 | It takes charge one minute before the open | SES-3, OUT-10, table, numbers |
| J4 | connection | Not said whether CLOSE ONLY runs through the night; it could block the morning's connection | It ends when the lasting stop is confirmed and stays in charge without running | RST-7, CHG-4 |
| J5 | connection | "Until the broker shows zero" could be read as: do not start at zero although an entry is on its way | During the session it is always started; after the close until a planned end is noted | CHG-4 |
| J6 | connection | A position change that is not explained yet was no longer named in the cap for exits (lost in H15) | Named again | LIM-6 |
| J7 | connection | "No night without a stop" can not hold when the broker can not be reached all night; the model simply did not let the morning come | The exception is written down; the model lets the morning come | TST-7 |
| J8 | connection | The 30 seconds rest on an assumption that stood nowhere | One row: after 30 seconds with a good link the broker shows every order that can still fill. Tested in the recording and in paper | section 28 |
| J9 | connection | Some checks of the model did not test the rule they name | Model rewritten | model |
| J10 | wording | The outside monitor calls every time CLOSE ONLY runs; the safety stop is not always wider than the trade loss limit | Corrected | OUT-2, EXI-5 |

"Switch the trading computer off first" in J2 is Claude's addition; the reviewer did not name the case without a message.

## The stricter model (claude/feelies-handover-model.py)
New in it: any order can become unseen, in every crash, change or lost link; a person sees only what the broker shows; a day without a session;
HAND BACK with RESTART; START CLOSE ONLY by a person; entries again after a crash; a platform not confirmed as ended; a forgotten PERSON mark after a
reboot; the morning comes also without a link.
- With the repairs all five properties hold in all 49,611 situations.
- 17 rules taken out one at a time: the program finds a fault every time. The rules of J1 and J2 are among them, so both problems are confirmed by
  Claude's own run, not only by the reviewer.
- Not covered: halts, several stocks, two stops on one stock, wrong account, a person who does not follow the page. Assumed: order groups at IBKR work as
  documented, and J8.

## Decision: option A approved by the operator on 2026-12-24
Version 1.4 is LOCKED (sha256 0e0172e0aae4e9c3bd620db5326a5ae4b9c5382884115ea43b8c2ad065002766; 234 rules). Checked by script: changed are only
the first line, EXI-5, CHG-4, RST-5, RST-7, SES-3, LIM-6, OUT-2, OUT-6, OUT-10, OUT-12, TST-7, the CLOSE ONLY row of the table in section 14, one
row in section 20 and one in section 28; no rule added or lost, no reference to a missing rule. RST-5 only lost the words "at the open" (part of
J3). The model ran again with the same result. Nobody independent has read the final wording of J1 to J10.

The options were:
- Option A: version 1.4 with J1 to J10 is locked without another reviewer. Claude checks by script that exactly these passages changed.
- Option B: version 1.4, then one more reviewer before the lock.
Later finds are normal contract changes (REL-2) in both cases.
