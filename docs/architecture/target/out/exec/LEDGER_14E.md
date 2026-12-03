# Phase 14E ledger

Calibration and evaluation campaign (evaluation.md section 4). Entries start at
T-18 (D-260); T-16 and T-17 are recorded in LEDGER.md under contract version 8.

## T-18 Generated 14E findings register (D-265, D-266)

  VERDICT:       passed
  DECISIONS:     D-265, D-266.
                 Prediction not amended.
  E0:            none, docs only.
  TREE:          git diff --stat
                 01e9351c24a73944d3ad512171778a2a02439a49..HEAD,
                 before this ledger commit:
                  .../target/out/exec/P-14E_findings_register.csv    | 310 ++++++++++++++++++
                  .../target/out/exec/P-14E_findings_register.md     | 358 +++++++++++++++++++++
                  .../target/out/exec/P-14E_make_register.ps1        | 337 +++++++++++++++++++
                  .../target/out/exec/baseline_post-T-18.json        | 117 +++++++
                  .../target/out/exec/baseline_pre-T-18.json         | 117 +++++++
                  .../target/out/phase14e_calibration.md             |   6 +-
                  .../target/position_engine/decisions.md            |  71 ++++
                  7 files changed, 1313 insertions(+), 3 deletions(-)
  SPEC:          aa95cd0c4f6964332dad36a00cda5409c3fa4cf6.
                 D-265, D-266, prediction in D-266.
  TEST:          none.
  IMPL:          none.
  REPORT:        CARRIED-14E 13; CARRIED-PAPER-LIVE 18;
                 OPERATOR-POLICY 4; BACKLOG 23; ACCEPTED 21;
                 CLOSED 68; RECORD 162; total 309.
                 script
                 01613E74A77833BCB96031788FA538FC9B6A1BADE8839D5F767ADEF399151CB4.
                 csv
                 7E1E6753E1A307616B975C27752BF8377896216B7A11035C807F314F4B1ADB94.
                 md
                 BA732896A53BC87704554451C6B4DB0234C81B5267EBBA4934AB6FECC5F7D788.
  BASE:          37b7f575d452d5eb20964406acd7ed9d79443169.
                 pre baseline_pre-T-18.json on
                 aa95cd0c4f6964332dad36a00cda5409c3fa4cf6,
                 captured_at
                 2026-12-03T03:22:57.988749+00:00,
                 git.dirty false, porcelain [],
                 PID 17580, launched
                 2026-12-03T11:22:57+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5523 passed, 0 failed, 44
                 skipped, exit 0 (5523 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2330.58s (0:38:50));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 11.04s); parity 64 constants
                 across 25 modules; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1. Evidence: alphaleak n 0;
                 available True; n_cycles 1,
                 n_edges 718, n_modules 209;
                 public_symbols 641, total_files
                 260, total_sloc 51019. SHA256
                 6FE8827413BE1756C7F59E0C475F4AD37C0CEF47A576EAEB28AEFEB1CE0FB865.
                 post baseline_post-T-18.json on
                 7193c2f7a4a2da10722a1b1bce891d24054516ba,
                 captured_at
                 2026-12-03T04:03:55.633135+00:00,
                 git.dirty false, porcelain [],
                 PID 37308, launched
                 2026-12-03T12:03:55+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 0317A59263B24A7A35C9A5C24114C106B6DE850520B330A78F179996C844DA7C.
                 Full 5523 passed, 0 failed,
                 44 skipped, exit 0 (5523 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2247.65s (0:37:27));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 10.30s); same fingerprint, files 1.
                 Evidence: alphaleak n 0; available
                 True; n_cycles 1, n_edges 718,
                 n_modules 209; public_symbols 641,
                 total_files 260, total_sloc 51019.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON field diff
                 count 2, both tails; equal after
                 stripping elapsed seconds.
                 Count text in both tails matches,
                 including 2 xfailed and
                 determinism 148 passed, 1 warning.
                 Predicted full suite 5523 passed,
                 0 failed, 44 skipped, 2 xfailed |
                 actual pre and post as above |
                 MATCH. Predicted prepush 5503
                 passed, 5 skipped, 60 deselected,
                 1 xfailed | actual 5503 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1128.21s (0:18:48) | MATCH.
                 Predicted -n 4 5503 | actual
                 5503 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 598.17s (0:09:58) (xdist printed
                 no deselected count) | MATCH.
                 Holds, each MATCH: determinism
                 148; parity 64, changed 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files
                 (Success: no issues found in 260
                 source files); lint-imports
                 2 kept, 0 broken (Contracts: 2
                 kept, 0 broken.); ruff format
                 826 files (826 files already
                 formatted); ruff check All checks
                 passed!; universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 110.08s (0:01:50)); tests/docs
                 107 (107 passed, 1 warning in
                 0.35s). Every other measured
                 field of the two captures holds;
                 the differing JSON paths are
                 label, captured_at, git.sha, and
                 elapsed seconds in the two tails.
  GATES:         Preflight P1 re-run: D:\dev\feelies,
                 toplevel D:/dev/feelies, arch/exec
                 at
                 01e9351c24a73944d3ad512171778a2a02439a49,
                 porcelain 0, local and
                 remote-tracking exec/* 0 and 0,
                 live_count 0. P6: exec/T-18 at
                 that HEAD. No profile refresh
                 (no src edit). Pre capture
                 PID 17580, launched
                 2026-12-03T11:22:57+08:00,
                 exit 0, BASELINE GREEN.
                 Register run twice, exit 0;
                 probe and repo SHA256 equal;
                 rerun hashes unchanged.
                 Scanned 16. Post capture
                 PID 37308, launched
                 2026-12-03T12:03:55+08:00,
                 exit 0, BASELINE GREEN.
                 Compare PID not detached,
                 exit 0. Prepush PID 16804,
                 launched
                 2026-12-03T12:42:41+08:00,
                 exit 0. ruff check All checks
                 passed!; ruff format 826 files
                 already formatted; mypy Success:
                 no issues found in 260 source
                 files; lint-imports Contracts:
                 2 kept, 0 broken. 5503 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1128.21s (0:18:48). prepush: ok
                 (ruff check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 4500, launched
                 2026-12-03T13:06:38+08:00,
                 exit 0. The process command line
                 was: pytest -m "not functional and not paper_rth and not battery_real and not universe_check" -q -n 4
                 5503 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 598.17s (0:09:58). Universe
                 PYTHONHASHSEED 0, launched
                 2026-12-03T13:20:58+08:00,
                 exit 0, 1 passed in 110.08s
                 (0:01:50). tests/docs launched
                 2026-12-03T13:22:54+08:00,
                 exit 0: 107 passed, 1 warning
                 in 0.35s.
  CI:            pending. No dispatch this
                 session.
  MERGE:         not filled.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    baseline_pre-T-18.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-18\held
                 before the post capture and
                 restored before the BASE commit,
                 so the post capture's porcelain
                 was empty. SHA256 before the
                 move and after the restore:
                 6FE8827413BE1756C7F59E0C475F4AD37C0CEF47A576EAEB28AEFEB1CE0FB865.
                 git.dirty false on both
                 captures. No discarded capture.
  STANDING:      contract version 9 (D-264).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  FINDINGS:      none.
  NOTES:         commits in order: SPEC
                 aa95cd0c4f6964332dad36a00cda5409c3fa4cf6,
                 REGISTER
                 7193c2f7a4a2da10722a1b1bce891d24054516ba,
                 BASE
                 37b7f575d452d5eb20964406acd7ed9d79443169,
                 ledger this commit. No src/ or
                 tests/ edit. No push.
                 Post-merge stamp 2026-12-03
                 (chat 17), issued from the
                 Claude chat under contract
                 line 47 (D-263). The pending
                 fields above describe the
                 original EXEC session; the
                 following stamp records the
                 post-merge closeout.
                 exec/T-18 deleted local and
                 remote by the operator after
                 the merge. Clarification of
                 BASE: the parity-only
                 compare's differing JSON leaf
                 paths are captured_at,
                 determinism.tail, git.sha,
                 label, tests.tail (5); the
                 phrase 'JSON field diff count
                 2, both tails' counts
                 determinism.tail and
                 tests.tail, the two tail
                 leaves among these paths.
  CI:            PR-head run 47042527626,
                 success at
                 cb7744460e5aa2004f7df786d9b211264fe6df9c
                 (check 1039 s). Tests 928.71 s;
                 determinism 11.25 s. Merge-head
                 run 47046415166, a pull_request
                 run through draft integration PR
                 #323, success at
                 0b508a50efb0c7a72efc3b1bd864cfdbfc20af68
                 (check 718 s). Tests 630.42 s;
                 determinism 7.54 s. Both runs:
                 required jobs succeeded;
                 reference battery (real)
                 skipped. No dispatch.
  MERGE:         RESULT SHA
                 0b508a50efb0c7a72efc3b1bd864cfdbfc20af68,
                 parents
                 01e9351c24a73944d3ad512171778a2a02439a49
                 and
                 cb7744460e5aa2004f7df786d9b211264fe6df9c,
                 tree
                 5a20c6347b11498672938ed80a2fea39da7d34b9
                 = head tree. PR #325 merged
                 into arch/exec
                 2026-12-03T05:57:37Z by merge
                 commit after gates G1-G5
                 PASS. Cursor Bugbot completed
                 success, no issues found;
                 reviews 0, review comments 0,
                 issue comments 0, review
                 threads 0.
  CI WATCH:      PR-head 1039 s, ratio
                 928.71 / 11.25 =
                 82.552; merge-head
                 718 s, ratio 630.42 / 7.54 =
                 83.61007957559681. Mean
                 83.07935537258741. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (1039 s, 718 s).
                 Watch did not fire.

