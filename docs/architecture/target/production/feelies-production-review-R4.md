# Feelies production review: R4 live operation

Source: the same snapshots as R1 (arch/exec 025bd0bec67821c005c07f0387c47467f2230808). Read, not run.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. PROPOSED = awaiting the
operator. Paths are under src/feelies/.

## R4 breakdown (all four components accepted; R4 CLOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Market data feed | Do we know when the data is good, late, quiet or gone, and what do we do then? |
| 2 | Broker link and matching | How do we notice a lost link, and how do our orders and positions stay equal to the broker's? |
| 3 | Saved state and restart | What is saved, and how does the platform come back after a crash? |
| 4 | Running a session | What must be true before the first order, how does a session end, and what makes a mode live? |

## Component 1: the market data feed (accepted 2026-12-23, option A)

External sources, read 2026-12-23: Massive documentation for the stocks quotes channel, the limit
up-limit down channel, and its help page on clients that fall behind.

### Findings

F-R4-1 SAFETY (VERIFIED; settles F-R1-9). The gap check cannot work, and paper trading would stop almost
at once. _check_gap (ingestion/massive_normalizer.py 840) calls every jump in the sequence number a gap.
Massive states for the live quotes channel that the numbers rise but are not always consecutive. In the
feed study the test fired on 70,599 of 87,898 quotes. With the shipped setting each gap flattens the
symbol and puts the platform in DEGRADED, which ends the session.

F-R4-2 SAFETY (VERIFIED). A symbol cannot recover from a gap. It returns to healthy only if two numbers in
a row are consecutive, which is rare for one stock. After a real reconnect the data stays blocked.

F-R4-3 SAFETY. An orderly disconnect is not noticed. If the server closes the connection normally, the
read loop ends without an error, and the reconnect starts again without marking any data as missed
(massive_ws.py, _connect_with_retry and _consume). Code VERIFIED; that the library ends the loop quietly on
a normal close is general knowledge, to be confirmed by a test.

F-R4-4 SAFETY (VERIFIED). A silent connection is not noticed at all. Nothing checks how long it has been
since the last message. The one-second idle signal appears only when no symbol has sent anything, so one
quiet symbol among several is invisible, and on a busy feed the signal never comes.

F-R4-5 SAFETY (VERIFIED). Old quotes are traded on as if they were new. Up to 100,000 messages can wait in
the queue. Each quote records when it was received, but the kernel never compares its age with the
current time. Massive warns that slow clients fall behind and may be disconnected.

F-R4-6 SAFETY (VERIFIED). Halts are not detected. The halt codes are empty in platform.yaml, and the
platform subscribes only to quotes and trades. Massive has a separate channel for price bands, halts and
resumptions, included in the Stocks Advanced plan.

F-R4-7 (VERIFIED). One bad message stops everything. A quote or trade that cannot be read marks the symbol
CORRUPTED, which is permanent, flattens it and degrades the whole platform. A missing confirmation for
one channel marks all symbols as gapped.

F-R4-8 (VERIFIED). Market data that arrives while subscriptions are being confirmed is thrown away
(_subscribe looks only at status messages).

F-R4-9 (VERIFIED). Live and recorded data are not identical. Live timestamps are in milliseconds, recorded
ones in nanoseconds. Orders by sequence are unaffected; anything measured from timestamps can differ
slightly.

### Contract (APPROVED by the operator, 2026-12-23, with option A: grace time, then close)

1. Engine 1 owns the answer to "can this data be trusted?". It publishes it as an event in the same queue
   as the quotes, so everyone sees it in the right order. This also closes the thread problem in F-R1-35.
2. The feed and each symbol have separate states.

| State | How we know | New entries | Open positions |
|---|---|---|---|
| Feed LIVE | messages arrive and are young | yes | normal |
| Feed LATE | quotes are older than a limit | no | exits continue |
| Feed DOWN | disconnected, or no message at all for a short time | no | grace time, then close all (option A below) |
| Symbol QUIET | feed is live, this symbol is silent | no | the engine's blind limit applies |
| Symbol SUSPECT | several unreadable messages in a short time | no | exits continue on the last valid quote |
| Symbol HALTED | halt message, or halt code on a trade | no | exit is prepared and sent when trading resumes |

3. Sequence numbers are used only to sort and to drop repeats, never to detect gaps. The gap check goes.
   A gap is: any disconnect, a queue overflow, or a late or missing confirmation.
4. A heartbeat. One very active symbol that we do not trade is always subscribed. If it goes silent, the
   feed is down. This separates a quiet stock from a dead feed.
5. A clock signal comes at a fixed interval whatever the feed does (required by R3, component 1). It does
   not depend on an empty queue.
6. Age is measured on every quote: now minus the exchange time. The machine's clock must be checked
   against a time server before and during a session, otherwise the age means nothing.
7. After an interruption a symbol is good again at its first valid new quote. Features that need history
   are marked cold, and entries wait until they are warm. Exits do not wait.
8. One unreadable message is counted and dropped. Only repeated ones make a symbol SUSPECT. One symbol's
   trouble never stops the others.
9. Trouble with data never ends the main loop. The platform stops opening and keeps closing.
10. The halt and price-band channel is subscribed, and its messages are recorded like quotes. (Correction
    2026-12-23, F-R5-19: this channel reports halts only for Nasdaq-listed stocks. A second source is needed;
    see R5, component 4.)
11. Backtest replays the same states. Interruptions, lateness and halts can be injected, so the same rules
    are tested in both modes.
12. Feed comparison test: record one live session, later fetch the same day from history, run both, and
    explain every difference in signals.

### Open positions when the feed is down (option A chosen by the operator, 2026-12-23)
- Option A: stop entries at once, wait a short grace time for the feed to return, then close all positions
  with market orders through the broker, which is a separate connection.
- Option B: close all positions at once, as the code intends today.
Grace time: a number for R5. A blind market order pays an unknown price. A blind position has an unknown
loss. The grace time weighs one against the other.

Open points: the limits for late, down and quiet, and the grace time (R5); whether the broker's own quotes
should serve as a second source (after S2); refilling missed data from history instead of warming up
again (after S2); what happens if feed and broker are both down (component 2).

## Component 2: broker link and matching (accepted 2026-12-23, option A)

External sources, read 2026-12-23: IBKR TWS API pages on system messages, broken socket connections, order
resubmission, executions, open orders, positions, and daily and weekly login.

There are two links, and either can fail alone: platform to IB Gateway (a socket on our computer), and IB
Gateway to IBKR (the internet).

### Findings

F-R4-10 SAFETY (VERIFIED). The platform never compares its books with the broker. Nothing in src or scripts
asks IBKR for positions, open orders, executions or account values. A missed fill stays missed.

F-R4-11 SAFETY (VERIFIED). Losing the socket to IB Gateway goes unnoticed. IBKR calls connectionClosed when a
connection fails; the adapter does not implement it. The message thread ends and nothing restarts it.
There is no reconnect.

F-R4-12 SAFETY (VERIFIED). Losing the link from IB Gateway to IBKR raises only a warning (code 1100). Trading
continues, and a new order is still reported as accepted at once.

F-R4-13 SAFETY (documentation; our setting unknown). An order sent during an outage can be sent to the market
later. IB Gateway has a setting, on by default since version 10.28, that saves orders received during an
outage and submits them when the link returns. The platform neither knows nor checks this setting.

F-R4-14 (VERIFIED). The two safety gates for this exist only on paper. RT.BROKER_STATE ("connected and state
known") and RT.BOOK_VERIFIED ("book reconciled") are in core/gate_registry.py, and no code enforces them.

F-R4-15 (VERIFIED). A session starts without looking at the account. run_paper.py connects and begins
trading. A position or a working order left from an earlier run is not seen.

### Contract (APPROVED by the operator, 2026-12-23, with option A and an account used only by Feelies)

Link states, owned by engine 10:

| State | How we know | New entries | Exits |
|---|---|---|---|
| UP | both links answer, books match | yes | yes |
| DOWN | connectionClosed, code 1100, or no answer to a regular check | no | kept as a target, not sent |
| MATCHING | link is back, books not yet compared | no | wait for the match |

1. A regular check: ask the broker for its time at a fixed interval. No answer in time means DOWN. This
   finds a link that is silent but not closed.
2. While DOWN, nothing is sent, and nothing is queued for later. Every order without a final status becomes
   UNKNOWN. After reconnecting, engine 9 decides again on current prices.
3. The resubmission setting in IB Gateway is switched off, and this is a start condition. How the gateway
   behaves with it off is not described by IBKR and must be tested in paper. Until then an order sent in
   the last seconds before an outage is treated as one that may still trade.
4. Reconnecting is automatic, with growing pauses, using the same client id. Orders belong to the client id
   that sent them.
5. The match, in this order: executions since midnight, open orders, positions, account values.
   - Missing fills are booked first, by execution id, so a repeat does no harm.
   - Then each order gets its final status or stays UNKNOWN.
   - Then positions are compared, share for share, symbol by symbol.
   - Trading resumes only when all three agree.
6. The match runs at the start, after every reconnect, at a fixed interval during the session, when an
   order becomes UNKNOWN, and at the end.
7. Messages cross in flight, so a difference counts only if it is still there in a second check a few
   seconds later with no order in progress on that symbol.
8. The broker's quantity is the truth about what we hold. Our fill record is the truth about why.
9. The account is used by Feelies only. No manual trades during a session, except the emergency close
   designed in R5, which the next match picks up.
10. Answer times: an order in SENT or CANCEL ASKED becomes UNKNOWN after 5 seconds. ASSUMED; replaced by a
    value measured in paper.
11. IB Gateway's daily restart is set outside market hours. The weekly login needs a person and is on the
    start checklist.

If the broker link is down with a position open, no code of ours can close it. Three things limit the
damage: the alert reaches a person at once, that person can close the position another way, and possibly a
stop order already resting at the broker. All three are designed in R5.
If feed and broker link are both down, the broker case applies: nothing can be sent.

### A difference that no fill explains (option A chosen by the operator, 2026-12-23)
Both options stop all new entries and raise an alert. Both book the difference under UNASSIGNED so that risk
counts it. This needs a second kind of ledger entry, ADJUSTMENT, next to the fill (small extension of R3,
component 3, rule 1).
- Option A: the platform keeps the position under the safety stop and the end-of-day flatten, but a person
  decides whether to close it earlier. No new entries until the person confirms the books.
- Option B: the platform closes the difference by itself after the second check.

Open points: interval of the regular check and of the match (R5, with the other limits); whether paper
behaves like live for codes 1100 to 1102 and for the resubmission setting (paper test list); a stop held
at the broker, the alert path and the manual close (R5).

## Component 3: saved state and restart (accepted 2026-12-23, option A)

### What survives a crash today (VERIFIED)

| Item | On disk? |
|---|---|
| Ids of orders we tried to send | yes, order journal |
| What those orders were: symbol, side, size, outcome | no |
| Fills, positions, profit | no |
| Position engine: deadline, best and worst move, exit in progress | no |
| Day's starting equity and peak | no |
| Emergency stop (kill switch) | no |
| Regime engine state | no; the save and restore calls write to memory |
| Market data received | no |
| Session record | only written at a normal end |

### Findings

F-R4-16 SAFETY (VERIFIED). After a crash the platform starts flat. Nothing tells it about an open position:
it is not saved, and the broker is not asked (F-R4-15). The position has no stop, no time limit and no
end-of-day flatten.

F-R4-17 SAFETY (VERIFIED). A restart switches the emergency stop off. bootstrap.py 596 creates a new
in-memory kill switch. The module's own text says it cannot be lifted without a person.

F-R4-18 SAFETY (VERIFIED in code, not reproduced). After a restart, a bad-data flatten can be refused as a
duplicate. Its id is made from reason, symbol and a counter (orchestrator.py 2941), and the counter starts
again with each run. The journal keeps the ids of all earlier runs and refuses one it has seen. It needs
the same reason, symbol and counter value, so it is uncommon. Other ids contain a time and are not
affected in the same way.

F-R4-19 (VERIFIED in code, not reproduced). A crash in the middle of a journal write damages the next record
as well. The broken last line is skipped on reading but left in the file without a line end. The next
record is written onto the same line, so that record is unreadable at the following restart. If it is an
order attempt, the protection against sending it twice is lost. A damaged record is skipped silently. No
test covers this.

F-R4-20 (VERIFIED). In paper the decision times depend on when the program was started. Without a set
session_open_ns, horizons are counted from the start of the process (bootstrap.py 883), although the
description says from the market open. A restart moves every decision time, and paper does not match
backtest.

F-R4-21 (VERIFIED). In paper the regime engine is never calibrated. run_paper.py passes no quotes from an
earlier day, so every regime gate stays closed and regime-gated strategies cannot enter. Safe, but such
strategies cannot be tested in paper. Settles that open point from R1.

### Contract (APPROVED by the operator, 2026-12-23, with option A: restart, manage open positions, no new entries)

1. One session log on disk, written in order and only added to: orders, broker answers, fills, adjustments,
   position engine decisions and state, day's equity and peak, stops and blocks, operator commands.
2. Write first, act second. An order is on disk before it is sent, a fill before it is applied, a stop
   before it takes effect. Each such record is forced to disk.
3. Market data is recorded too, in batches. Losing the last second of it is acceptable.
4. Every record has a number and a checksum. A broken last line is cut off at start. Damage anywhere else
   refuses the start and calls a person.
5. State is rebuilt by reading the log. It uses the same code that handles live events, so there is no
   separate restore code to go wrong. Snapshots only make it faster.
6. Every run has a number, and it is part of every order id. An id can never repeat.
7. Only one copy of the platform can run on an account. A second one refuses to start.
8. Stops, blocks and the emergency stop survive a restart. Only a person can lift them.
9. Decision times are counted from the official market open of that day, from a calendar, in every mode.
10. Values from earlier days (regime calibration) are a saved input with a date and a checksum, the same
    file in backtest and paper. Missing or old means the strategies that need it do not trade.
11. The version of code and settings is in the log. A restart in the middle of a day with a different
    version is refused while a position is open.

### Restart, step by step
1. Read the log. Rebuild orders, ledger, position engine, day totals and stops.
2. Connect to the broker and match (component 2). Book fills that happened while we were away.
3. Connect the feed. At the first valid quote the safety stop and the position engine are active again.
4. Anything overdue acts now: a passed deadline, an exit that was in progress, the end of the day.
5. Entries stay off (see the decision).
If step 1 fails, step 2 still runs: the broker's positions are booked under UNASSIGNED and handled as
approved in component 2.

### Trace D: link lost with a position open and an order in flight, then a restart
1. Position 100. An exit order for 100 is on disk and sent. The link drops, then the platform dies.
2. At restart the log shows a position of 100, a target of zero, and an exit in state UNKNOWN.
3. The broker is asked.
   - It filled: the fill is booked by its id, position zero, order closed.
   - It is still working: the platform waits for it. No second order.
   - It never arrived: executions show nothing, open orders show nothing, positions show 100. The order is
     closed as never executed, and engine 9 sends a new exit.
   - It filled partly: the part is booked, and the rest follows one of the other cases.
4. No branch sends a second order while the first can still trade, and in every branch our position equals
   the broker's before anything is sent.
Trace D works on paper. The case that stays open is a broker that does not answer (R5).

### What the platform may do by itself after a crash (option A chosen by the operator, 2026-12-23)
- Option A: restart by itself, match, and look after open positions until they are closed. No new entries
  until a person allows them. After a third crash in one day it closes everything and stays off.
- Option B: restart by itself, match, and close all positions at once. No more trading that day.
- Not offered: resuming entries without a person. The cause of the crash is unknown at that point.

Open points: whether the third-crash limit is right (R5); the program that restarts the platform, and the
alert (R5); time needed to force records to disk on the machine to be used (R6).

## Component 4: running a session (accepted 2026-12-23, option A)

External source, read 2026-12-23: NYSE holidays and trading hours.

### Findings

F-R4-22 SAFETY (VERIFIED). The platform does not know the market calendar. early_close_dates and
market_holiday_dates are empty in platform.yaml and in configs/paper_smoke_rth.yaml. On a short day the
close is taken as 16:00. Example: the NYSE closes at 13:00 on 2026-12-24. The end-of-day flatten would come
three hours after the close, and the position would be held over the holiday.

F-R4-23 (VERIFIED). The paper settings load the event calendar of 2026-03-26, whatever the day. Nothing
checks that a calendar belongs to today.

F-R4-24 SAFETY (VERIFIED). Alerts reach nobody. They are kept in memory. Only CRITICAL and EMERGENCY are also
written to the log. A WARNING, such as a lost broker link, is not shown by the alert manager. There is no
phone, mail or message channel in src or scripts.

F-R4-25 SAFETY (VERIFIED; extends F-R1-38). Stopping the program by hand leaves positions open. Ctrl+C ends
the loop, and the session disconnects without closing or cancelling anything.

F-R4-26 (VERIFIED). Paper and backtest use two separate settings files that have drifted apart: position
limit, exposure limit, fees, cost gate, halt and borrow settings all differ. A result in one says little
about the other.

F-R4-27 (VERIFIED). A live mode is close by accident and missing by design. No live mode exists, but paper
mode with port 4001 only logs a warning, and nothing checks which account the gateway is logged in to
(F-R1-8).

### Contract (APPROVED by the operator, 2026-12-23, with option A: live is switched on for one day at a time)

What a mode is:
1. The modes are BACKTEST, PAPER and LIVE. They differ in three things only: where data comes from, where
   orders go, and which clock runs. All rules, engines and limits are the same code.
2. One settings file for the strategy and the limits, used by all modes. A mode adds a small file that may
   set only the connection, the account and smaller limits. Anything else in it is refused.
3. Each PAPER or LIVE file names the exact account. After connecting, the platform asks the broker which
   account it is. Any difference stops the start. The port number is no longer a safeguard.

Before the first order, all checked by the platform, none by memory:

| Check | If it fails |
|---|---|
| Today is a trading day; official open and close are known | no start |
| Account matches; login valid; resubmission setting confirmed off | no start |
| Session log readable; only one copy running | no start |
| Books match the broker; no unknown position or order | no entries |
| No stop or block left from before | no entries until a person lifts it |
| Data feed live, heartbeat seen, computer clock correct | no entries |
| Calibration and event files belong to today | strategies that need them stay off |
| A test alert was received and confirmed by a person | no start |
| Code and settings are an approved version | no start |

4. The market calendar is a dated file covering the whole year, with short days. A date not covered refuses
   the start. The broker's trading hours for the day are compared with it.

End of a session, always in this order:
5. Entries stop at a set time. The position engine closes by its own cutoff. The safety flatten follows.
6. All working orders are cancelled and confirmed. A last match shows zero positions and zero orders.
7. Only then does the platform disconnect. If anything is left, it keeps the connection, alerts, and ends
   with an error, never as "complete".
8. A stop by hand has two forms: STOP ENTRIES (keep looking after positions) and CLOSE ALL. Ctrl+C means
   CLOSE ALL, then the steps above. A second Ctrl+C does not skip them.

After a session:
9. The recorded market data of the day is replayed through the backtest, using the real fills. The decisions
   must be the same. A difference is a defect to explain before the next live session. This is the daily
   proof that all modes run the same decision code.
10. A short report: orders, fills, costs against the model, alerts, differences, open questions.

### How live trading is switched on (option A chosen by the operator, 2026-12-23)
- Option A: a person switches it on for each day, after seeing the checks above and the day's limits. It
  switches off by itself at the end of the session.
- Option B: a person switches it on once, and it stays on until switched off.

Open points: the alert channel, limits and entry cutoff time (R5); where the settings live and who approves a
version (R7).

## R4 summary

The feed has states, the broker link has states, everything needed is on disk, and a session has a fixed
start and end. The exit gate "trace D works on paper" is met in component 3, apart from a broker that does
not answer.
Limits: read, not run. IBKR and Massive behaviour is from their documentation. Paper must confirm it.

Paper test list, to run in the build campaign:
1. Message order for fills, cancels and rejects; immediate-or-cancel orders.
2. Whether paper sends commission reports and sub-cent fills.
3. Codes 1100, 1101 and 1102, and an order sent during an outage, with the resubmission setting on and off.
4. Matching after a forced disconnect and after killing the platform.
5. Time from order to first answer, to replace the assumed 5 seconds.
6. A normal close of the feed connection.

Carried to R5: all time limits and other numbers, alert channel, closing by hand when the broker is silent,
a stop held at the broker, the restarting program, account protection.
