# Build plan, campaigns B0 to B7

Status: B0 open. Binds from the merge of LOCK-2 (D-317).
Text to build from: feelies-production-book.md, version 1.4 (D-310). Gaps:
findings.csv. Ledger: docs/architecture/target/out/exec/LEDGER_PROD.md.
Decisions: docs/architecture/target/position_engine/decisions.md. Contract:
.cursor/rules/exec-guardrail.mdc. "Rule" means a rule of the book by its id.
LOCK-1 and LOCK-2 are recorded in phase14e_calibration.md and LEDGER_14E.md.

## State

- Integration branch arch/exec, protected branch main. Standing integration PR:
  #323 until B0 closes (D-316).
- PAPER and LIVE are off until B6 is closed (PAP-1).
- The window 2026-07-23 to 2026-10-30 is unread and stays so until FINAL.
- Configuration counter N = 5.

## Campaigns

A campaign gets its rungs when it is opened: the operator approves them before
its first spec commit. Until then only content and exit are fixed.

| Campaign | Content | Needs | Findings | SAFETY |
|---|---|---|---|---|
| B0 | groundwork; PAPER and the closed window blocked in code | LOCK-2 | 21 | 0 |
| B1 | records, ledger, log, clock signal, calendar | B0 | 29 | 5 |
| B2 | orders, simulator | B1 | 46 | 7 |
| B3 | position engine, safety stop, end-of-day flatten | B1, B2 | 29 | 10 |
| B4 | limits, ladder, rest of the kernel cut | B1 to B3 | 38 | 21 |
| B5 | feed, broker, broker stop | B1 to B4, the recording | 33 | 23 |
| B6 | session, restart, watchdog, alerts, CLOSE ONLY | B1 to B5 | 17 | 9 |
| B7 | data, runs, strategy verdict | a: B1; b: B2; c: B3 and B4 | 29 | 0 |
| Later | short selling; portfolio strategies | after the first live step | 5 | 2 |
| Total | | | 247 | 77 |

Brought up to date in B0-1: 206 findings of the review, 38 older ones and three
tooling findings (D-318). Closed rows stay in the count.

Exit of each campaign, besides no OPEN row of its own in findings.csv:

- B0: every rule of the book has an id and a test, or the campaign that brings
  it; the 206 findings and the 67 older ones are placed (D-318); main merged.
- B1: the ledger rebuilt from its saved entries equals the running one on every
  test day; one ledger left in the code; clock signal and calendar in use.
- B2: venue cases 1 to 20 pass on the simulator; one place chooses orders, one
  place sends them.
- B3: the switch-on gate SWI-1 is passed; two exit owners left in the code.
- B4: every limit and event of section 17 simulated, with a position open and with
  an order in flight; the kernel decides nothing.
- B5: venue cases 1 to 24 pass on both venues, the adapter with recorded messages;
  events marked B5 are real.
- B6: 300 kills without a difference; every start check forced to fail; a replay
  gives the same decisions; events marked B6 are real; TST-7 against the real
  programs.
- B7: sections 22 to 24 of the book.

Every campaign close: tiers 1 to 3 green as far as they exist, all review threads
answered, main merged by the operator (REL-1), findings.csv and ledger agree.

Fixed first steps and side work:

- B1, B2, B3: each move of a pinned result is one declared break with its own
  D-entry (BLD-3).
- Between B1 and B5: the recording tool (BLD-1). No platform code, no strategy;
  it refuses any account but the named paper account. The operator runs it.
- B4, first step: read the code for loading and promoting strategies. B7, first
  step: read the code for features and research (BLD-5).
- Two tracks: B7 a and b run beside B2 to B6 under BLD-4. The order between the
  tracks is decided when B7 a opens.

## Ladder

| Rung | Stage | Lands | Gate | Parity |
|---|---|---|---|---|
| B0-1 | groundwork | DONE (merged e282d6fd438ad4b3b3e7e2a27a56e6bc788b06f3, PR #345). The 67 older findings (D-318) read in full: each gets a campaign and a row in findings.csv, or is closed with a reason in older-findings.csv. Closes F-R3-22 and F-R6-6 by reference to D-312 and D-313. | operator | hold |
| B0-2 | safety | open. PAPER refuses to start (PAP-1). | operator | hold |
| B0-3 | safety | open. No download by itself; the closed window refused by the loader (RDY-6). Closes F-R8-21. | operator | hold |
| B0-4 | tooling | open. The ledger tests cover LEDGER_PROD.md. Closes PR323-4780549748. | operator | hold |
| B0-5 | tooling | open. Rule table: each of the 234 rules with its test or campaign, checked by a test (TST-1). | operator | hold |
| B0-6 | tooling | open. Honest test names. Closes F-R1-42, F-R6-3. | operator | hold |
| B0-7 | tooling | open. Gate list: a gate that nothing enforces is shown as such; the default labels go. Closes F-R1-43, F-R6-2. | operator | hold |
| B0-8 | tooling | open. Test tiers and their CI jobs (TST-4); time left in the check job; Python 3.13 in ci.yml line 79 against 3.12 in the contract; the two tests that need temp on the drive of the repository; AGENTS.md line 13. Closes F-R6-1, F-R6-5, F-C16-12, F-LOCK1-1, F-LOCK2-1. | operator | hold |
| B0-9 | tooling | open. G40 reopened: a check that measures ownership and includes the kernel, expected to fail until B4. Closes F-R1-3, F-R1-45. | operator | hold |
| B0-10 | tooling | open. Hook guard: three ways a forbidden command gets through, two harmless commands blocked; proven through the live runner first (contract, Hooks). Closes PR323-4810927111, PR323-4810927113, PR323-4810927120, F-C17-1, F-C17-2. | operator | hold |
| B0-C | close | open. Closes F-C24-1 with its cause or with a decision; list of the old remote branches for the operator; playbook 1.5; #323 merged into main; new standing PR. | operator | hold |

B0-1 to B0-3 run in this order. B0-4 to B0-10 may change places. B0-C is last.

## Rows in full

Only the next rungs. A row is completed at its design and approved before its spec
commit. FILES marked "at least" are not final.

STEP:             B0-1 Older findings placed
CLOSES:           F-R3-22, F-R6-6
PROBLEM:          60 rows of P-14E_findings_register.csv are open, not 48: the 12
                  carried into campaign 14E were never closed (D-318). 7 review
                  threads of PR #323 are unresolved. Together 67.
FILES:            findings.csv; older-findings.csv (new: all 67, with text, source,
                  disposition, campaign or reason); decisions.md; build-plan.md;
                  LEDGER_PROD.md; two captures (7)
OTHER TRACK:      none open (BLD-4)
BLAST RADIUS:     local
VALIDATED BY:     none, docs only; a script checks 67 ids, none missing or twice
BASELINE IMPACT:  hold
DELETES:          none
NET DELTA:        no module, no public symbol
ROLLBACK:         git revert -m 1 <merge>
STATUS:           DONE (merged e282d6fd438ad4b3b3e7e2a27a56e6bc788b06f3, PR #345)

STEP:             B0-2 PAPER refuses to start
CLOSES:           rule PAP-1; no row of the 206
PROBLEM:          Nothing prevents PAPER from starting. bootstrap.py builds the
                  feed and the broker connection when mode is PAPER (_create_backend,
                  branch at 1100); scripts/run_paper.py checks only that the mode is
                  PAPER (196). At this commit the platform is not safe in it.
FILES:            at least src/feelies/bootstrap.py, scripts/run_paper.py,
                  scripts/run_paper_soak.py, tests/bootstrap/test_paper_branch.py,
                  tests/scripts/test_run_paper.py
BLAST RADIUS:     platform-wide (safety control)
VALIDATED BY:     a test that starts PAPER as the script does and expects a refusal
                  before any connection object exists; a broken version without the
                  refusal must be caught
BASELINE IMPACT:  hold
DELETES:          none
NET DELTA:        one check; no setting that lifts it
ROLLBACK:         git revert -m 1 <merge>
STATUS:           open. To decide at its design: where the refusal sits. Candidate:
                  build_paper_backend in execution/paper_backend.py. The tests in
                  test_paper_branch.py replace that function by stubs, so they
                  would pass and no switch around the refusal is needed. Its own
                  tests (tests/execution/test_paper_backend.py) must be read first

STEP:             B0-3 No download by itself; closed window refused
CLOSES:           F-R8-21
PROBLEM:          ingest_data (harness/backtest_runner.py 311) downloads a day that
                  is not cached, a cached day that can not be loaded, and every day
                  with --no-cache. Nothing refuses 2026-07-23 to 2026-10-30, neither
                  there nor in storage/disk_event_cache.py nor in
                  ingestion/massive_ingestor.py.
FILES:            at least src/feelies/harness/backtest_runner.py,
                  src/feelies/harness/backtest_cli.py,
                  src/feelies/storage/disk_event_cache.py,
                  src/feelies/ingestion/massive_ingestor.py,
                  tools/exec/p14e_fetch.py, .github/workflows/ci.yml, tests
BLAST RADIUS:     platform-wide (safety control; CI fetch path)
VALIDATED BY:     a missing day, an unreadable day and --no-cache each raise and no
                  client is built; each date of the window is refused on read and on
                  fetch; a broken version of each must be caught
BASELINE IMPACT:  hold
DELETES:          the silent download
NET DELTA:        an explicit fetch switch that only the authorised fetch and the
                  operator-dispatched CI step use
ROLLBACK:         git revert -m 1 <merge>
STATUS:           open. ci.yml calls ingest_data for an authorised fetch and must
                  keep working. A change to the event cache key is not intended

## Open (operator)

- Before TEST or PAPER, whichever comes first: E, D and L.
- Before PAPER: the separate computer; a second IBKR user name; alert channels and
  outside monitor; an employer's rules if its equipment is used (PAP-3).
- Before LIVE: IBKR's answer on the day-trading rule; the page for closing by hand
  practised; one confirmed test alert (PAP-4).
- Any time: the 118 old remote branches; the Hooks Execution Log.
