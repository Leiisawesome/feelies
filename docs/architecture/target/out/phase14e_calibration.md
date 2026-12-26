# Phase 14E: calibration and evaluation (gate for campaign 15)

Status: setup (stage 1). Bar: docs/architecture/target/position_engine/evaluation.md
section 4 (lines 145-173 at d26fd6ea), registered before any engine-on result. On
failure campaign 15 does not start: fix the engine or the calibration, never the bar.

## State (D-260)

- Integration branch: arch/exec. Protected: main.
- Plan: this file. Ledger: docs/architecture/target/out/exec/LEDGER_14E.md from
  T-18; T-16 and T-17 are recorded in LEDGER.md under contract version 8.
- Decisions: docs/architecture/target/position_engine/decisions.md (one D-id space).
- Findings: a generated 14E register (T-18).
- Contract: .cursor/rules/exec-guardrail.mdc, version 9 from T-17.

## Data (D-259)

- Universe: APP, CROX, DIOD, ENSG, MLI, OLN, PCTY, RMBS.
- In-sample, calibration only: every cached day whose manifest has
  ingestion_health HEALTHY and event_count > 0; the list is generated, never
  hand-picked.
- Embargo: 2026-07-23 to 2026-07-31, never used.
- Out-of-sample, evaluation only: every regular session from 2026-08-03 to
  2026-10-30 on the exchange calendar; half days kept and tagged.
- Read barrier: no out-of-sample day is fetched or read until this plan fixes
  delta, the alpha and configuration set, and the configuration counter N. The
  fetch is its own per-run operator authorisation; a fetched day that is not
  HEALTHY with event_count > 0 is a STOP.

## Ladder

| Rung | Stage | Lands | Gate | Parity |
|---|---|---|---|---|
| T-16 | setup | DONE (merged 7bc3d21a113971d582f8342d313ae41f8f8c5989, PR #322). 14E state files (this plan, LEDGER_14E.md); D-258 to D-262: main event cache, data split, state, cleanup, setup decisions. Docs only. | operator | hold |
| T-17 | setup | DONE (merged 9445f7ffe6bd70d22883fcb63df3b9d532f437c6, PR #324). Contract version 9 (D-260): 14E paths, fetch-authorisation rule, configuration counter N, main event-cache rule (D-258), repository-location decision (F-C16-6). | operator | hold |
| T-18 | setup | DONE (merged 0b508a50efb0c7a72efc3b1bd864cfdbfc20af68, PR #325). Generated 14E findings register (D-266), full register; carried set is the 10 P-99c CARRIED-14E items plus F-C16-1, F-C16-12 and F-P23b-c. | operator | hold |
| T-19 | setup | DONE (merged c75b2430d6d6f7e89291ecef6069f5046dd7b140, PR #326). Project hooks guard (D-267): .cursor/hooks.json and .cursor/hooks/guard.ps1 deny git push, gh workflow run, gh run rerun, gh pr merge and gh pr ready in Cursor sessions; tests/scripts/test_exec_guard.py; contract version 10. | operator | hold |
| T-20 | setup | DONE (merged 363abf0afb1a5913f6afb9a2fbcdc9d5e48f461e, PR #327). Stage-1 decisions D-272 to D-276 (census and exceptions, delta rule, alpha and configuration set, counter N rules, F-P23b-c disposition) and this ladder. Docs only. | operator | hold |
| T-21 | setup | DONE (merged deef9aeea0b260be8038d1999309ae35073fed7b, PR #328). Register regeneration: P-14E_make_register.ps1 reworked for F-C17-1 and F-C17-2 (BACKLOG) and F-P23b-c (CARRIED-PAPER-LIVE, D-276). Predicted: 311 rows (CARRIED-14E 12, CARRIED-PAPER-LIVE 19, OPERATOR-POLICY 4, BACKLOG 25, ACCEPTED 21, CLOSED 68, RECORD 162), SCANNED 19; baseline hold. | operator | hold |
| T-22 | tooling | DONE (merged 3ee6d549b00bf51a485a8f6bb2805f7dec0e14dc, PR #329). Counter N tooling (D-275): configuration-identity hash, ledger counter, N0 = oracle identity (D-277), register file; fail-first tests. Tool tools/exec/config_counter.py; test tests/conformance/test_config_counter.py (9 tests, D-278); D-277. | operator | hold |
| T-23 | tooling | DONE (merged f46de78cde5d918b959d545b337701e0a5e2bc96, PR #330). 14E arm runner (D-274, D-280): scripts/p14e_arm_runner.py; four legacy-arm configs; identity first (D-278); STOP on any non-MARKET order or a reason outside the D-280 classes; CONFIG line per run; F-T22-c fixed in tools/exec/config_counter.py. Boundary. | operator | hold |
| T-24a | tooling | DONE (merged 3a2f0afbfb0d946caa2680ea2f1eea3a1661a310, PR #331). Bar statistics (D-281): tools/exec/p14e_stats.py; items 1-4, delta (D-273), power and feasibility gates, episode pairing, CPCV diagnostic; tested on constructed data. Boundary. | operator | hold |
| T-24w | tooling | DONE (merged 0c82498d883b163ed5fbe55b39392c5132029767, PR #332). CI watch re-anchored after the T-24a fire (D-283): run set ci_watch_runs_T-24w.csv (64 runs); reference 85.89, sigma 0.0221, contract threshold 86.66 -> 90.01; D-209 ASSUMES restated; F-C20-1 closed. Data, docs and agent rules only. Platform-wide (contract). | operator | hold |
| T-24c | tooling | DONE (merged 5437a5ec6dfb2cd2073cdc2afa3a8372351aad72, PR #333). Event-cache re-stamp (D-284): tools/exec/cache_restamp.py; the 152 manifests at event_schema_hash 8ff53428 (S-09 added Event.schema_version, default 1; C20-9 round-trip clean) re-stamped to the current hash with provenance keys; data files byte-identical; manifest backups; one authorised run. Platform-wide (cache write). | operator | hold |
| T-24s | engine | DONE (merged 592877318a12028091da36745d1e933ea9b58f76, PR #334). Spread-multiple levels: spec, schema, loader, validator, engine (D-285, D-286); resolver identity on tick form. Platform-wide. | operator | hold |
| T-24r | engine | DONE (merged d031649268ab8ea91d4f833104b95f138f33477d, PR #335). Battery for spread-multiple levels under the stage-A rule: reference extended with its own spread_levels from contracts 9 (not resolve_levels; D-92); reference entry spread to D-215 (D-290); members (i)-(v); one broken engine per member, killed by its member; reference control clean. Boundary (test side only). | operator | hold |
| T-24x | tooling | DONE (merged 5078f680cf0bc8c9ce089b18ead25e567b685150, PR #336). CI watch re-anchored after the T-24r fire (D-293): run set ci_watch_runs_T-24x.csv (76 runs); reference 85.89 -> 88.50, sigma 0.0221 -> 0.0225, contract threshold 90.01 -> 92.84. Data, docs and agent rules only. Platform-wide (contract). | operator | hold |
| T-24b | tooling | DONE (merged 0a08af1d06ff1004c63bc9f6f232fddbf6444c2d, PR #337). Calibrators and policy assembly (D-294 to D-297): tools/exec/p14e_calibrate.py; horizon, adverse level, favorable target (liquidity provision only), spread-scaling test, curve files; constructed data only. Boundary. | operator | hold |
| T-24d | tooling | DONE (merged 705bc4135805f2b4c84b6a55bc75aa592b3467d1, PR #338). Arm runner (D-299 to D-301): tools/exec/p14e_runs.py; saved runs, calibrator entries, feasibility rows, every filled exit re-priced, day rules and day list, session date, 60 s session flatten in the legacy configs, one constructed day through both arms. Boundary. | operator | hold |
| T-24f | tooling | DONE (merged 4c8c7dc322520c6f372504d0770fbe44466fbf19, PR #339). In-sample previous-day fetch and run set (D-302, D-303): tools/exec/p14e_fetch.py; 116 symbol-days on 21 dates fetched once under operator authorisation; p14e_runs runnable. Boundary, plus one authorised cache write. | operator | hold |
| T-25a | tooling | DONE (merged c62b317d165982cf79fe912f30c7a0d120ce3e90, PR #340). T-25 driver (D-305): tools/exec/p14e_t25.py with plan, run, feasibility, calibrate and power; counter heading fix (F-C23-1, D-306); constructed data only, no 14E run. Boundary. | operator | hold |
| T-25b | calibration | DONE (merged 08170d17d9bc96fb6a2052040eab247219d006ee, PR #341). Legacy arm for the four alphas on the 175 runnable symbol-days through the driver; feasibility verdicts and delta per alpha (D-281 items 8 and 10, D-300); N 1 -> 5 expected; stops for the operator's feasibility decision (F-C22-2). No fetch. | operator | hold |
| T-25c | calibration | not run (D-309). Calibration (D-294 to D-297) and the engine arm for the alphas that pass; no alpha passed feasibility (D-308). | operator | hold |
| T-26 | calibration | not run (D-309). Registration of engine-arm specs with a named curve_ref. | operator | hold |
| T-27 | evaluation | not run (D-309). Out-of-sample fetch 2026-08-03 to 2026-10-30; the window stays unread (contract lines 61-64). | operator | hold |
| T-28 | evaluation | not run (D-309). Out-of-sample evaluation of registered configurations. | operator | hold |
| T-29 | close | DONE (merged 1fd8f91d9e97b1b3566a2a4e8f722a9cdd1ad0a0, PR #342). 14E closes without a switch-on: feasibility power regenerated by a probe outside the repository; plan and ledger reconciled; campaign 15 does not start. Docs only. | operator | hold |
| LOCK-1 | close | DONE (merged fea1beaa60cf02f605e30541d29beb09de1bbcb3, PR #343). Production architecture locked (D-310 to D-316): production/ with the book, the review, the gap list and the build plan; LEDGER_PROD.md; a pointer line in nine older sheets. Docs only. | operator | hold |
| LOCK-2 | close | DONE (merged ee302b6c6c23a96e43d8a00882ad6a1340f058c8, PR #344). Standing contract version 11 (D-317). Contract only. | operator | hold |

Rows T-20 to T-29: stage-1 design (D-272 to D-276), approved by the operator in chat 18.

Counter N: 5 (D-275, D-277; generated by tools/exec/config_counter.py).

## Open (operator decisions)

- delta rule (D-273), alpha and configuration set (D-274) and counter N rules
  (D-275) decided; delta and N values are frozen at T-26.
- Out-of-sample fetch authorisation (D-259).
- Local PYTHONHASHSEED; exposure-cap policy including in-flight orders (F-P23g-9,
  F-P23g-13, F-P23b2-18); default fill-report latency; maker adverse-selection
  calibration; feelies-probes disk use.
- F-P23b-c: drain-RNG half closed; entry order_id half does not affect the bar (D-276).

## Carried into 14E

F-P13, F-P23c-f, F-P23c-g, F-P23c-l, F-P23c-m, F-P23e-8, F-P23e-9, F-P23f-9,
F-P99a-1, F-P99b-2 (P-99c register, D-255); F-C16-1 (D-257); F-C16-12 (D-264); F-P23b-c (D-266; moves to CARRIED-PAPER-LIVE at T-21, D-276).
