# Feelies production review: R6 proof and capacity

Source: the same snapshots as R1 (arch/exec 025bd0bec67821c005c07f0387c47467f2230808). Read, not run. One
exception: the list of gates was loaded as data to count its entries; no platform code was run.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. RECORDED = from a handoff.
PROPOSED = awaiting the operator. Paths are under src/feelies/ unless they start with tests/.

## R6 breakdown (all four components accepted; R6 CLOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Test plan | How is each approved rule proven, and which tests promise more than they check? |
| 2 | Data | How many usable days exist, how many are needed, and can they be fetched and stored? |
| 3 | Run time | Can the platform run that many days in a reasonable time? |
| 4 | An honest strategy test | What does a run save, and how is a verdict reached without fooling ourselves? |

## Component 1: the test plan (accepted 2026-12-23, option A)

### Sound, keep
- 5,706 tests passed at the last full run (RECORDED, T-29).
- Repeat runs give identical results, and pinned results move only by a declared change.
- The position engine tests include deliberately broken engines that must be caught.
- Limits on imports between engines are checked on every change.
- Tests that place broker orders are off by default.

### Findings

F-R6-1 (VERIFIED). Many tests, few of them where the live risk is. Of 4,570 test functions, 68 are in
tests/broker, 7 in tests/paper, and the live feed connection has one file with 7 tests, about idle signals and
stopping. What exists nearby: one test that broker order ids do not go backwards after a reconnect, one that an
order id is not sent twice after a kill (simulator), and one paper test that a reported feed gap stops the
platform (off by default). I found no test of the feed or broker connection actually dropping and coming back,
and none of a session restarted after a crash with a position open.
The number of tests says little about readiness for live trading.

F-R6-2 (VERIFIED). A gate counts as tested without a test of its own. Every gate in core/gate_registry.py gets
the same two test labels by default. One checks that the list is complete, the other that bad input is
refused somewhere. 19 of the 34 runtime gates have only these. RT.BROKER_STATE is one of them, and no code
enforces it (F-R4-14).

F-R6-3 (VERIFIED). Some names promise more than the test checks (extends F-R1-42).

| Test | Name says | What it checks |
|---|---|---|
| test_x9_kill_switch_activation_is_durable | survives | a list in memory |
| tests/conformance/test_reconciliation.py | books match | the order id journal after reopening the file |
| tests/conformance/test_recovery_determinism.py | recovery | reset and replay in one backtest process |
| tests/conformance/test_mode_parity.py | backtest and paper are equal | that the modes are chosen in one place in the code |
| test_partial_fill_then_cancel | partial fill | passes for any outcome (F-R2-36) |

F-R6-4 (VERIFIED). Some tests protect wrong behaviour. The fill at a better price for a resting order is locked
in (F-R2-17), and the broker tests use a status that IBKR does not list (F-R1-10). These tests must change
together with the code, as a declared change.

F-R6-5 (RECORDED). There is little time left in the standard check. The last two check runs took 1,107 and 765
seconds; the guard stops at 1,350. New tests cannot simply be added to the same job.

### Contract (APPROVED by the operator, 2026-12-23, with option A: broken versions for safety rules)

1. Every rule in R2 to R5 gets an id. A table links each id to its test. A rule without a test, or a test label
   that points to no test of that rule, fails the check. The default labels go.
2. A test must be able to fail. For every safety rule there is a deliberately broken version of the code that
   the test must catch.
3. A test name states what is checked. The five tests above are renamed or replaced.
4. A test never copies its expected value from the code it tests.
5. Four tiers:

| Tier | What | Time limit | When |
|---|---|---|---|
| 1 Fast | rules of single engines, 20 venue cases on the simulator | the present check job | every change |
| 2 Whole platform | venue cases on the broker adapter with recorded messages; scripted strategies; injected failures; restart tests | own job, 20 minutes | every change that touches engines 1, 7 to 10, 13 or the kernel |
| 3 Long | 3,000 random sequences; recorded in-sample days, twice; broken versions | nightly or before a merge of a campaign | |
| 4 Paper | real connection, scripted strategies, the paper test list, 300 orders over 10 sessions | days | before each stage |

6. The restart test kills the real process at random points, not a simulated reset, and compares the rebuilt
   books with the fill record. At least 300 kills without a difference (below 1% at 95% confidence, 3 / 300, if
   independent).

### What proves each contract

| Contract | Main proof | Tier |
|---|---|---|
| R2 order lifecycle, fill record | 20 venue cases plus the 4 for the stop at the broker, both venues | 1, 2 |
| R2 fees and costs | fee calculator against IBKR's published examples; one real statement in S2 | 1, live |
| R2 fill model | rules on hand-made tapes; strict, base and generous always together; truth only from live orders | 1, live |
| R3 position engine and books | existing battery, scripted strategies, random sequences, ledger rebuilt and compared | 1, 2, 3 |
| R4 feed states | recorded messages with cuts, silence, lateness and bad frames put in | 2 |
| R4 broker link and matching | recorded messages; pulled cable and killed gateway in paper | 2, 4 |
| R4 saved state and restart | random kills | 2, 3 |
| R4 session | start checklist with each check forced to fail; daily replay gives the same decisions | 2, 4 |
| R5 limits and stops | each limit and trigger forced on every order path, with a position and an order in flight | 1, 2 |
| R5 outside protection | manual procedure, second user name, alerts and monitor, practised | 4 |
| R5 market rules | halts, short days and dated rules on made-up days | 1, 2 |

### How far rule 2 goes (option A chosen by the operator, 2026-12-23)
- Option A: broken versions for safety rules only (orders, books, limits, stops, restart).
- Option B: broken versions for every rule.

Open points: the machine for tiers 2 and 3 (component 3); order of building the tests (R7).

## Component 2: data (accepted 2026-12-23, option A: about 40 stocks, 250 days; D-309 item 6 to be corrected)

External sources, read 2026-12-23: Massive pages on history per plan and its change log; IBKR and Cboe pages on
the round lot change. Trading days counted by Claude from a list of NYSE holidays. The entry counts from the
last campaign are used only to plan how much data is needed (alpha quarantine).

### What we have (RECORDED)
- 283 stock-days of 8 stocks, from 2025-11-24 to 2026-07-22. One stock-day is one stock on one day.
- 175 of them can be used, on 36 dates. The others lack the day before, which the regime engine needs.
- About 7 entries a day, 1.1 per stock-day (195 entries, 175 stock-days).
- Out-of-sample window 2026-07-23 to 2026-10-30: 71 trading days, unread.

### Findings

F-R6-6 (computed). The "250+ days" on record is too low for what it claims. D-309 item 6 says about 250 days are
needed to detect an IC of 0.05 with 80% power at 7 entries a day. At the usual two-sided 5% level:
- counting every entry as independent: 3,143 entries, so about 450 days;
- with the test that was really used (one IC per day, day-to-day spread 0.45 from the recorded 0.0885 over 26
  days): about 640 days.
250 days gives roughly even odds, not 80%. With the test that was used it detects an IC of about 0.08.
This does not change the outcome of 14E; it makes the next campaign larger. D-309 item 6 needs a correction.

F-R6-7 (documentation). The market data changed its meaning on 2025-11-03. From that day the size on a quote is in
shares; before, it was in lots of 100. On the same day the standard lot became smaller for stocks above 250
dollars (40 shares up to 1,000 dollars), so their best bid and ask include smaller orders. Our data starts
after that day. Older data differs for every stock in units, and for stocks above 250 dollars in content.

F-R6-8 (VERIFIED). The code does not know this. The normalizer takes sizes as they come, for any date. Older data
could make sizes 100 times too small, without a warning. Massive says it will rebuild its files in shares, but
not whether the REST quotes that we use are rebuilt.

F-R6-9 (INFERRED). One feed fact may be explained wrongly. feed.md F3 concludes that odd lots are in the best
price because quotes below 100 shares appear. Since 2025-11-03 such quotes are normal lots for stocks above 250
dollars. To be checked per stock and price.

F-R6-10 (VERIFIED). The previous trading day is found by skipping weekends only, not holidays (F-C22-9). The guard
against stock splits reads a list that is empty.

### How much is needed
Stocks move together, so 40 stocks do not give 5 times the information of 8. The table assumes 1.1 entries per
stock-day and a correlation r between entries on the same day (ASSUMED). Target: IC 0.05, 80% power, two-sided 5%.

| Stocks | r = 0 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| 8 | 357 days | 496 days | 636 days |
| 40 | 71 days | 225 days | 379 days |

More stocks help more than more days, but many days are still needed to see calm and stormy markets.

### How much can be had
- Massive: quotes and trades since September 2003 on the Stocks Advanced plan, unlimited calls.
- Days under today's rules, without the out-of-sample window: 179 (2025-11-03 to 2026-07-22) plus 36
  (2026-11-02 to 2026-12-22) = 215. The 250th is about 2027-02-12.
- 40 stocks x 250 days = 10,000 stock-days, 35 times today's cache. Download and disk use are not measured yet.
So 250 days are feasible. Today 35 are missing, and waiting supplies them in about seven weeks.

### Contract (APPROVED by the operator, 2026-12-23, with option A)

1. The stock list is fixed by a written rule before any data is fetched: price, volume and spread on a date
   before the sample starts. Stocks that later disappeared stay in. No stock is chosen by a strategy's result.
2. Whole consecutive days are fetched, from one day before the first test day. No gaps to fill later.
3. The calendar file from R4, component 4 replaces the weekend rule. Short days are kept and end early.
4. A dated table of data rules: units, lot sizes, tick sizes, fees. A day outside the table is refused.
5. Sizes are always stored in shares. A check compares typical sizes before and after every rule change.
6. Splits, dividends and symbol changes come from a source, not a hand-written list. An empty list refuses
   the run.
7. Every stock-day has a quality record: gaps, crossed quotes, halts, count against the exchange's volume. Limits
   are fixed beforehand; a day that fails is left out with its reason, for all strategies alike.
8. Raw data is kept as received, with checksums, so that a corrected reader does not need a new download.
9. The split into days for design, for testing and untouched days is fixed before the fetch (component 4).
10. Every fetch needs the operator's authorisation. The window 2026-07-23 to 2026-10-30 stays closed.
11. Days recorded live (R4) are kept as well, and compared with the history of the same day.

### How we get enough data (option A chosen by the operator, 2026-12-23)
- Option A: more stocks. About 40 stocks, 250 days, all under today's rules. Complete in February 2027.
- Option B: more history. The same 8 stocks, 500 to 640 days, mostly from before the rule change.

Open points: measured download time, disk use and run time (component 3); the exact stock rule (campaign design).

## Component 3: run time and machines (accepted 2026-12-23, option A)

### Measured (operator's PowerShell output, 2026-12-23)
- Cache: 284 files, 0.72 GB, 2.55 MB on average, largest 14.7 MB.
- Last campaign: 700 runs (2,800 files) between 2026-12-19 19:33:55 and 2026-12-20 10:39:09, so 15 h 5 min, or
  78 seconds per run. The runs went one after another. Any pause for a resume is included, so 78 s is an
  upper bound.
- Computer: 14 logical processors, 31 GB memory, 65 GB free of about 375 GB.

### What that means for 10,000 stock-days

| Item | Now | Remark |
|---|---|---|
| Disk, processed data | about 25 GB | at today's average file size; other stocks may differ |
| Disk, raw data kept as well | not known, perhaps as much again | leaves little of the 65 GB |
| One pass, one strategy, one after another | about 9 days | 10,000 x 78 s |
| The same with 8 runs at a time | about 27 hours | if they do not slow each other down |

A campaign needs several passes: base, higher costs, longer delays, comparison with plain exits. Four passes
take about 36 days one after another.

### Findings

Correction, 2026-12-23: the handoff of chat 23 records about 33 seconds per run. The 78 seconds therefore include
pauses. With 33 seconds, one pass takes about 4 days one after another, or about 11.5 hours with 8 at a time. The
target of one night is then close without any speed work, if 8 runs do not slow each other down and a run with
all stocks costs no more per stock. Both must be measured.

F-R6-11 (INFERRED). Most of the 78 seconds is not trading logic. The repo's own measurement is 42 microseconds
per event with 4 sensors (phase4_performance.md), so the large APP day with 266,754 events needs about 11 seconds.
The rest is starting a process, reading compressed text and checking, or waiting. It has not been measured
which.

F-R6-12 (VERIFIED). Every run starts from zero. One process per strategy and stock-day, and the same day is
read again for each strategy (p14e_t25.py, one runner per row). The whole day is held in memory as objects.

F-R6-13 (VERIFIED). One stock per run cannot test the approved limits. The limits on all positions together, on
the number of open positions and on the day's loss (R5) work across stocks. The runner narrows the platform to
one symbol. A run must contain all stocks of a day.

F-R6-14 (VERIFIED). Time grows with sensors: 136 microseconds per quote with 4, 335 with all 15.

F-R6-15 (difference to settle). The records say 283 stock-days; the folder holds 284 files. To be explained in
the next census before the cache is used again.

### Contract (APPROVED by the operator, 2026-12-23, with option A: a separate computer for paper and live)

1. The unit of a run is one day with all stocks and one strategy version. Days do not depend on each other,
   apart from saved inputs of the day before, so they can run side by side. Results over several days (loss since
   live started) are worked out afterwards, in order.
2. Target: one pass over 250 days and 40 stocks in one night (12 hours) on one computer, 8 days at a time. That
   allows about 35 seconds per stock-day, half of today's 78.
3. Data is read in pieces, not a whole day at once. 8 runs together stay below 24 GB of memory.
4. Measure first: before any speed work, one profile says where the time goes. Only then the largest part is
   improved. Results must stay identical, bit by bit.
5. Processed data is stored in a format that is quick to read, made from the raw files, with a checksum. Raw
   files go to a second disk.
6. At least 100 GB free before the fetch.
7. A run that is interrupted continues where it stopped; finished days are not repeated.
8. Speed for live trading: the busiest recorded minute, played at 10 times its speed, must be handled without a
   quote getting older than 2 seconds (the limit of R5, component 5).

### Which computer trades?
Live trading needs a computer that does not sleep, restart for updates, change networks or run heavy research.
IBKR names Windows sleep mode as a cause of lost connections.

### One computer or two (option A chosen by the operator, 2026-12-23)
- Option A: two computers. Research and long tests stay on this one. Paper and live run on a separate one that
  does nothing else, with its own power backup and a second internet path.
- Option B: one computer for everything, with research stopped during sessions.
If this computer belongs to an employer, its rules on private trading and software come first, in both options.

Open points: the kind of separate computer (at home or rented) and its cost, before paper starts (R7).

## Component 4: an honest strategy test (accepted 2026-12-23, option A: DESIGN, TEST and FINAL kept apart)

This component fixes the method. It says nothing about any existing strategy.

### Sound, keep
- Rules are fixed before results are read (evaluation.md), and changes to pinned results are predicted first.
- Every tried configuration is counted (config_counter.py; 5 so far).
- The statistics for luck from many tries (Deflated Sharpe) exist and ask for the number of tries.

### Findings

F-R6-16 (VERIFIED). The cross-validation adds no evidence for a strategy with fixed settings. research/cpcv.py
arranges results supplied by the caller; it trains nothing. In the end-to-end test the same results are used
for every split, so the 9 "paths" are 9 copies of one series. The minimum of 8 paths is then met without
8 different answers. It has meaning only if settings are fitted again in each split.

F-R6-17 (RECORDED in evaluation.md). One day's result is mostly chance. Moving the decision times by one to ten
seconds changed one day's net result from -74.99 to +106.13. No test of a strategy uses this yet.

F-R6-18 (VERIFIED). A saved run cannot explain itself. It holds signals, orders, answers, risk decisions, traces
and closed positions, but no feature values (tools/exec/p14e_runs.py, STREAMS).

F-R6-19 (VERIFIED). The thresholds for moving on are too easy and measure the wrong thing. promotion/evidence.py
asks for 5 days of paper and a paper profit between 0.6 and 1.2 of the backtest. Paper fills are simulated (R2),
so paper profit proves nothing, and 5 days are too few to know it. Going to full size asks for 10 live days.

F-R6-20 (computed; corrects my date in component 2). 250 days in total are complete in February 2027. But days used
to design a strategy cannot also test it. With the split below, 155 test days exist today and 225 on about
2027-04-06.

### Contract (APPROVED by the operator, 2026-12-23, with option A)

Three sets of days:

| Set | Days | Use |
|---|---|---|
| DESIGN | the first 60 days (2025-11-03 to 2026-01-29) for all stocks, and everything already seen of the 8 old stocks up to 2026-07-22 | free: look, try, change |
| TEST | 2026-01-30 to 2026-07-22 (119 days) for the new stocks; from 2026-11-02 for all stocks | read once per strategy version; every reading counts |
| FINAL | 2026-07-23 to 2026-10-30 (71 days), all stocks | opened once, for a version that has passed TEST, on the operator's authorisation |

The 8 old stocks and the new ones share the same market days, so TEST is not fully unknown for a strategy that
was shaped by the old stocks. This is stated with every result.

1. Before TEST is opened, a sheet is committed: the mechanism, who is on the other side, the measured quantity, the
   exact rule, the settings, the stocks, the smallest edge worth having, what would prove it wrong.
2. One main measure: the net result per trade in bps of the position, after billed fees and allowances (R2), with the
   engine's exits. All trades of a day are combined into one number; the test is made over days. IC is a help for
   design, not the verdict.
3. TEST is read only when enough days exist to see the smallest edge with 80% power. The number is worked out from
   DESIGN before the reading.
4. A version passes TEST when all hold:
   - the lower end of the one-sided interval is above zero. The k-th version to read TEST is tested at the level
     5% / (k x (k + 1)): 2.5%, then 0.83%, then 0.42%, and so on. All levels together never exceed 5%, however
     many versions follow. The first level matches the 225 test days worked out above; later ones need more;
   - the average stays above zero with 1.5 x costs, and with 2 x delay;
   - for passive orders also under STRICT, BASE and GENEROUS;
   - the average over ten small shifts of the decision times (1 to 10 seconds) is above zero, and at least 8 of
     the 10 are;
   - no single day and no single stock gives more than a quarter of the total;
   - it is better than the same strategy with a plain time-only exit, or the engine's exits are not claimed to
     help (R3, component 4).
   Reported beside it: calm and stormy days, tight and wide spreads. If only one group is positive, the
   strategy is limited to that group and counts as a new version.
5. FINAL confirms: the average is above zero after costs, and inside the interval found in TEST. 71 days are too few
   to prove a small edge alone (they detect an IC of about 0.09), so FINAL can stop a strategy, not prove it.
6. No repair after TEST. A changed strategy is a new version and is counted. A failed FINAL ends the idea.
7. Results stay hidden until all runs of a list are complete and checked, so nobody stops early on a good
   number.
8. Cross-validation is used only when settings are fitted, with a new fit in each split.
9. A run also saves: feature values at each decision, the forecast, the reason for every refusal, quotes at decision
   and arrival, the middle price at fixed times after, and the versions of code, data and settings. A single
   trade can then be explained without a new run.

After the strategy test:
10. Paper proves operation, not profit: the condition of R2 (300 orders, 10 sessions, no mismatch).
11. The first live period measures costs and fills against the model. It cannot prove a small edge either. It ends
    at L (R5) or after a number of trades fixed beforehand.
12. The promotion thresholds in the code are replaced by these rules.

### How the days are divided (option A chosen by the operator, 2026-12-23)
- Option A: three separate sets, as above.
- Option B: all days for both, with cross-validation and a correction for the number of tries.

Open points: the smallest edge worth having and the stock rule (campaign design); the interval method in detail
(campaign design, before any reading).

## R6 summary

Correction found in R7, component 1: the April 2027 date assumes long and short trades. The first live step is long
only (R5, component 4). See claude/feelies-production-review-R7.md, conflict 3.

Every approved rule gets a test that can fail. Data for an honest test is within reach: 250 days in total in
February 2027, about 225 test days in April 2027. One pass must run in one night. A strategy is judged once, on
untouched days, by its net result.
Exit gate "250+ usable days is feasible, or the shortfall is stated": met. The shortfall: today 215 of 250 days, and
155 of about 225 test days; if entries on one day move together more than assumed, about 380 days are needed.
Limits: read, not run. The 78 seconds include possible pauses. Correlation between entries is assumed.
Building the platform (R7) and waiting for days can happen at the same time.
