# Feelies production review: R5 safety

Source: the same snapshots as R1 (arch/exec 025bd0bec67821c005c07f0387c47467f2230808). Read, not run.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. PROPOSED = awaiting the
operator. Paths are under src/feelies/.

## R5 breakdown (all five components accepted; R5 CLOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Limits | How much can be lost, held and sent, and when is that checked? |
| 2 | Stopping | Which stops exist, who can trigger and lift them, and what happens to open positions? |
| 3 | When the platform cannot act | How is a person told, and how is a position closed if the platform or the broker link is down? |
| 4 | Market rules | Short sales, borrow, halts, price bands, day-trading rules |
| 5 | The numbers | One table with every limit and time left open so far, its value, its source and who may change it |

## Component 1: limits (accepted 2026-12-23, option A)

### Findings carried from R1, confirmed
- F-R1-22 SAFETY: the loss limit is tested only when a new signal or order is checked. A losing position
  with no new signal does not trip it.
- F-R1-23: on the same breach, backtest carries on and paper stops.
- F-R1-27: the largest position allowed is 50,000 shares on a 50,000 dollar account, so it never binds.
- F-R4-16, F-R3-19: a restart forgets the day's loss.

### New findings

F-R5-1 SAFETY (VERIFIED). Orders still working do not count towards the limits. check_order looks at filled
positions only (risk/basic_risk.py). Two entries in different stocks sent close together are each checked
as if the other did not exist, so together they can pass the exposure limit.

F-R5-2 SAFETY (VERIFIED by search). Nothing limits how many orders are sent. There is no limit per minute or
per day, and no stop after repeated rejects. A fault that keeps sending orders has nothing in its way.

F-R5-3 SAFETY (VERIFIED). No limit on the size or price of a single order. No check that a limit price is near
the market, no dollar limit per order, and no comparison with the volume the stock normally trades.

F-R5-4 (VERIFIED). There is no loss limit per day and none over several days. The only one is 5% below the
highest equity since the process started: 2,500 dollars on the configured 50,000. It includes giving back
profits, which is a different thing from losing money.

F-R5-5 (VERIFIED). The limits hang on a model. The position limit is scaled by the regime engine. It can only
make the limit smaller, so it is not dangerous, but the real limit at a given moment is hard to know.

F-R5-6 (VERIFIED). All limits live in one place, the risk engine, and four of the seven order paths (R1,
component 3) do not go through it or are not bound by it. Nothing checks once more just before sending.

### Contract (APPROVED by the operator, 2026-12-23, with option A: two steps)

Two layers:
1. Engine 8 decides whether an entry is allowed and how large it may be.
2. Engine 10 checks a short list of hard caps again just before sending. This check is simple, uses its own
   code, reads no model, and cannot be skipped by any order path.

| Limit | Applies to | Layer | When reached |
|---|---|---|---|
| Loss today, first step | account | 1 | stop entries |
| Loss today, second step | account | 1 | close all, off for the day |
| Loss since live started | account | 1 | close all, live is off until a written review |
| Dollars per position | symbol | 1 and 2 | entry reduced or refused |
| Dollars in all positions | account | 1 and 2 | entry reduced or refused |
| Number of open positions | account | 1 | entry refused |
| Dollars and shares per order | order | 2 | refused |
| Share of the stock's normal volume | order | 1 | entry reduced |
| Limit price too far from the last valid quote | entry order | 2 | refused |
| Orders per minute and per day | symbol, account | 2 | entries stop; alert |
| Rejects in a row | account | 2 | entries stop; alert |

Rules:
3. Limits are in dollars, fixed before the session and shown on the start checklist. During a session they
   can be lowered, never raised.
4. Loss today = equity now minus equity at the start of the day. Open positions are valued at the price
   they could be closed at, and billed fees are included. It is saved and survives a restart.
5. It is tested on every fill, every quote of a held stock and every clock signal, not only on new orders.
   If prices are missing, the last known loss stays and no entry is allowed.
6. A working entry counts as if it were already filled.
7. An exit is never refused by a limit. It cannot be larger than the position. If exits themselves run
   above the order rate limit, an alert goes out, and the minimum gap between attempts (R2, component 4)
   holds them back.
8. A model may make a position smaller. It is not part of any limit.
9. The same limits and the same reaction apply in backtest, paper and live. In backtest a day that hits the
   second step ends there, and the report counts such days.
10. A loss limit is not a guarantee. A price can jump past it, so the loss can be larger than the number.
    The dollars held in all positions are the real bound on such a jump.

Check for the build: every limit has a test that reaches it, on every order path, and a test that an exit
still passes.

### How the daily loss limit acts (option A chosen by the operator, 2026-12-23)
- Option A: two steps. At the first, entries stop and open positions run to their normal exits. At the
  second, everything is closed and trading is off for the day.
- Option B: one step. At the limit everything is closed and trading is off for the day.

Values are set in component 5, with the operator's own numbers.

## Component 2: stopping (accepted 2026-12-23, option A: RT.KILL_SWITCH is amended)

### Findings

F-R5-7 SAFETY (VERIFIED). An error while handling a quote ends the session with positions open.
_handle_tick_failure (orchestrator.py 4317) moves the platform to DEGRADED. The main loop then ends, and
nothing is closed or cancelled. A fault in one strategy's code can cause it.

F-R5-8 SAFETY (VERIFIED). The emergency stop does not do what its description says. core/kill_switch.py says
all orders are cancelled and all positions closed or frozen. The code only moves to DEGRADED and returns
before prices, exits and stops are handled (orchestrator.py 4408). Orders stay live at the broker. Holding
the position was a declared choice (RT.KILL_SWITCH: "a killed platform holds its book"); leaving orders
working was not (F-R1-20).

F-R5-9 SAFETY (VERIFIED). A person cannot trigger or lift the emergency stop while the platform runs. No
script or command calls it. The functions that lift stops (unlock_from_lockdown, reset_risk_escalation,
recover_from_degraded) have no caller in src or scripts. The only way back is a restart, which lifts
everything without a record.

F-R5-10 SAFETY (VERIFIED). The emergency close is tried once. _escalate_risk moves on to LOCKED even when
positions remain, and nothing tries again.

F-R5-11 (VERIFIED). Four stop mechanisms overlap: platform state (DEGRADED, RISK_LOCKDOWN), risk levels, kill
switch and a latency flag that nothing reads. They react differently to the same event.

F-R5-12 (VERIFIED). Slow processing and costs above plan both pull the emergency stop for everything. The
declared response to slow processing is to stop opening and keep closing (F-R1-26).

F-R5-13 (VERIFIED). The stop is looked at only when a quote arrives.

### Contract (APPROVED by the operator, 2026-12-23, with option A: the emergency stop closes positions)

One ladder, owned by engine 8. It replaces all four mechanisms.

| Level | Entries | Exits | Applies to |
|---|---|---|---|
| NORMAL | yes | yes | |
| NO ENTRIES | no; working entries are cancelled | yes, as usual | a symbol, a strategy or the account |
| CLOSE ALL | no; working entries are cancelled | target zero for everything, worked until it is reached | a strategy or the account |
| FREEZE | no | nothing is sent; a person is called at once | the account |

FREEZE is only for the case where sending orders is itself the danger. It leaves positions open, so it is
never chosen for a loss.

What triggers what:

| Event | Level |
|---|---|
| First loss step; feed late or down; books being matched; unexplained difference; clock wrong | NO ENTRIES, account |
| Slow processing; order rate limit; rejects in a row | NO ENTRIES, account |
| Costs far above plan; error in a strategy's code | NO ENTRIES, that strategy; its position is closed |
| Halt, bad data, short-sale block | NO ENTRIES, that symbol |
| Second loss step; loss limit since live started; feed down longer than the grace time; third crash | CLOSE ALL, account |
| End of day; operator's CLOSE ALL | CLOSE ALL, account |
| Orders leave that no engine asked for; position grows during CLOSE ALL; operator's FREEZE | FREEZE |

Rules:
1. The strictest active level counts. Any part of the platform may ask for a stricter level. No part may
   ask for a looser one.
2. The main loop never ends while a position or an order is open. DEGRADED as a reason to leave the loop
   goes.
3. CLOSE ALL is a state, not an action. It lasts until the broker shows zero. It works through engine 9, so
   retries, partial fills and halts are covered.
4. An error in a strategy or a feature stops that strategy only. An error in the ledger, the orders or the
   risk engine means memory cannot be trusted: the process ends on purpose and restarts from the log (R4,
   component 3).
5. Levels are tested on fills, quotes and clock signals.
6. Every change of level is written to the log before it takes effect, with who, when and why.
7. Lifting:
   - NO ENTRIES caused by the feed or by matching lifts by itself when the cause is gone.
   - All others are lifted by a person, by name, with a reason. The platform shows what is still wrong and
     refuses while the cause is present.
   - After CLOSE ALL for a loss, not before the next day. After the limit since live started, only with a
     written review.
8. Backtest uses the same ladder.

Check against the exit gate "every stop has a trigger, an owner and a test": every row above has a trigger
and one owner. Tests: each trigger is forced in the scripted runs of R3, component 4, with a position open
and with an order in flight.

This amends the declared design of RT.KILL_SWITCH ("holds its book").

### What the emergency stop does to open positions (option A chosen by the operator, 2026-12-23)
- Option A: it closes them. The emergency stop is CLOSE ALL. FREEZE remains as a second, separate command.
- Option B: it holds them, as declared today. The emergency stop is FREEZE, and a person closes positions.

Open points: how the commands reach the platform when its main loop hangs, and how a position is closed
without the platform (component 3); the numbers (component 5).

## Component 3: when the platform cannot act (accepted 2026-12-23, option A: a stop rests at the broker; R2 is amended)

External sources, read 2026-12-23: IBKR pages on stop orders, one-cancels-all groups, logging in to several
applications, extra user names, and closing positions by phone.

### Findings

F-R5-14 SAFETY (VERIFIED). Nothing watches the platform. If the process hangs or dies, nothing notices,
restarts it or tells a person. Alerts reach nobody (F-R4-24).

F-R5-15 SAFETY (VERIFIED). No protection exists outside the platform. The platform has only market and limit
orders (core/events.py, OrderType). No stop rests at the broker, so an open position is unprotected whenever
the platform or a link is down.

F-R5-16 SAFETY (documentation). Closing by hand can cut the platform off. IBKR allows one trading session per
user name. A person who logs in to the mobile app with the platform's user name can end the gateway's
session. A second user name on the same account avoids this.

### Four failures, and what covers each

| Failure | Who notices | What protects the position | How it is closed |
|---|---|---|---|
| Process hangs or dies | watchdog | stop at the broker | platform restarts from the log |
| Broker link lost | platform | stop at the broker | platform after reconnecting, or a person |
| Computer, power or internet lost | outside monitor | stop at the broker | a person, by phone app or by telephone |
| IBKR itself unavailable | platform, outside monitor | nothing certain | a person, by telephone if IBKR answers |

### Contract (APPROVED by the operator, 2026-12-23, with option A)

Telling a person:
1. Every NO ENTRIES, CLOSE ALL, FREEZE, crash, lost link and unexplained difference sends an alert to a phone.
   It says what happened, what is held and what the platform is doing.
2. Two separate channels, so that one can fail. An alert that needs an answer is repeated until a person
   confirms it.
3. Alerts are sent outside the main loop. A slow or failed alert never delays an exit.
4. An outside monitor, not on the same computer, expects a sign of life at a fixed interval during a session.
   If it stops, the monitor calls the person. This is the only alert that works when the computer is dead.

Watchdog:
5. A small separate program starts the platform, checks its sign of life, and restarts it when it hangs or
   dies. It counts crashes (R4, component 3). It never sends orders and holds no trading logic.
6. Commands (STOP ENTRIES, CLOSE ALL, FREEZE) go to the watchdog, which writes them down first. If the platform
   does not confirm in time, the watchdog restarts it, and the restarted platform carries out the command
   first. If the restart fails, a person is called.

Closing by hand:
7. A written one-page procedure, tested in paper before the first live day and once a month after that:
   first cancel all open orders of the account, then close the positions, then check that both are zero. In
   this order, because a stop left at the broker could otherwise fire later and open a new position.
8. It uses a second user name on the same account, on a phone with its own internet connection.
9. The broker's telephone number and account details are on paper. IBKR's closing desk accepts market orders
   that close a position, for a fee.
10. After a close by hand, the next match books the fills under UNASSIGNED, and a person confirms.
11. Live trading needs a person who can be reached within minutes for the whole session. If not, no session.

### A stop order resting at the broker (option A chosen by the operator, 2026-12-23)
- Option A: yes. When an entry fills, a stop order for the same quantity is placed at the broker, for the day.
  It is wider than the platform's own safety stop, so it acts only when the platform cannot.
- Option B: no. When the platform or link is down, the position waits for a person.

What option A needs:
- An amendment to the order contract (R2, component 1, rule 7: working exits may not exceed the position). The
  stop and any exit belong to one one-cancels-all group at the broker with overfill protection, and such a
  group counts as one exit. IBKR says only one order of such a group is routed at a time.
- An exception to R2, component 4: the first live stage uses only orders that trade at once. A protective stop
  rests by nature.
- The stop is replaced or reduced when the filled quantity changes. Until the broker confirms the stop, the
  position counts as unprotected: an alert goes out after a set time, and no new entry is allowed.
- New venue cases for the R2 test set: the stop fires while the platform is down; the stop fires while an exit
  is being sent; the stop is rejected; the stop remains after the position is closed.
Its limits: the stop becomes a market order, so a jump past it costs more than planned. It works in regular
trading hours only. By default it is triggered by the last trade price, so a single bad print could fire it.
IBKR simulates some stops on its own systems, so it does not cover an outage at IBKR.

Open points: distance of the broker stop, intervals and the confirmation time (component 5); which alert
channels and which outside monitor (build campaign); behaviour of the group in paper (paper test list).

## Component 4: market rules (accepted 2026-12-23, option A: long positions only in the first live step)

External sources, read 2026-12-23: SEC questions and answers on Rule 201 of Regulation SHO; FINRA Regulatory
Notice 26-10; IBKR pages on shortable shares, short selling and the Halted tick; Massive page on the price
band channel. This is not legal advice. The broker applies the rules that bind the account.

### Findings

F-R5-17 SAFETY (VERIFIED). Every stock counts as easy to borrow. The borrow table in platform.yaml is empty and
the default is AVAILABLE. Nothing asks the broker whether shares can be borrowed.

F-R5-18 (VERIFIED). The short-sale restriction is never seen. The code reads it from a list and from trade
codes; both are empty. The SEC rule applies after a fall of 10% from the previous close, for the rest of that
day and the next day. The platform holds no previous close and forgets the state between runs, so it could
not know about the second day.

F-R5-19 SAFETY (documentation; corrects R4, component 1, rule 10). The Massive price band channel reports halts
and resumptions only for stocks listed on Nasdaq. A halt of a stock listed on the NYSE would not appear
there. IBKR has its own halt signal (tick type 49), which tells a general halt from a volatility halt.

F-R5-20 (VERIFIED). The day-trading rule in the code is out of date. It blocks entries when an account with four
or more day trades in five days is below 25,000 dollars. FINRA removed that rule from 2026-06-04. Brokers may
take until 2027-10-20 to change over. Whether IBKR has done so for this account is not confirmed.

### Contract (APPROVED by the operator, 2026-12-23, with option A)

Who decides: engine 1 holds the facts per symbol and day; engine 8 applies them to entries. No market rule
ever blocks an exit; it can only make an exit wait (halt).

1. Halts have two independent sources: the Massive channel and the broker's Halted tick for every symbol we
   hold or may trade. Either one is enough to call a symbol HALTED. It counts as open again only when neither
   says halted and a valid new quote has arrived.
2. During a halt nothing is sent. The exit target stays. When trading resumes, the exit goes out first, and
   entries wait a set time.
3. A stop at the broker (component 3) stays in place during a halt. It can fill at the reopening price, far
   from the stop. This is part of the jump risk in component 1, rule 10.
4. Price bands: no entry when the price is close to its upper or lower band, because a halt is then likely.
   Exits continue.
5. The previous official close of each symbol is a saved input of the day. The short-sale restriction is
   worked out from it, carried over to the next day, and compared with what the broker reports.
6. The day-trading counter becomes information only. The limits that bind are ours (component 1) and the
   buying power the broker reports. Before live, the operator asks IBKR which rule applies to the account;
   if the old one still does, the check stays on.
7. The buying power used by the platform is the smaller of its own figure and the broker's.
8. Scheduled events: symbols with an earnings report, a split or a new listing on that day are not traded in
   the first live stage. The list is a dated input, checked at the start.
9. Rules and rates carry dates, so that a backtest uses the rule that applied on that day.

If short selling is allowed, in addition:
10. An entry needs a fresh answer from the broker that enough shares can be borrowed. No answer means no.
11. A short entry is always an order that trades at once or not at all. IBKR can hold a short order while it
    searches for shares, and such an order could fill much later.
12. No short entry while the restriction of rule 5 is active.
13. The borrow fee is booked per day (R2, component 2, rule 8). A position closed the same day normally has none.
14. The broker can force a short position to be bought back. Such a fill is booked under UNASSIGNED and alerts.

### Short selling in the first live step (option A chosen by the operator, 2026-12-23)
- Option A: long positions only in the first step. Shorts come in a later step, with passive orders or after
  them, when rules 10 to 14 have been proven.
- Option B: long and short from the first live day.

With option A there is one more safeguard: any short position at the broker is an error by definition. The
platform stops entries, alerts, and buys it back.
A strategy tested long and short is a different strategy when it trades long only. It must be tested long only
before it may go live. This is a statement about evidence, not about any particular alpha.

Open points: the waiting time after a halt and the distance to a band (component 5); whether IBKR sends the
Halted tick without a paid data subscription (paper test list).

## Component 5: the numbers (accepted 2026-12-23 as starting values, option A: dollar limits follow from D)

Every number below is ASSUMED unless it says otherwise. They are starting values to build and test with, not
measured facts. "Paper" means the value is replaced by a measurement before the first live day.

### The three amounts only the operator can set (WAITING; needed before paper starts, not for the lock)

| Name | Meaning |
|---|---|
| E | money in the account |
| D | the most accepted as a loss in one day |
| L | the most accepted as a loss in the whole first live period |

Conditions: D is not above L, and L is not above E.

### Dollar limits that follow from them

| Limit | Value | Reason |
|---|---|---|
| Loss today, first step | D / 2 | half of the day's loss is left for open positions |
| Loss today, second step | D | |
| Loss since live started | L | |
| Dollars per position | D / 0.20, so 5 x D | a 20% jump against one position then costs D |
| Dollars in all positions | D / 0.07, about 14 x D, and never above E | a 7% fall of everything held then costs D; no borrowed money |
| Open positions | 3 | |
| Dollars per order | the same as per position | |

20% and 7% are assumptions. 7% is the first market-wide halt level (general knowledge). A larger jump costs more
than D.
Example of the arithmetic, not advice: D = 500 gives 2,500 per position and about 7,100 in total.

Small positions are expensive. IBKR's minimum commission is 0.35 dollars per order, so 0.70 for a round trip:

| D | Position | Minimum commission, round trip |
|---|---|---|
| 100 | 500 | 14 bps |
| 250 | 1,250 | 5.6 bps |
| 500 | 2,500 | 2.8 bps |
| 1,000 | 5,000 | 1.4 bps |

The cost gate must use the real position size, so a strategy can be refused at small size and pass at a larger
one. This is a reason to know the cost, not a reason to raise D.

### Order limits

| Limit | Value | Later set by |
|---|---|---|
| Entry price | not more than the larger of 1 cent and 5 bps above the ask at decision | paper, then live |
| Hard price check on entries | 2% from the last valid mid | |
| Size of an entry | not above the displayed size, nor 0.1% of the stock's 20-day average daily volume | live |
| Orders per minute | 4 per symbol, 10 for the account (entries) | paper |
| Entry orders per day | 100 | |
| Rejects in a row | 3 | |
| Exit: gap between attempts | 2 seconds | paper |
| Exit: alert after | 3 attempts | |

### Stops

| Limit | Value |
|---|---|
| Safety stop | 1.5 x the engine's widest loss limit for that position |
| Stop at the broker | 2 x the same limit |
| Broker stop not confirmed | alert and no entries after 5 seconds |

### Time limits

| Event | Value | Later set by |
|---|---|---|
| Clock signal | every 1 second | |
| Order or cancel without answer: UNKNOWN | 5 seconds | paper |
| Feed LATE: quote age | 2 seconds | paper |
| Feed DOWN: no message at all | 5 seconds | paper |
| Grace time, then close all | 30 seconds | |
| Symbol QUIET, engine's blind limit | 60 seconds | data per stock |
| Symbol SUSPECT | 3 unreadable messages in 10 seconds | |
| Broker link check | every 10 seconds, answer within 5 | paper |
| Match with the broker | every 5 minutes; second check after 5 seconds | |
| Computer clock error | 250 milliseconds | |
| No entries after the open | first 5 minutes | |
| No entries before the close | last 30 minutes | |
| Engine's own cutoff | 10 minutes before the close | |
| Safety flatten | 5 minutes before the close | |
| No entries after a halt | 5 minutes | |
| No entries near a price band | within 1% of it | |
| Watchdog: no sign of life | restart after 30 seconds | paper |
| Outside monitor | calls after 2 minutes | |
| Unconfirmed alert | repeated every minute | |
| Person reachable | within 5 minutes | |
| Crashes in a day | 3 | |

### Costs

| Limit | Value |
|---|---|
| Billed fee differs from our estimate | alert above the larger of 5 cents and 10% per order |
| Real cost above plan | 1.5 x, over at least 20 fills (1.5 is today's setting) |

F-R5-21 (VERIFIED). The current speed limit is too tight for its effect. If the slowest 1% of the last 100 decisions
takes more than 3 milliseconds, the emergency stop is pulled. Writing to disk before acting (R4, component 3)
takes 1 to 10 milliseconds by the code's own comment, so it would trip. The 3 milliseconds stay as an alert.
Entries stop when a quote is older than 2 seconds at decision time.

### The times fit together (checked by reading)
- Feed dead: found after 5 seconds, grace 30, so closing starts within about 35 seconds. This is before the
  engine's blind limit of 60.
- Process hangs: restart after 30 seconds. The stop at the broker covers the gap.
- Computer dead: a person is called after 2 minutes and reachable within 5. The stop at the broker is the only
  cover for about 7 minutes.
- End of day: entries stop, then the engine closes, then the safety flatten, then the market closes, in this
  order with at least 5 minutes between steps. On short days all are counted from the real close.
- Safety stop is inside the broker stop, so the platform acts first when it can.

### Who may change a number
1. All numbers are in one file with source and date. A number without a source is refused at build.
2. During a session a limit can only be made stricter.
3. A looser value needs a written reason and takes effect the next day at the earliest. Not on a day after
   the second loss step was reached.
4. Replacing an ASSUMED value by a measured one is a normal change and is recorded.
5. Backtest uses the same file. A change of a number is a new version of the test.

### How the dollar limits are set (option A chosen by the operator, 2026-12-23)
- Option A: they follow from D by the formulas above.
- Option B: the operator sets each dollar limit separately.

## R5 summary

Limits in two layers, one ladder of stops, protection outside the platform, market rules, and one file with
all numbers. The exit gate "every stop has a trigger, an owner and a test" is met on paper in component 2; the
tests are specified there and are built later.
Amendments made in R5: RT.KILL_SWITCH; R2 component 1 rule 7 and component 4 (stop at the broker); R4 component
1 rule 10 (halts).
Limits: read, not run. Numbers are assumed. No stop guarantees a price.
Before live, by the operator: a second IBKR user name; an answer from IBKR on the day-trading rule; the phone
procedure on paper; E, D and L.
Added to the paper test list: the one-cancels-all group with a stop; the Halted tick; the manual procedure; a
killed process and a pulled network cable.
