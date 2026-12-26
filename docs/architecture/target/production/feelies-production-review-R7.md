# Feelies production review: R7 lock

Built from the approved contracts in R1 to R6. Code commit under review: arch/exec
025bd0bec67821c005c07f0387c47467f2230808. PROPOSED = awaiting the operator.

## R7 breakdown (PROPOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | The target | What does the whole look like, and do the approved contracts agree with each other? |
| 2 | Gap list | Which campaign closes each finding? |
| 3 | Build order | In what order are the campaigns built, and what must hold after each? |
| 4 | Lock and release | How does the locked result get into the repo, and how does the code reach main? |

## Component 1: the target (accepted 2026-12-23, option A)

### One page

Three modes, one code. BACKTEST, PAPER and LIVE differ in the data source, the order destination and the clock.

| Engine | Decides or owns | Main change from today |
|---|---|---|
| 1 Market data | is the data good, late, quiet, halted or gone; calendar; previous close | states instead of the gap check; two halt sources; units and rules by date |
| 2 State and features | features, warm or cold | saved for every decision |
| 3 Regime | the market state, as a fact | calibration from a dated file in every mode; its update leaves the kernel |
| 4 Alpha | the wish to open, with expected edge | no cost filter, no exits |
| 5 Governance | which strategy version may run in which mode | thresholds replaced by R6 rules |
| 6 Portfolio construction | not used in S2 | refused in paper and live |
| 7 Accounting | the one ledger, fed only by fills and adjustments | replaces four books |
| 8 Risk | limits, the stop ladder, safety exits | tested all the time; survives restart |
| 9 Execution decision | order type, price, time limit, retry; cost gate | the only place that chooses an order |
| 10 Orders and venue | order record, sending, matching with the broker, hard caps | one gateway; simulator and IBKR behind one contract |
| 11 Observability | alerts, sign of life, reports | reaches a person |
| 12 Research and forensics | tests, verdicts, daily replay | three sets of days; one main measure |
| 13 Position | every strategy exit | compulsory; target zero, no retries of its own |
| Kernel | the order of steps, and writing the session log | decides nothing |

Outside the platform: a watchdog, an outside monitor, a stop order at the broker for each position, a phone with a
second user name, a written procedure.

The path of a trade: data is judged (1), features and regime follow (2, 3), a strategy asks (4), risk allows a size
(8), an order is planned (9), written to the log, checked against hard caps and sent (10), filled, booked (7), watched
(13 and 8), closed (9, 10), matched with the broker (10), reported (11), replayed (12).

First live step: long only, one strategy per stock, few stocks, orders that trade at once, switched on per day.

### Conflicts found between approved contracts, and how they are settled (APPROVED by the operator, 2026-12-23)

Claude checked the contracts against each other. Four conflicts and three unclear points.

1. SAFETY. After the third crash the platform must close everything (R4, component 3). But if it crashes while reading its
   own log, it can never get that far, and the watchdog may not send orders.
   Settled: a CLOSE ONLY start. No strategies, no position engine, no log needed. It asks the broker for orders and
   positions, cancels all orders, closes all positions, checks for zero and calls a person. It is used after the third
   crash, or by a person. It is the same program with most parts switched off, and small enough to test fully.
2. An unexplained position is left to a person (R4, component 2), but a short position is bought back at once (R5,
   component 4).
   Settled: the short position is the exception while the platform is long only. It is bought back after the second
   check. Everything else stays with a person.
3. The strategy test and the first live step do not match. The test counts long and short trades on 40 stocks without
   regard to the limit of three open positions. Live is long only, few stocks, three positions.
   Settled: a strategy meant for the first step is tested long only. See the decision below for the limits.
   Effect on time, if about half of the trades are long (ASSUMED): about 293 test days instead of 225, so about
   mid-July 2027 instead of April. If trades on one day move together more (0.10 instead of 0.05), early 2028.
4. The daily replay must reach the same decisions (R4, component 4), but the approved log does not list everything a
   decision depends on.
   Settled: the log also holds, in order of arrival, clock signals, data states and halts. A decision may use nothing
   that is not in the log.
5. Unclear: does the regular match every 5 minutes stop entries? No. Entries stop only when the link was lost or a
   difference is found.
6. Unclear: a fill without a known order blocks entries on one symbol (R3) or on the account (R4)? The account. The
   stricter rule counts.
7. Unclear: who writes the session log? The kernel, as the only writer. Engines hand it their records.

Counts: R1 speaks of 37 runtime gates, R6 of 34. The list holds 34; R1 counted three families of gates as well.

### Earlier decisions that change

| Decision | Change | Approved in |
|---|---|---|
| D-17, evaluation.md 4 | the engine is switched on by scripted tests; the profit bar moves to each strategy, against a plain time exit | R3, 4 |
| D-78 | prices in 1/10,000 dollar instead of whole cents | R3, 1 |
| D-106, D-217 | the engine no longer retries | R3, 1 |
| A-02 | the engine may run in paper and live once R4 and R5 are built | R3, 4 |
| One update per quote | the clock is a second input | R3, 1 |
| RT.KILL_SWITCH "holds its book" | the emergency stop closes positions | R5, 2 |
| D-309 item 6 | 250 days is too few for 80% power | R6, 2 |
| Promotion thresholds | replaced | R6, 4 |
| G40 "no god orchestrator" | reopened, measured by ownership | R1, 5 |
| Pinned reference results | move by declared breaks when prices, fees and exits change | R2, R3 |

### How the account limits enter the strategy test (option A chosen by the operator, 2026-12-23)
- Option A: two steps. The verdict is made on every trade the strategy asks for, each at the planned size, without the
  limit on open positions. Then the same days run with all account limits, and that result is reported as what the
  account would have earned. It must also be above zero.
- Option B: one step. Only trades that the account limits allow count.

## Component 2: the gap list (accepted 2026-12-23, option A; four findings moved in component 3)

Every finding of R1 to R6 has exactly one campaign that closes it. Checked by a script: 174 findings, none missing,
none listed twice; 55 of them are marked SAFETY.

| Campaign | Closes | Findings | SAFETY |
|---|---|---|---|
| B0 Groundwork | rule ids, honest test names and gate list, test tiers, G40 reopened, records corrected | 10 | 0 |
| B1 Records and ledger | one fill record, one ledger, session log, exact prices, costs kept apart, ids that never repeat, clock signal, calendar | 24 | 3 |
| B2 Orders and simulator | one order decision, one gateway, honest fills, the 20 venue cases on the simulator | 33 | 4 |
| B3 Position engine | target zero, every exit has one owner, safety stop, end-of-day flatten, old exits removed | 19 | 6 |
| B4 Safety | limits, stop ladder, stops that survive, last logic out of the kernel | 29 | 14 |
| B5 Feed and broker | data states, reconnect, real broker messages, the 20 venue cases on the broker adapter, matching, stop at the broker | 28 | 20 |
| B6 Session | modes, start and end, restart, watchdog, alerts, close-only start | 15 | 7 |
| B7 Data and strategy test | 40 stocks, units, day runs, speed, verdict rules | 14 | 0 |
| Later | short selling (borrow, short-sale restriction); refused until then | 2 | 1 |
| Total | | 174 | 55 |

### The full assignment

| Campaign | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| B0 | 3, 42, 43, 45 | | 22 | | | 1, 2, 3, 5, 6 |
| B1 | 12 to 15, 39 | 7, 9 to 16 | 6, 15 to 18, 20, 21 | 18, 19, 22 | | |
| B2 | 4, 5, 18, 24, 25, 28 to 31, 37 | 1, 2, 6, 8, 17 to 28, 30 to 34, 37 | | | | 4 |
| B3 | 6, 17, 44 | 29 | 1 to 5, 7 to 14, 23, 24 | | | |
| B4 | 1, 2, 16, 19 to 23, 26, 27, 33, 41 | | 19 | 17 | 1 to 13, 20, 21 | |
| B5 | 9, 10, 11, 32, 34, 35 | 3, 4, 5, 35, 36 | | 1 to 15 | 15, 19 | |
| B6 | 7, 8, 36, 38, 40 | | | 16, 20, 21, 23 to 27 | 14, 16 | |
| B7 | | | | | | 7 to 20 |
| Later | | | | | 17, 18 | |

A finding with effects in several places is listed where it is finally closed. Example: F-R1-1, logic in the kernel,
shrinks in B1 to B3 and is closed in B4, when a check shows that no engine decision is left there.

### Rules without a finding of their own
Some approved rules answer no single finding. They also get a home: change of an order in place, price caps (B2);
close-only start, daily replay (B6); stock list, data quality record (B7); E, D and L and the second user name
(operator, before paper).

### Older open findings
The register P-14E_findings_register.csv still holds 48 open entries from earlier campaigns: 19 for paper and live, 25
in the backlog, 4 waiting for an operator policy. 17 of them have a full description in the tables of decisions.md;
for the other 31 it must be looked up in the ledgers. They are not lost, but not yet matched to this list. The first step of B0 reads each one in full and gives it a campaign, or closes it with a
reason. B1 does not start before that.
The 12 entries carried to 14E were closed by D-309 item 5. Two tooling items stay open: F-C24-1 (network) and the
playbook corrections, both in B0. F-C22-3 is strategy research and not part of this list.

### How a gap is closed
1. A test that fails because of the gap, then the change, then the test passes. For SAFETY also a broken version (R6).
2. The entry gets the commit and the test id. A claim without both stays open.
3. New findings go to the end of the list with a campaign. They are not fixed on the way.
4. A campaign ends only when its list is empty, or the operator moves an entry with a written reason. A SAFETY entry
   can not move past the paper stage.

### What happens to the old parts (option A chosen by the operator, 2026-12-23)
- Option A: the campaign that brings the new part also removes the old one, at its end.
- Option B: old parts stay behind a switch until the paper stage has passed.

## Component 3: the build order (accepted 2026-12-23, option A)

### Four findings move (found while checking the order)
The switch-on gate of the position engine (R3, component 4) needs parts that the first list built later.

| Finding | From | To | Why |
|---|---|---|---|
| F-R3-7, no exit during silence | B4 | B3 | the engine cannot pass its tests without the clock |
| F-R3-9, no independent safety stop | B4 | B3 | the gate makes the engine fail and expects the safety stop to close |
| F-R2-29, flatten starts at the close | B4 | B3 | the same gate expects the end-of-day flatten to work |
| F-R4-22, no market calendar | B6 | B1 | end of day, deadlines and the data work all need it |

The clock signal itself is built in B1. The total stays 174 findings, 55 of them SAFETY.

### Order

| Step | Needs | What must hold at its end, besides an empty list |
|---|---|---|
| B0 Groundwork | nothing | every approved rule has an id and shows its test, or the campaign that will bring it; the 48 older findings are placed or closed |
| B1 Records and ledger | B0 | the ledger rebuilt from saved fills equals the running one, on every test day; one ledger left in the code; clock signal and calendar in use |
| B2 Orders and simulator | B1 | all 20 venue cases pass on the simulator; one place chooses orders, one place sends them |
| B3 Position engine | B1, B2 | the switch-on gate of R3 is passed; two exit owners left in the code |
| B4 Safety | B1 to B3 | every limit and every stop is forced once with a position open and once with an order in flight; the kernel decides nothing |
| B5 Feed and broker | B1 to B4, and the recording below | the 20 cases and the 4 for the stop at the broker pass on the real adapter with recorded messages; cuts, silence and late data handled as approved |
| B6 Session | B1 to B5 | 300 random kills without a difference; every start check forced to fail once; replay of a test day gives the same decisions |
| PAPER | B0 to B6 and the operator's list | the paper test list is done; then 300 orders over at least 10 sessions without a mismatch |
| LIVE, first step | PAPER, B7, and a strategy that passed TEST and FINAL | ends at L or after a number of trades fixed beforehand |

Until B5 exists, data states, halts and lost links are put in by the tests. Their record format is fixed in B1, so
B4 is not built against a guess.
Paper mode stays off until the end of B6. The platform refuses to start in it.

### The recording, before B5
B5 needs real broker and feed messages. A small separate tool records them: a few orders in the paper account and
one session of market data. It contains no platform code and no strategy, and it refuses any account that is not the
named paper account. The operator runs it. It can be built any time after B1.

### B7, data and strategy test

| Part | Needs | Content |
|---|---|---|
| a Data | B1 | stock rule, units, dated rules, quality record, then the fetch (operator's authorisation; the window 2026-07-23 to 2026-10-30 stays closed) |
| b Runs | B2 | one day with all stocks per run, measured speed, saved values |
| c Verdict | B3, B4 | the test rules of R6; account limits in the second step |

No strategy is judged before B4 is closed. Before that, fills, exits or limits would still change under it.
DESIGN days may be used for strategy design after B3.

### Pinned results move three times, not once
R2 and R3 said the pinned results move once. Each did so for its own change. In this order they move in B1 (prices, fees,
cost method), in B2 (fills) and in B3 (exits). Each move is one declared break, predicted before it is measured.
B4 to B6 may not move them, except on days that reach a limit.

### Paper and live
- The operator's list before PAPER: E, D and L; the separate computer; the second user name; the alert channels and
  the outside monitor; if the computer or network belongs to an employer, its rules.
- Before LIVE as well: IBKR's answer on the day-trading rule; the written procedure practised; one confirmed test alert.
- A change to orders, ledger, position engine, safety or kernel during PAPER starts the count of 300 orders and 10
  sessions again (APPROVED 2026-12-23; R2 asked this only after a mismatch).

### Time
What can be dated is the data, not the building. The strategy test for long only has enough days about mid-July 2027,
or early 2028 if trades on one day move together more (component 1). No date is given for the campaigns, because the
steps in them are not designed yet. The platform can be ready before a strategy is. Then PAPER runs with scripted
strategies, and LIVE waits. LIVE does not start with a scripted strategy.

### When the data work starts (option A chosen by the operator, 2026-12-23)
- Option A: two tracks. B7 a and b run beside B2 to B6, with one merge at a time and no file changed by both tracks
  at once.
- Option B: one track. B7 starts after B6.

## Component 4: lock and release (accepted 2026-12-23, option A)

Version 1.0 approved by the operator on 2026-12-23. At the operator's request a proof-review follows
(claude/feelies-production-review-R8-proof.md). The LOCK step waits for its result.

### Is it ready to lock? (rule 7 of the plan)

| Condition | Met? |
|---|---|
| Versioned contracts | yes: R2 to R7, version 1.0 at the lock |
| Every gap has a campaign | yes for the 174 findings of this review; the 48 older ones are placed in the first step of B0 |
| Later changes only by amendment | yes, rule below |
| No open question that could change an interface | yes, with one reservation |

The reservation: some contracts rest on how IBKR behaves, known only from its documentation. If the recording or PAPER
shows otherwise, the contract is amended, not worked around.

| Assumed of IBKR | If wrong |
|---|---|
| A stop and an exit in one one-cancels-all group cannot both fill | the stop at the broker is reopened (R5, component 3) |
| An order that must trade at once or not at all behaves as described | another way to limit an entry's price (R2, component 4) |
| With resubmission off, an order from an outage does not trade later | an order sent before an outage stays UNKNOWN until matched (already the rule) |
| The Halted tick arrives | another second source for halts (R5, component 4) |

Still open, but none changes an interface: E, D and L; the separate computer; alert channels; the exact stock rule; the
smallest edge worth having; measured values that replace assumed ones.

### Changing something after the lock
1. A change to a contract is a decision entry by the operator: what, why, which rules and findings it touches, new
   version number. The reason may not be a strategy's result.
2. Numbers follow the rule of R5, component 5, not this one.
3. A step that finds a contract cannot be built as written stops and reports. It does not choose its own reading.

### What goes into the repo (one docs step, called LOCK, no code)

| File | Change |
|---|---|
| docs/architecture/target/production/ (new) | the plan and R1 to R7 as they stand at the lock, with checksums |
| production/findings.csv (new) | the 174 findings: id, text, safety, campaign, state |
| position_engine/decisions.md | new entries from D-310: the lock; the earlier decisions that change (component 1); strategy results are no evidence for architecture; correction of D-309 item 6; read access to a pinned source snapshot |
| older design sheets | one line at the top: where production/ differs, production/ wins |
| .cursor/rules/exec-guardrail.mdc | version 11, for campaigns B0 to B7 |

Contract version 11 keeps from version 10: the merge gates, the time guard and CI watch, the never-list, the closed
window, stamps, the limit of 3 merged steps per chat. It adds: paper mode stays off until B6 is closed; no strategy
result as a reason; one merge at a time across both tracks; a broken version for each safety rule; the new plan and
ledger paths. It binds from the merge of LOCK.
The Project copies stay for reading. From the merge on, the repo is the record.
The files are handed over as one package with checksums. The operator saves it, the executor commits it unchanged.

### First steps after LOCK
1. B0, step 1: the 48 older findings.
2. B0, step 2, the first code change: PAPER refuses to start. Today nothing prevents it, and at this commit the
   platform is not safe in it (R4, R5).

### The path to main
Facts (RECORDED): main is at db472ce7, the merge of PR #249, so it holds the position engine and not campaign 14E.
PR #323 (draft, arch/exec to main) is also the way the check runs of arch/exec are started, so it can only be
merged if a new standing draft PR takes its place.
Rules for both options:
- arch/exec stays the branch where steps are merged.
- main changes only by a gated merge done by the operator: a full check run, all review threads answered, tiers 1 to 3
  green as far as they exist.
- PAPER and LIVE run only from a tagged version on main.
- To go back means to run the tag before. Not during a session with an open position.
The about 124 old branches on the remote have nothing to do with this. B0 lists them; the operator decides and
deletes.

### How often main changes (option A chosen by the operator, 2026-12-23)
- Option A: after each campaign. PR #323 is merged when B0 closes, then a new standing draft PR opens, and so on.
- Option B: once, when B6 closes, before PAPER.

### Not known from here
Whether PR #323 is still a draft, whether its last run on 025bd0be passed, and how many review threads are open. The
census at the start of the next chat reads all three.

## R7 summary (approved 2026-12-23)
Target, gap list and build order are fixed. The review found 174 gaps, 55 of them safety risks. The platform must not be
used in paper or live before B6 is closed. Nothing was built, run or fixed in this review. No statement is made
about any strategy.
