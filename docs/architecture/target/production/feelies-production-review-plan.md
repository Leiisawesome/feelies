# Feelies production review: plan framework

Version 1.0, 2026-12-23. R0 LOCKED: sections 1, 2 and 7 approved by the operator on 2026-12-23.
Changes to them need a recorded amendment and a new version. Sections 3 to 6 are the working
framework; section 5 is unverified input until R1 checks it.
Holding record until R7, when the locked result goes into the repo in one docs rung.
Status words: RECORDED = read in an earlier design chat or handoff, not re-checked in code.
PROPOSED = Claude's proposal, awaiting the operator.

## 1. Objective (LOCKED 2026-12-23)

Lock an architecture on which Feelies can trade real money at small size, with the
backtest, paper and live systems running the same decision code.

Stages the architecture must support:

| Stage | Meaning | What it proves |
|---|---|---|
| S0 | Honest backtest | Decision logic and accounting are right |
| S1 | Paper | Feed, order handling, recovery and reconciliation work |
| S2 | Live, minimum size, few symbols | Real fills and costs match the model |
| S3 | Live, scaled | Out of scope for this review |

The review designs for S2. It does not build anything, and it does not claim any alpha is ready.

## 2. Rules for the whole review (LOCKED 2026-12-23)

1. Alpha quarantine. No alpha P&L, IC, entry count or feasibility result is evidence for an
   architecture decision. Alphas are fixtures. Scripted test alphas supply the traffic.
2. Code decides what exists. Older sheets, chats and this document are claims to check.
3. Judge by contracts and invariants, never by an outcome that can be tuned.
4. Record defects, do not fix them during the review. A danger to live trading is flagged at once.
5. One phase at a time, one component per turn. The operator opens the next.
6. The out-of-sample window 2026-07-23 to 2026-10-30 stays unread.
7. "Locked" means: versioned contracts, no open question that could change an interface, every
   gap assigned to a campaign, and later changes only by recorded amendment.

## 3. Four traces used in every phase

Each phase follows the same four orders through the system, once with the simulator and once
with the broker. A step that exists on only one side is a finding.

- A. Market entry, filled in full, then a normal exit.
- B. Passive entry, partly filled, then cancelled.
- C. Price gaps through the stop while another exit is already working.
- D. Connection lost with a position open and an order in flight, then restart.

## 4. Phases

| Phase | Question | Output | Exit gate |
|---|---|---|---|
| R0 Charter | What does production mean, and what counts as evidence? | Sections 1 and 2 locked | Operator approves |
| R1 As-built map | What do the 13 engines do today, and who owns each fact, decision and order? | Ownership map; differences from the contract sheets; the four traces as they run now | Every claim cites printed code |
| R2 Orders and fills | Can the simulator and the broker sit behind one contract, with the rest of the system unable to tell which it has? | Order lifecycle contract; fill and cost model contract; list of model assumptions and how each could be measured | Traces A to C work on paper on both sides |
| R3 Position engine | Does one owner decide every strategy exit, and does it survive partial fills, rejects and late reports? | Progress against the approved design; exit ownership table; scripted-alpha test design | No exit has two owners or none |
| R4 Live operation | Can the system lose its connection or restart without a duplicate order or a wrong position? | Feed, order journal, recovery and reconciliation contracts | Trace D works on paper |
| R5 Safety | What stops trading, who can trigger it, and does it work when other parts have failed? | Limits, kill switch, borrow and short-sale rules, operator controls | Every stop has a trigger, an owner and a test |
| R6 Proof and capacity | How is each contract tested, and can the platform run enough data for an honest alpha campaign? | Test plan per contract; data and run-time targets | 250+ usable days is feasible, or the shortfall is stated |
| R7 Lock | What is the target, and in what order is it built? | Locked architecture, gap register, campaign order, release path to main | Operator locks |

Order: R0, R1, R2, R3, R4, R5, R6, R7. R2 comes before R3 because the position engine consumes
fills. R6 depends only on R1 and can move earlier if a phase is waiting on a census.

## 5. Inputs already on record

### Position engine (R3)
- RECORDED: a 13th engine was approved in phase 14, with risk cut back to safety exits and veto,
  the mark rail in engine 7 and an exit policy per alpha.
- RECORDED: five campaigns were set out: spec pack, feed health, mark rail, engine built dark,
  then consolidate and switch on. Feed health was moved to the paper/live track.
- RECORDED: the engine ran on a real day (APP 2026-03-26, step P-99a): no unexplained exits, two
  identical runs. Step P-99b pinned a reference result.
- RECORDED: the build refuses the position engine in paper and live by design.
- RECORDED: no switch-on (D-309). The 14E engine arm was not run, so calibrated, multi-day,
  multi-symbol behaviour is untested.
- To check: whether legacy stop, trailing, age, session and hazard exits still have their own owners.

### Orders and fills (R2)
- RECORDED (chat 18): market mode has no limit-order path. It fills every order as a market order
  and clamps the price to the limit, so a passive trim can receive a price improvement that the
  simulator invents. 14E avoided this by forcing market orders in both arms.
- RECORDED (chat 18): the stop surcharge is chosen by the exit reason on the order. A real venue
  never sees that reason. Candidate finding: intent leaks into the fill model.
- RECORDED (phase 14 chat 1): passive queue position is a fixed 200 shares and the fill chance is
  capped at 0.5. Where those numbers came from is unknown.
- SETTLED in R1: the passive fill-timing bug in the project notes does not exist at 025bd0be; both
  passive paths skip events from before the order is live.
- RECORDED (August): no passive fill sequence is pinned by a regression baseline.
- RECORDED (chat 24): an alpha cost floor and a platform cost gate act in series. Question: who
  owns cost?

### Live operation (R4)
- CORRECTED in R1: only BACKTEST and PAPER modes exist. An Interactive Brokers adapter exists. There
  is no live mode.
- RECORDED (August): mode differences leaked outside the execution backend in 24 places. Current
  state: component 4.
- CORRECTED in R1: a durable journal of submitted orders now exists and is installed in PAPER.
- RECORDED (phase 14 chat 1): the per-symbol gap check would fire on most real quotes and flatten
  positions in paper and live. The fix was deferred to the paper/live track. Treat paper and live
  as unsafe until this is checked.

### Other
- R1: regime-gate settings are literals that cannot read alpha parameters, so the two can drift.
- R1/R4: holiday handling (F-C22-9), horizon grid ownership, risk-model provenance, mutable
  containers in events, open boundary reviews B2 to B5.
- R6: saved runs hold no feature or sensor values; about 250+ usable days are needed to detect an
  IC of 0.05 at about 7 entries a day (D-309 item 6).

## 6. A limit to plan for

No backtest can prove the passive fill model, because our own order changes what happens and L1
does not show the queue. Paper fills are also simulated. Only small real orders can measure it.
So R2 must define what is recorded per live fill, and R7 must place that measurement in the
campaign order. Spending money on it is a later operator decision.

## 7. Working defaults (LOCKED 2026-12-23)

- Review records stay in this Project until R7, then land in one docs rung with a new contract.
- One decision log: decisions.md continues from D-310.
- The alpha quarantine is in force now and becomes a decision entry in that rung.
- PR #323 stays draft. The route to main is decided in R7.
- The confirming census PR1-0 and the tooling review run after R0 locks and before R1 starts.

## 8. Open for the operator

Nothing open for R0. Decided 2026-12-23: the target is stage S2 (live, minimum size, few symbols,
after a paper stage).

## 9. Status

| Item | Status |
|---|---|
| R0 Charter | LOCKED 2026-12-23 |
| Confirming census PR1-0 | passed 2026-12-23: every expected value matched at 025bd0be; 10 evidence files match the INDEX |
| Tooling review | done 2026-12-23, section 10 |
| R1 As-built map | CLOSED 2026-12-23; component 1 accepted (option A: R2 to R5 design the kernel cut); component 2 accepted (one durable fill record, all position books derived from it, checked against the broker); component 3 accepted (one order gateway; one strategy per symbol in S2); component 4 accepted (the simulator is only a venue; both venues pass one test set); component 5 and the R1 summary accepted (claude/feelies-production-review-R1.md) |
| R2 Orders and fills | CLOSED 2026-12-23; component 1 accepted (order lifecycle contract; a stop waits for a working exit to close); component 2 accepted (price, billed fees and allowances kept apart; allowances outside the account, inside every research verdict); component 3 accepted (one simulator, fills from real volume, a passive result must hold under strict, base and generous settings); component 4 accepted (engine 9 alone chooses orders; S2 starts with orders that trade at once or not at all); component 5 accepted (20 cases on both venues; then 300 paper orders over at least 10 sessions with no mismatch before the first live order) (claude/feelies-production-review-R2.md) |
| R3 Position engine | CLOSED 2026-12-23; component 1 accepted (the engine sets a target of zero, engine 9 alone retries); component 2 accepted (every strategy uses the engine; engine 13 owns strategy exits, engine 8 safety exits; S2 runs signal strategies only); component 3 accepted (one ledger fed only by the fill record, totals derived); component 4 accepted (switch-on by scripted strategies only; D-17 amended, the profit bar moves to each alpha before live) (claude/feelies-production-review-R3.md) |
| R4 Live operation | CLOSED 2026-12-23; component 1 accepted (feed and symbol health states; feed down: stop entries, short grace time, then close all); component 2 accepted (link states, matching with the broker, an account used only by Feelies, a person decides on unexplained differences); component 3 accepted (one session log written before acting; after a crash the platform manages open positions but opens nothing until a person allows it); component 4 accepted (three modes that differ only in data source, order destination and clock; automatic start checklist; fixed ending; live switched on one day at a time) (claude/feelies-production-review-R4.md) |
| R5 Safety | CLOSED 2026-12-23; component 1 accepted (dollar limits in two layers; daily loss limit in two steps); component 2 accepted (one ladder of four levels; the emergency stop closes positions, RT.KILL_SWITCH amended); component 3 accepted (phone alerts, outside monitor, watchdog, manual procedure, a stop resting at the broker; R2 component 1 rule 7 and component 4 amended for it); component 4 accepted (two halt sources; first live step trades long only); component 5 accepted (starting values, dollar limits follow from the day's loss limit; the three amounts E, D and L are still to come from the operator before paper starts) (claude/feelies-production-review-R5.md) |
| R6 Proof and capacity | CLOSED 2026-12-23; component 1 accepted (a test per rule, broken versions for safety rules, four tiers); component 2 accepted (about 40 stocks over 250 days under today's data rules; the "250+ days" of D-309 item 6 is too low and gets a correction); component 3 accepted (one run is one day with all stocks; one pass in one night; a separate computer for paper and live); component 4 accepted (net result per trade over untouched days; DESIGN, TEST and FINAL kept apart) (claude/feelies-production-review-R6.md) |
| R8 Proof-review of version 1.0 | method approved 2026-12-24 (option A); book written (claude/feelies-production-book.md); round 1 done: version 1.0 does not pass, 64 design problems (35 SAFETY) in groups A to F and 13 new code findings (187 in all, 67 SAFETY); repair A approved (exits always possible; an unanswered FREEZE ends in CLOSE ONLY 15 minutes before the close); repair B approved (further exit attempts only after the broker confirms the quantity; a position without a confirmed stop at the broker is closed after 30 seconds); repair C approved (end of day 10 minutes earlier; unanswered alert: close all after 15 minutes; a position open after the close is sold at the next open); repair D approved (a restart needs no person; a damaged log with positions open means CLOSE ONLY); repair E approved (one event table; a suspicious quote must be confirmed before it triggers a stop); repair F approved (one verdict for a strategy with its exits); book version 1.1 written; round 2 done: 36 design problems left (10 SAFETY), 19 new code findings (206 in all, 74 SAFETY); repairs G1 to G36 approved, FREEZE removed, stop rule relaxed (claude/feelies-production-review-R8-round2.md); book version 1.2 written; round 3 done: 27 problems (12 SAFETY), most of them where control changes between platform, CLOSE ONLY and person; that part checked by a model (claude/feelies-handover-model.py); repairs H1 to H27 and option A approved (claude/feelies-production-review-R8-round3.md); book version 1.3 written; last check done: all 27 repairs are in, but 10 new points (2 SAFETY), so version 1.3 was not locked; repairs J1 to J10 approved and book version 1.4 LOCKED by the operator on 2026-12-24 (claude/feelies-production-review-R8-last-check.md); R8 CLOSED; next is the LOCK step in the repo (R7, component 4), with the book, R8 and 206 findings added, prepared in chat 2 (claude/feelies-production-review-chat-2-handoff.md) (claude/feelies-production-review-R8-round1.md) |
| R7 Lock | CLOSED 2026-12-23, version 1.0 approved; component 1 accepted (the target; four conflicts settled; strategy verdict on all trades, then checked with account limits); component 2 accepted (174 findings in campaigns B0 to B7; old parts are removed in the campaign that replaces them); component 3 accepted (B0 to B6 in order, the data work beside them; any change to orders, books or safety restarts the paper count); component 4 accepted (one docs step LOCK, contract version 11, main changes after each campaign) (claude/feelies-production-review-R7.md) |

## 10. Tooling review, 2026-12-23

Source: grok.com/product/build/changelog (official; page updated 2026-12-20). Latest entry is
Desktop 3.35, 2026-12-16: no release since the previous review. Installed version: 3.35.11
(build date 2026-12-18; operator's About screen, 2026-12-23).
Nothing adopted.

| Feature (release) | Loop problem | Risk | Fit |
|---|---|---|---|
| Agents use the app's company proxy (3.34); proxy re-read after a network change (3.35) | F-C24-1, network intermittent | Link to F-C24-1 is a hypothesis | watch; compare with the installed version |
| A PowerShell hook exiting with code 2 blocks the action (3.34) | guard.ps1 enforcement | On an older version the guard might not block | version condition met (3.35.11) |
| Rules .mdc files load by frontmatter (2.0.13) | Standing contract loading | Contract may not load by itself; prompts already order it read | watch |
| Carried: Hooks Execution Log (3.35) | Evidence for hook-block STOPs | low | adopt-candidate, operator decides |

## 11. R1 breakdown (PROPOSED 2026-12-23)

| # | Component | Question |
|---|---|---|
| 1 | Engines and events | Which code belongs to which engine, and who publishes and reads each event? |
| 2 | Facts | Who writes positions, marks, costs, session and regime state? Any fact with two writers? |
| 3 | Decisions | Who can open, close, size, veto or block a trade? |
| 4 | Traces | How do orders A to D run today in backtest, and where do paper and live differ? |
| 5 | Differences | Where does the code differ from the 12 contract sheets and the position engine design? |

Decided by the operator, 2026-12-23: for this review Claude reads a source snapshot pinned to
025bd0be (zip sha256 DFA0206A...920B). Read-only; every finding cites file and line; the executor
still does all edits and test runs. Record in the playbook at the next version bump.

## 12. Chat 2 record (step LOCK), 2026-12-24

Census PR2-0 passed: every expected value matched at 025bd0be; 10 evidence files match their reported hashes. Operator reads
matched: 120 heads, arch/exec 025bd0be, main db472ce7, no exec/*, only PR #323 open (draft, mergeable); run 50759844662 on 025bd0be
success; 9 review threads on #323, 7 unresolved.
Cache: 284 day files, none dated in the closed window.

Decided by the operator, 2026-12-24 (option A on all four):
1. LOCK is split: LOCK-1 brings the documents, LOCK-2 only the contract, version 11 (contract version 10, lines 9-10).
2. The test counts (5706 / 44 / 2) are confirmed by LOCK's pre-capture; a difference is a STOP.
3. The corrections of D-309 also name items 5 (F-C23-4 closed) and 7 (#323 stays draft).
4. LOCK is recorded in the 14E plan and ledger until version 11 binds.

Tooling review 2026-12-24: installed Grok Build 3.36.4 (3.35.11 before). The official changelog (page updated 2026-12-20) has no entry
for 3.36. The guard hook logged all census commands as allowed on 3.36.4; its deny path is not yet proven on that version. Nothing adopted.
F-C24-1 is wider than the executor: git to github.com port 443 also failed once in the operator's shell while gh worked.

Decided by the operator, 2026-12-24: the 7 unresolved review threads of #323 join the 48 older findings in B0, step 1 (55 in all);
findings.csv stays at 206. Side finding for B0: ci.yml line 79 sets Python 3.13, the contract and the local environment use 3.12.
Probe PR2-1 passed 2026-12-24: on Grok Build 3.36.4 the guard hook blocks git push (guard.log 11:17:06, deny).
LOCK component 1 approved 2026-12-24: claude/feelies-production-findings.csv, sha256
8295cad6c6f99a4ea4b0a077d36e6e593a34ba2445ce897da6331c733627c584. Wording still to be compared with R1 to R8 by script (component 5).
LOCK component 2 approved 2026-12-24: claude/feelies-LOCK-1-decision-entries.md (D-310 to D-316), sha256
7a57dfaa0276dec82f3754b3f959b3662099d72113322cc57296c8abafd46bd2; with option A of D-315 (source snapshots for B0 to B7). The
prediction for LOCK-1 is added in component 5.
LOCK component 3 approved 2026-12-24 as sha256 28d39bdbcc71bb21e8adcfbac7726336f1673547ca694dbddb70f838730ff3e0, with
claude/feelies-LOCK-2-decision-entry.md (D-317). One addition approved 2026-12-25: a finding about a record is closed by a D-entry;
claude/feelies-contract-v11.mdc is now sha256 ba5a8fc7d78b6acd6b805d76b79d376a7628568efe2a9d7065d80a3b114ac1f5 (312 lines).
LOCK component 4 approved 2026-12-25: claude/feelies-build-plan.md, sha256
d41b0e1b392a08411c7e551ad12c18341fc632935436ab33f78ed74527ee7a9b, and claude/feelies-LEDGER_PROD.md, sha256
7c4b9b6e9c94f578a08fb5360e326bc9f8a9795e7a88ba32858e158d70fb7f58. B0 keeps the approved order: B0-1, B0-2, B0-3.
This page is frozen here for LOCK-1. From the merge of LOCK-1 on, the repository is the record.
