# Production build ledger, campaigns B0 to B7

Entries start at B0-1. LOCK-1 and LOCK-2 are recorded in LEDGER_14E.md under
contract version 10. Plan: docs/architecture/target/production/build-plan.md.
Fields of an entry: see the contract, section "Every step". Append only. One
"## <rung> <title>" heading per rung, with a committed pre and post capture; the
stamp continues the entry. No entry is changed after its merge except by its stamp.

## B0-1 Older findings placed (D-318)

  VERDICT:       passed. 67 older findings
                 placed or closed (D-318).
                 Docs only.
  DECISIONS:     D-318 (spec). Prediction
                 committed in the spec commit
                 before the pre capture and not
                 amended.
  E0:            none. Docs only; no code
                 change.
  TREE:          BASE SHA
                 150e180148c77e953d69dc9a93f26a35ca469199
                 (arch/exec); RESULT SHA
                 46e3583b9f8b50980066391d2940b38b663e9903
                 (before this ledger commit).
                 git --no-pager diff --stat
                 150e180148c77e953d69dc9a93f26a35ca469199 HEAD,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-B0-1.json        | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-B0-1.json         | 117 +++++++++++++++++++++
                  .../target/position_engine/decisions.md            |  32 ++++++
                  docs/architecture/target/production/build-plan.md  |  49 ++++-----
                  docs/architecture/target/production/findings.csv   |  41 ++++++++
                  .../target/production/older-findings.csv           |  68 ++++++++++++
                  6 files changed, 400 insertions(+), 24 deletions(-)
                 FILES: declared 7 (with the 2
                 capture files and this ledger) |
                 touched 6 before this commit, 7
                 with this ledger.
  SPEC:          9407268d735f68fad2fa99183fb425ae799d8fac
                 (D-318; decisions.md LF 4386).
                 BEGIN D-318 4219, END D-318
                 4249, ### D-66 pre-registered
                 prediction 4251. Plan row B0-1
                 at 74. Line counts by LF count.
                 OTHER TRACK: none open.
  TEST:          none new. APPLY ids OK: 67
                 older findings, 38 placed, 29
                 closed; findings.csv 247 rows.
  IMPL:          7e2a92b6acfbf81b86f0b3874aea79adb2133315.
                 67 older findings placed from
                 the checked package, committed
                 unchanged. APPLY change OK: 2
                 files; APPLY state-change OK: 4
                 files; APPLY ids OK. older-
                 findings.csv LF 68; findings.csv
                 LF 248. No src/, tools/,
                 configs, alphas, scripts, tests
                 or hook edit.
  BASE:          46e3583b9f8b50980066391d2940b38b663e9903.
                 pre baseline_pre-B0-1.json on
                 9407268d735f68fad2fa99183fb425ae799d8fac,
                 captured_at
                 2026-12-26T05:13:32.343431+00:00,
                 git.dirty false, porcelain [],
                 PID 27004, launched
                 2026-12-26T13:13:31.865+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2825.28s (0:47:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 12.25s); parity 64 constants
                 across 25 modules. SHA256
                 445E451ABBD5EAAAC697F7CC9A19168EB78DFAC2B14D796583357FCDF873397C.
                 Held outside the repository
                 during the post capture; SHA256
                 unchanged after restore.
                 post baseline_post-B0-1.json on
                 7e2a92b6acfbf81b86f0b3874aea79adb2133315,
                 captured_at
                 2026-12-26T06:02:28.632432+00:00,
                 git.dirty false, porcelain [],
                 PID 28812, launched
                 2026-12-26T14:02:28.165+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3197.78s (0:53:17));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.05s); parity 64 constants
                 across 25 modules. SHA256
                 333E3F308773DA219DC0A626C950C85F638AB9E395EB527F24356C77EE9DE169.
                 compare parity-only pre-B0-1 ->
                 post-B0-1, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 Changes, predicted | actual:
                 decisions.md 4354 -> 4386 LF |
                 4386; build-plan.md 164 -> 165 LF
                 | 165; older-findings.csv new,
                 68 LF | 68; findings.csv 207 ->
                 248 LF | 248; two captures |
                 yes; LEDGER_PROD.md | this
                 entry. MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5706 passed, 44
                 skipped, 2 xfailed | 5706, 44, 2;
                 determinism 148 | 148; parity 64,
                 changed 0 | 64, 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97
                 | same; prepush 5685 passed, 5
                 skipped, 61 deselected, 1 xfailed
                 | 5685 passed, 5 skipped, 61
                 deselected, 1 xfailed, 49
                 warnings in 1775.36s (0:29:35);
                 -n 4 5685 | 5685 passed, 5 skipped,
                 1 xfailed, 53 warnings in 768.49s
                 (0:12:48); mypy 260 | Success: no
                 issues found in 260 source files;
                 lint-imports 2 kept 0 broken |
                 Contracts: 2 kept, 0 broken.;
                 universe 1 | 1 passed in 218.97s
                 (0:03:38); ruff format 842 | 842
                 files already formatted; counter N
                 5 | N=5; config register sha256
                 05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa
                 | same; .cursor unchanged |
                 git diff --stat
                 150e180148c77e953d69dc9a93f26a35ca469199
                 HEAD -- .cursor empty.
  GATES:         Python 3.12 (.venv); .venv
                 pytest.exe present. Profile
                 present
                 (tools/arch/evidence/hotpath_executed.json);
                 no src edit, no refresh. Launch
                 checks before each capture:
                 baseline file and exit file
                 absent, live 0, porcelain 0
                 (pre file held for the post
                 capture). Detached runs, each
                 exit 0: prepush PID 16776
                 (14:57:28), -n 4 PID 15372
                 (15:28:23); times +08:00 on
                 2026-12-26. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). Universe
                 (PYTHONHASHSEED 0) exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    The universe-check command was
                 backgrounded at the 180000 ms
                 runner limit; reported here; it
                 completed exit 0, 1 passed in
                 218.97s; not relaunched. The
                 pre-B0-1 long-run script quoted
                 the log and exit paths with
                 single quotes; later long-run
                 scripts used the contract
                 double-quoted form.
  STANDING:      contract version 11 (D-317).
  EVIDENCE:      %USERPROFILE%\feelies-probes\B0-1
  OTHER TRACK:   none open.
  N:             5, from tools/exec/config_counter.py
                 (N=5). No 14E backtest
                 configuration run this rung.
  FINDINGS:      F-R3-22 CLOSED D-312.
                 F-R6-6 CLOSED D-313.

  NOTES:         stamp B0-1s issued from Claude
                 chat 2 of the Feelies production
                 review (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH lines
                 above are left as written.
                 Deviation, not named in the entry
                 above: the progress checks of the
                 long runs were not saved; the
                 report of the session names this.
                 Gate G3 was not met as written.
                 PR #345 carries seven comments by
                 cursor that are service notices
                 without a finding (8088006686,
                 8088623951, 8089152154,
                 8089152680, 8090425320,
                 8090759657, 8090966392): the
                 usage limit was reached, then
                 Bugbot was switched off in the
                 linked account. The operator
                 accepted them once, for PR #345
                 only, by running the merge. The
                 decision entry follows in the spec
                 commit of the next rung (D-319).
                 The operator changed the Bugbot
                 account on 2026-12-26; Bugbot then
                 reviewed the unchanged head.
                 No capture (contract version 11,
                 lines 54-55). Merge evidence
                 %USERPROFILE%\feelies-probes\B0-1-M\,
                 B0-1-T20261226-192716\ and
                 B0-1-R\; stamp evidence
                 %USERPROFILE%\feelies-probes\B0-1s\.
  CI:            PR-head run 51917851519 at
                 59275c4c2a77d77af38af77f0103ec0a844b1e32
                 (check 634 s). Tests:
                 5685 passed in 556.64 s.
                 Determinism:
                 148 passed in 7.01 s.
                 Merge run 51941578885 at
                 e282d6fd438ad4b3b3e7e2a27a56e6bc788b06f3
                 (check 1147 s). Tests:
                 5685 passed in 1043.48 s.
                 Determinism:
                 148 passed in 11.17 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 e282d6fd438ad4b3b3e7e2a27a56e6bc788b06f3,
                 parents
                 150e180148c77e953d69dc9a93f26a35ca469199
                 then
                 59275c4c2a77d77af38af77f0103ec0a844b1e32,
                 tree
                 f76dde8275114948d775edfbe5528554251588f0,
                 ahead_by 5.
                 PR #345 exec/B0-1 -> arch/exec,
                 merged 2026-12-26T11:31:54Z. On
                 head 59275c4c: G1, G2, G4 and G5
                 PASS; G3 accepted by the operator
                 as in NOTES. G5 read by GraphQL
                 (totalCount 0). Merge run
                 51941578885 as in CI above. PR
                 #323 open, draft, head e282d6fd;
                 threads 9, unresolved 7.
  BUGBOT:        Cursor Bugbot on 59275c4c: two
                 check runs neutral, it could not
                 run (07:50Z, 08:25Z); check run
                 160591673560 completed success
                 (11:29Z), no issues found. Reviews
                 1 (by cursor, without a finding),
                 review comments 0.
  CI WATCH:      PR-head (run 51917851519) 634
                 s, ratio 556.64 / 7.01 =
                 79.4066; merge-head (run
                 51941578885) 1147 s, ratio 1043.48
                 / 11.17 = 93.4181. Mean 86.1279.
                 Mean above 92.84 (D-293): false;
                 the merge-head ratio alone is
                 above it. Any check duration above
                 1350 s (guard 1350 s, 90% of the
                 check job's 25 minute timeout):
                 false (634 s, 1147 s). fired no.
