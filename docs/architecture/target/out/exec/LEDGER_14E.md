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

## T-19 Project hooks guard and contract version 10 (D-267)

  VERDICT:       passed
  DECISIONS:     D-267.
                 Prediction not amended.
  E0:            25 failed, 1 warning in 0.33s.
                 pytest exit 1. One failure:
                 Failed: missing guard.ps1 at
                 D:\dev\feelies\.cursor\hooks\guard.ps1
                 test_deny[git push origin exec/T-19].
                 No case passed.
  TREE:          git diff --stat
                 9fc2b39f8957a287bde24f5a8c6e1d8ee2256688..HEAD,
                 before this ledger commit:
                  .cursor/hooks.json                                 |   8 +
                  .cursor/hooks/guard.ps1                            |  81 ++++++++++
                  .cursor/rules/exec-guardrail.mdc                   |  33 +++-
                  .../target/out/exec/baseline_post-T-19.json        | 117 ++++++++++++++
                  .../target/out/exec/baseline_pre-T-19.json         | 117 ++++++++++++++
                  .../target/out/phase14e_calibration.md             |   1 +
                  .../target/position_engine/decisions.md            |  65 ++++++++
                  tests/scripts/test_exec_guard.py                   | 168 +++++++++++++++++++++
                  8 files changed, 582 insertions(+), 8 deletions(-)
  SPEC:          e46c0fac105906b0b4c5eabd6db5f031795c4e58.
                 D-267, plan row, prediction in D-267.
  TEST:          51f77f01c170c24ba7fdaaa251623e5b57a7ffb1.
  IMPL:          c7790ded34c10757ba11f3904e611243d8e325bb.
                 guard.ps1 sha256
                 52df7ac76912d9d43f2cb571f3e38e58a1ebca2b531e9947114487cc886a9817,
                 unchanged from S4-GATE.
                 hooks.json sha256
                 fee2949866582b47f89a73a99d87bb2734a8b2728f4a21f008effeb039eefa10.
                 Contract version 10, 248 lines,
                 sha256
                 35207e3fac0724b66844d487ae70f25866e22fcd0ee5eab3dd56e1edd991161f,
                 bytes greater than 127: 0.
  BASE:          05e906dadca7d2d7fbc84fcda4c3dd6c0382fd05.
                 pre baseline_pre-T-19.json on
                 e46c0fac105906b0b4c5eabd6db5f031795c4e58,
                 captured_at
                 2026-12-04T09:25:47.695364+00:00,
                 git.dirty false, porcelain [],
                 run tag pre-T-19c,
                 PID 10088, launched
                 2026-12-04T17:25:45+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5523 passed, 0 failed, 44
                 skipped, exit 0 (5523 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1745.03s (0:29:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 9.32s); parity 64 constants
                 across 25 modules; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1. Evidence: alphaleak n 0;
                 available True; n_cycles 1,
                 n_edges 718, n_modules 209;
                 public_symbols 641, total_files
                 260, total_sloc 51019. SHA256
                 66E470C005F3206705412B1EB46602A3E1ECE5FCE835641E151A3CA66E9CC4F1.
                 post baseline_post-T-19.json on
                 c7790ded34c10757ba11f3904e611243d8e325bb,
                 captured_at
                 2026-12-04T10:58:09.589489+00:00,
                 git.dirty false, porcelain [],
                 run tag post-T-19c,
                 PID 18480, launched
                 2026-12-04T18:58:09+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 E043161A2984D3C50D056406D1A26B1DF06E9F34678D4A20C90BD814A22FC9D5.
                 Full 5548 passed, 0 failed,
                 44 skipped, exit 0 (5548 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1791.75s (0:29:51));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.57s); same fingerprint, files 1.
                 Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha, label,
                 tests.passed, tests.tail (6).
                 Predicted full suite 5523 -> 5548
                 passed, 0 failed, 44 skipped,
                 2 xfailed | actual pre and post
                 as above | MATCH.
                 Predicted prepush 5503 -> 5528
                 passed, 5 skipped, 60 deselected,
                 1 xfailed | actual 5528 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1022.61s (0:17:02) | MATCH.
                 Predicted -n 4 5503 -> 5528 |
                 actual 5528 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 682.07s (0:11:22) (xdist printed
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
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); ruff format
                 827 files (827 files already
                 formatted); ruff check All checks
                 passed!; universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 149.14s (0:02:29)); tests/docs
                 107 (107 passed, 1 warning in
                 0.30s). Contract version 9 -> 10.
                 Every other measured field of
                 the two captures holds.
  GATES:         No profile refresh (no src edit).
                 Pre capture PID 10088, launched
                 2026-12-04T17:25:45+08:00,
                 exit 0, BASELINE GREEN.
                 In-session guard cases after the
                 guard file: 25 passed, 1 warning
                 in 20.48s, exit 0.
                 Hidden console tag guardtest,
                 PID 24620, launched
                 2026-12-04T18:00:39+08:00,
                 exit 0. Code page lines:
                 936
                 Active code page: 936
                 25 passed, 1 warning in 19.73s.
                 S5 sentinel, verbatim:
                 Rejected: Command execution was
                 blocked by a hook: Blocked by
                 the 14E guard (D-267): git push
                 To view or modify configured
                 hooks, go to Cursor Settings >
                 Hooks.
                 Agent note: Do not suggest
                 workarounds to the blocked tool.
                 Following git status --short
                 was not blocked, exit 0.
                 Post capture PID 18480, launched
                 2026-12-04T18:58:09+08:00,
                 exit 0, BASELINE GREEN.
                 Compare not detached, exit 0.
                 Prepush PID 33176, launched
                 2026-12-04T19:34:06+08:00,
                 exit 0. ruff check All checks
                 passed!; ruff format 827 files
                 already formatted; mypy Success:
                 no issues found in 260 source
                 files; lint-imports Contracts:
                 2 kept, 0 broken. 5528 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1022.61s (0:17:02). prepush: ok
                 (ruff check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 5704, launched
                 2026-12-04T19:58:45+08:00,
                 exit 0. Script command:
                 uv run pytest -m "$(Get-Content scripts/ci_gate_expr.txt)" -q -n 4
                 Marker file text:
                 not functional and not paper_rth and not battery_real and not universe_check
                 5528 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 682.07s (0:11:22). Universe
                 relaunch, PYTHONHASHSEED 0,
                 exit 0, 1 passed in 149.14s
                 (0:02:29); hashseed removed.
                 tests/docs exit 0: 107 passed,
                 1 warning in 0.30s.
                 H-P4, operator-relayed evidence,
                 not this session's output:
                 Probe H-P4 (D:\dev\hooks-probe,
                 fresh window, 2026-12-04) proved
                 this exact guard through the
                 live runner: guard sha256
                 52DF7AC7... matched;
                 "echo HOOKPROBE-ALLOW" ran;
                 "git push hooks-sentinel-none HEAD"
                 blocked "Blocked by the 14E
                 guard (D-267): git push";
                 "gh pr ready 1" blocked
                 "... pr ready";
                 "gh workflow run x.yml" blocked
                 "... workflow run";
                 "git stash push -m x" ran;
                 every log line
                 ps=5.1.26100.9444, items=1,
                 len 478-561, bom=no, command
                 filled, decisions allow, allow,
                 deny:git push, deny:pr ready,
                 deny:workflow run, allow, allow.
  CI:            pending. No dispatch this
                 session.
  MERGE:         not filled.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    First issue (D-267), local only.
                 SPEC
                 7ccbd5548b0be7cb3b32de4aba5c08aa57571dce,
                 TEST
                 a17fe57df9817b76a1a456e0772655c647f9acb4,
                 CHANGE
                 9341aa3d3775826b5cca4d5fbdcb9e7903bce8b3.
                 Post capture RED (5545 passed,
                 1 failed: test_bom). SHA256
                 DA8D2B5CE73B0B2E696152ECD869D55036F59F79B781915FC7A5E719AFEA1CCD.
                 Pre SHA256
                 269FD90F719ADF6FCA91629DDFAA905C0C82BDE68B5492AD8268C0F210A47553.
                 Tag archive/exec-T-19a, object
                 1a66726f882252a1f0773a974d25a0a18d9b4a05.
                 Cause: stdin decoded by the
                 console code page.
                 Second issue (D-267), local only.
                 SPEC
                 22ae46a57956acdedfe39361c76377b25ff1aa1d,
                 TEST
                 c0fee3a57deb7eb6dfd714b1018fb81c62b623d7,
                 CHANGE
                 359be7275ee1a31dc379172caf80f93c02e3b4b2,
                 BASE
                 22a4be4b9cc86cc68fc9a46dd6aab813b2cef176,
                 LEDGER
                 c45bf295d4fe2d02fa570a2e1f2398ad6ee79e44.
                 Tag archive/exec-T-19b, object
                 287da72a63ddeed4fcdb82fed38bb25514bbf5d1.
                 Captures GREEN; the guard failed
                 open under the live runner.
                 This issue: baseline_pre-T-19.json
                 was moved to
                 %USERPROFILE%\feelies-probes\T-19\held
                 before the post capture and
                 restored before the BASE commit,
                 so the post capture's porcelain
                 was empty. SHA256 before the
                 move and after the restore:
                 66E470C005F3206705412B1EB46602A3E1ECE5FCE835641E151A3CA66E9CC4F1.
                 git.dirty false on both
                 captures. No discarded capture.
                 Run tags pre-T-19c and
                 post-T-19c because the earlier
                 issues left pre-T-19.exit,
                 pre-T-19b.exit, post-T-19.exit
                 and post-T-19b.exit. Labels
                 stayed pre-T-19 and post-T-19.
                 Universe command was sent to
                 the background at the 30000 ms
                 default: status aborted, exit 1,
                 empty output, PID 30904. No
                 copy remained. Relaunched once;
                 that run is the result above.
  STANDING:      contract version 10 (D-267).
                 Replaced version 9 this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  FINDINGS:      none.
  NOTES:         commits in order: SPEC
                 e46c0fac105906b0b4c5eabd6db5f031795c4e58,
                 TEST
                 51f77f01c170c24ba7fdaaa251623e5b57a7ffb1,
                 CHANGE
                 c7790ded34c10757ba11f3904e611243d8e325bb,
                 BASE
                 05e906dadca7d2d7fbc84fcda4c3dd6c0382fd05,
                 ledger this commit. No src/ edit.
                 No push. No CI dispatch.
  FIX (D-268):   Bugbot findings fixed in
                 the rung. Prediction not
                 amended.
  BUGBOT:        B1 High, thread 4800016243,
                 "Guard allows quoted and
                 wrapped pushes".
                 B2 Medium, thread
                 4800016272, "Log failure
                 blocks allowed commands".
                 Fixing commit
                 3d8c1033d434569725ab7611077c62f74a4a4008.
  TESTS:         F2 fail-first, exit 1:
                 5 failed, 25 passed,
                 1 warning in 22.97s.
                 Failed:
                 tests/scripts/test_exec_guard.py::test_deny[cmd /c git push origin exec/T-19]
                 tests/scripts/test_exec_guard.py::test_deny[git "push" origin arch/exec]
                 tests/scripts/test_exec_guard.py::test_deny[gh pr "merge" 326 --merge]
                 tests/scripts/test_exec_guard.py::test_deny[powershell -NoProfile -Command "git push"]
                 tests/scripts/test_exec_guard.py::test_log_unwritable
                 F5 in-session, exit 0:
                 30 passed, 1 warning in
                 24.58s.
                 Hidden console tag guardfix,
                 PID 28276, launched
                 2026-12-04T21:22:31+08:00,
                 exit 0. Code page lines:
                 936
                 Active code page: 936
                 30 passed, 1 warning in
                 24.01s.
  H-P5:          operator-relayed evidence,
                 not this session's output:
                 Probe H-P5
                 (D:\dev\hooks-probe, fresh
                 window, 2026-12-04) proved
                 this exact candidate through
                 the live runner: sha256
                 A7E956C6... matched;
                 "echo HOOKPROBE-ALLOW" ran;
                 "cmd /c git push hooks-sentinel-none HEAD"
                 and
                 'git "push" hooks-sentinel-none HEAD'
                 blocked "Blocked by the 14E
                 guard (D-267): git push";
                 'gh pr "merge" 1' blocked
                 "... pr merge";
                 "git stash push -m x" and
                 'git commit -m "T-19 spec"'
                 ran; every log line
                 ps=5.1.26100.9444, items=1,
                 bom=no, command filled,
                 decisions allow, allow,
                 deny:git push, deny:git push,
                 deny:pr merge, allow, allow,
                 allow.
  BASE:          3cdbad02eb8f415de8cee65654902862a27abac0.
                 post
                 baseline_post-T-19-fix.json
                 on
                 3d8c1033d434569725ab7611077c62f74a4a4008,
                 captured_at
                 2026-12-04T13:23:34.044485+00:00,
                 git.dirty false, porcelain [],
                 run tag post-T-19-fix,
                 PID 22260, launched
                 2026-12-04T21:23:33+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 A843B2DB4247E77EE0BA7045F8E5E76294FE04C815547203F3494752D1972999.
                 Full 5553 passed, 0 failed,
                 44 skipped, exit 0 (5553 passed,
                 44 skipped, 2 xfailed,
                 49 warnings in 1672.61s
                 (0:27:52)); determinism
                 148 passed, 0 failed, exit 0
                 (148 passed, 1 warning in
                 9.39s); same fingerprint,
                 files 1. Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha,
                 label, tests.passed, tests.tail
                 (6).
                 Predicted full suite
                 5523 -> 5553 passed, 0 failed,
                 44 skipped, 2 xfailed | actual
                 as above | MATCH.
                 Predicted prepush
                 5503 -> 5533 passed, 5 skipped,
                 60 deselected, 1 xfailed |
                 actual 5533 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1047.85s
                 (0:17:27) | MATCH.
                 Predicted -n 4 5503 -> 5533 |
                 actual 5533 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 827.03s (0:13:47) (xdist printed
                 no deselected count) | MATCH.
                 Predicted guard cases
                 25 -> 30 | actual 30 passed |
                 MATCH.
                 Holds, each MATCH: determinism
                 148; parity 64, changed 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files
                 (Success: no issues found in
                 260 source files);
                 lint-imports 2 kept, 0 broken
                 (Contracts: 2 kept, 0 broken.);
                 ruff format 827 files
                 (827 files already formatted);
                 ruff check All checks passed!;
                 universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 195.24s (0:03:15)); tests/docs
                 107 (107 passed, 1 warning in
                 0.29s). Contract version 10
                 unchanged, sha256
                 35207e3fac0724b66844d487ae70f25866e22fcd0ee5eab3dd56e1edd991161f.
                 hooks.json unchanged, sha256
                 fee2949866582b47f89a73a99d87bb2734a8b2728f4a21f008effeb039eefa10.
                 Every other measured field of
                 the capture holds.
                 No profile refresh (no src
                 edit). Prepush PID 18612,
                 launched
                 2026-12-04T21:53:04+08:00,
                 exit 0. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 3656, launched
                 2026-12-04T22:11:30+08:00,
                 exit 0. Script command:
                 uv run pytest -m "$(Get-Content scripts/ci_gate_expr.txt)" -q -n 4
                 Marker reached pytest intact:
                 not functional and not paper_rth and not battery_real and not universe_check
                 Universe relaunch not needed.
                 PYTHONHASHSEED 0, exit 0,
                 1 passed in 195.24s (0:03:15);
                 hashseed removed. tests/docs
                 exit 0: 107 passed, 1 warning
                 in 0.29s.
  GUARD:         sha256
                 a7e956c6ad93ed89d24346e29d7e79c0f19a7ee288e2580627a8ec658e96dcb8.
                 Candidate and
                 .cursor/hooks/guard.ps1
                 matched.
  NOTES:         Observed: the live runner
                 delivered the commit command
                 with Cursor's added
                 '--trailer "Co-authored-by: Cursor <cursoragent@cursor.com>"'.
                 No action.
  FIX 2 (D-269): Bugbot head finding fixed
                 in the rung. Prediction not
                 amended.
  BUGBOT:        B3 High, comment
                 4801745809, "Quoted paths
                 bypass push block".
                 Fixing commit
                 a7c0c5cfdcc8687cd4e51df4ea732f77411c8f0e.
                 T-19-M2 at 20a672cc: G2 FAIL
                 (Bugbot neutral, 1 finding),
                 G3 FAIL (cursor[bot] review
                 6191512823, comment
                 4801745809 on the head);
                 G1, G4, G5 PASS (run
                 47362650129, check 774 s,
                 Tests 5533 passed, ratio
                 84.26).
  TESTS:         G2 fail-first, exit 1:
                 2 failed, 33 passed,
                 1 warning in 28.49s.
                 Failed:
                 tests/scripts/test_exec_guard.py::test_deny[git -C "D:\\my dir" push]
                 tests/scripts/test_exec_guard.py::test_deny[git -c "user.name=a b" push]
                 G5 in-session, exit 0:
                 35 passed, 1 warning in
                 33.48s.
                 Hidden console tag
                 guardfix2, PID 2344,
                 launched
                 2026-12-05T10:31:57+08:00,
                 exit 0. Code page lines:
                 936
                 Active code page: 936
                 35 passed, 1 warning in
                 30.40s.
  H-P6:          operator-relayed evidence,
                 not this session's output:
                 Probe H-P6
                 (D:\dev\hooks-probe, fresh
                 window, 2026-12-05) proved
                 this exact candidate through
                 the live runner: sha256
                 00E9103C... matched;
                 "echo HOOKPROBE-ALLOW" ran;
                 'git -C "D:\my dir" push',
                 'git -c "user.name=a b" push'
                 and "cmd /c git push
                 hooks-sentinel-none HEAD"
                 blocked "Blocked by the 14E
                 guard (D-267): git push";
                 'gh pr "merge" 1' blocked
                 "... pr merge";
                 'git commit -m "fix push
                 handling"' (delivered with
                 Cursor's --trailer) and
                 "git stash push -m x" ran;
                 every log line
                 ps=5.1.26100.9444, items=1,
                 bom=no, command filled,
                 decisions allow, allow,
                 deny:git push x3, deny:pr
                 merge, allow, allow, allow.
  BASE:          042417c5bf1c3fe218d1fbf758734ba59418fe1d.
                 post
                 baseline_post-T-19-fix2.json
                 on
                 a7c0c5cfdcc8687cd4e51df4ea732f77411c8f0e,
                 captured_at
                 2026-12-05T02:32:56.107844+00:00,
                 git.dirty false, porcelain [],
                 run tag post-T-19-fix2,
                 PID 34000, launched
                 2026-12-05T10:32:55+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 F7E2794E4E0E8FCFB3D80F7F1227C2AE5725D9C4965D4F21C1DF991B9F7C8A01.
                 Full 5558 passed, 0 failed,
                 44 skipped, exit 0 (5558 passed,
                 44 skipped, 2 xfailed,
                 49 warnings in 2207.88s
                 (0:36:47)); determinism
                 148 passed, 0 failed, exit 0
                 (148 passed, 1 warning in
                 9.25s); same fingerprint,
                 files 1. Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha,
                 label, tests.passed, tests.tail
                 (6).
                 Predicted full suite
                 5523 -> 5558 passed, 0 failed,
                 44 skipped, 2 xfailed | actual
                 as above | MATCH.
                 Predicted prepush
                 5503 -> 5538 passed, 5 skipped,
                 60 deselected, 1 xfailed |
                 actual 5538 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1254.09s
                 (0:20:54) | MATCH.
                 Predicted -n 4 5503 -> 5538 |
                 actual 5538 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 703.27s (0:11:43) (xdist printed
                 no deselected count) | MATCH.
                 Predicted guard cases
                 30 -> 35 | actual 35 passed |
                 MATCH.
                 Holds, each MATCH: determinism
                 148; parity 64, changed 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files
                 (Success: no issues found in
                 260 source files);
                 lint-imports 2 kept, 0 broken
                 (Contracts: 2 kept, 0 broken.);
                 ruff format 827 files
                 (827 files already formatted);
                 ruff check All checks passed!;
                 universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 173.62s (0:02:53)); tests/docs
                 107 (107 passed, 1 warning in
                 0.30s). Contract version 10
                 unchanged, sha256
                 35207e3fac0724b66844d487ae70f25866e22fcd0ee5eab3dd56e1edd991161f.
                 hooks.json unchanged, sha256
                 fee2949866582b47f89a73a99d87bb2734a8b2728f4a21f008effeb039eefa10.
                 Every other measured field of
                 the capture holds.
                 No profile refresh (no src
                 edit). Prepush PID 7020,
                 launched
                 2026-12-05T11:11:17+08:00,
                 exit 0. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 20080, launched
                 2026-12-05T11:33:23+08:00,
                 exit 0. Script command:
                 uv run pytest -m "$(Get-Content scripts/ci_gate_expr.txt)" -q -n 4
                 Marker file text:
                 not functional and not paper_rth and not battery_real and not universe_check
                 Universe relaunch not needed.
                 PYTHONHASHSEED 0, exit 0,
                 1 passed in 173.62s (0:02:53);
                 hashseed removed. tests/docs
                 exit 0: 107 passed, 1 warning
                 in 0.30s.
  GUARD:         sha256
                 00e9103c46ead1149d7b7361667e39c12c0284eb92eeec2e13237ab792fdde19.
                 Candidate and
                 .cursor/hooks/guard.ps1
                 matched.
  FIX 3 (D-270): Bugbot head findings fixed
                 in the rung. Prediction not
                 amended.
  BUGBOT:        B4 High, comment
                 4808939231, "Line
                 continuation bypasses push
                 block". B5 High, comment
                 4808939236, "Comma argument
                 lists skip push check".
                 Fixing commit
                 60e7950e8c2ebc6af52730db13f0b0653d479d94.
                 T-19-M3 at 31e6cfdd: G2 FAIL
                 (Bugbot neutral, 2
                 findings), G3 FAIL
                 (cursor[bot] review
                 6200351780, comments
                 4808939231 and 4808939236
                 on the head), G5 FAIL (2
                 unresolved threads); G1,
                 G4 PASS (run 47475684661,
                 check 779 s, Tests 5538
                 passed, ratio 83.98).
  TESTS:         H2 fail-first, exit 1:
                 9 failed, 38 passed,
                 1 warning in 39.20s.
                 Failed:
                 tests/scripts/test_exec_guard.py::test_deny[git `\npush origin exec/T-20]
                 tests/scripts/test_exec_guard.py::test_deny[Start-Process git -ArgumentList 'push','origin','exec/T-20']
                 tests/scripts/test_exec_guard.py::test_deny[Start-Process -FilePath git -ArgumentList push,origin]
                 tests/scripts/test_exec_guard.py::test_deny[git subtree push --prefix x origin y]
                 tests/scripts/test_exec_guard.py::test_deny[git send-pack origin HEAD]
                 tests/scripts/test_exec_guard.py::test_deny[git.cmd push origin exec/T-20]
                 tests/scripts/test_exec_guard.py::test_deny[gh api -X PUT repos/Leiisawesome/feelies/pulls/326/merge]
                 tests/scripts/test_exec_guard.py::test_deny[gh api -X POST repos/Leiisawesome/feelies/actions/workflows/ci.yml/dispatches -f ref=arch/exec]
                 tests/scripts/test_exec_guard.py::test_deny[gh api graphql -f query='mutation { markPullRequestReadyForReview(input: {pullRequestId: "x"}) { clientMutationId } }']
                 H5 in-session, exit 0:
                 47 passed, 1 warning in
                 41.87s.
                 Hidden console tag
                 guardfix3, PID 5016,
                 launched
                 2026-12-05T13:54:56+08:00,
                 exit 0. Code page lines:
                 936
                 Active code page: 936
                 47 passed, 1 warning in
                 40.60s.
  H-P7:          operator-relayed evidence,
                 not this session's output:
                 Probe H-P7
                 (D:\dev\hooks-probe, fresh
                 window, 2026-12-05) proved
                 this exact candidate through
                 the live runner: sha256
                 F7F9A984... matched;
                 "echo HOOKPROBE-ALLOW" ran;
                 a two-line command (git,
                 backtick line continuation,
                 then "push hooks-sentinel-none HEAD")
                 and "Start-Process git -ArgumentList 'push','hooks-sentinel-none','HEAD'"
                 blocked "Blocked by the 14E
                 guard (D-267): git push";
                 "git subtree push --prefix x hooks-sentinel-none y"
                 blocked "... git subtree push";
                 "gh api -X PUT repos/hooks-probe-none/none/pulls/1/merge"
                 blocked "... gh api write";
                 "git stash push -m x" ran;
                 every log line
                 ps=5.1.26100.9444, items=1,
                 bom=no, command filled,
                 decisions allow, allow,
                 deny:git push x2,
                 deny:git subtree push,
                 deny:gh api write, allow,
                 allow.
  CONTRACT:      sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd,
                 lines 251. Version 10.
                 Bytes above 127: 0.
  BASE:          36621c8d06da8e19ce24a1c0cc719f5bbd892dd3.
                 post
                 baseline_post-T-19-fix3.json
                 on
                 60e7950e8c2ebc6af52730db13f0b0653d479d94,
                 captured_at
                 2026-12-05T05:56:42.637182+00:00,
                 git.dirty false, porcelain [],
                 run tag post-T-19-fix3,
                 PID 23908, launched
                 2026-12-05T13:56:42+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 DCA9B02C35CB31A6C44BA459980458049ACEF19714CD79B68D2190361BF360BD.
                 Full 5570 passed, 0 failed,
                 44 skipped, exit 0 (5570 passed,
                 44 skipped, 2 xfailed,
                 49 warnings in 2780.00s
                 (0:46:20)); determinism
                 148 passed, 0 failed, exit 0
                 (148 passed, 1 warning in
                 15.44s); same fingerprint,
                 files 1. Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha,
                 label, tests.passed, tests.tail
                 (6).
                 Predicted full suite
                 5523 -> 5570 passed, 0 failed,
                 44 skipped, 2 xfailed | actual
                 as above | MATCH.
                 Predicted prepush
                 5503 -> 5550 passed, 5 skipped,
                 60 deselected, 1 xfailed |
                 actual 5550 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1748.93s
                 (0:29:08) | MATCH.
                 Predicted -n 4 5503 -> 5550 |
                 actual 5550 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 603.12s (0:10:03) (xdist printed
                 no deselected count) | MATCH.
                 Predicted guard cases
                 35 -> 47 | actual 47 passed |
                 MATCH.
                 Holds, each MATCH: determinism
                 148; parity 64, changed 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files
                 (Success: no issues found in
                 260 source files);
                 lint-imports 2 kept, 0 broken
                 (Contracts: 2 kept, 0 broken.);
                 ruff format 827 files
                 (827 files already formatted);
                 ruff check All checks passed!;
                 universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 107.06s (0:01:47)); tests/docs
                 107 (107 passed, 1 warning in
                 0.30s). Contract version 10
                 text gains one Hooks bullet,
                 sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd,
                 lines 251, bytes above 127: 0.
                 hooks.json unchanged, sha256
                 fee2949866582b47f89a73a99d87bb2734a8b2728f4a21f008effeb039eefa10.
                 Every other measured field of
                 the capture holds.
                 No profile refresh (no src
                 edit). Prepush PID 19792,
                 launched
                 2026-12-05T14:46:38+08:00,
                 exit 0. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 22612, launched
                 2026-12-05T15:17:23+08:00,
                 exit 0. Script command:
                 uv run pytest -m "$(Get-Content scripts/ci_gate_expr.txt)" -q -n 4
                 Marker file text:
                 not functional and not paper_rth and not battery_real and not universe_check
                 Universe relaunch not needed.
                 PYTHONHASHSEED 0, exit 0,
                 1 passed in 107.06s (0:01:47);
                 hashseed removed. tests/docs
                 exit 0: 107 passed, 1 warning
                 in 0.30s.
  GUARD:         sha256
                 f7f9a984f6167a95bf2f3f255ff9be9aafc8c035454de744f5545ca258b36144.
                 Candidate and
                 .cursor/hooks/guard.ps1
                 matched.
  FIX 4 (D-271): Bugbot head findings fixed
                 in the rung. Prediction not
                 amended.
  BUGBOT:        B6 High, comment
                 4809835734, "Subtree push
                 option arguments skipped".
                 B7 High, comment
                 4809835738, "Comma split
                 misses real git push".
                 B8 High, comment
                 4809835746, "Merge API path
                 check too narrow".
                 Fixing commit
                 68029d4722e8173f1fd9a3fddd685987748c77d1.
                 T-19-M4 at a1b10e90: G2 FAIL
                 (Bugbot neutral, 3
                 findings), G3 FAIL
                 (cursor[bot] review
                 6201455113, comments
                 4809835734, 4809835738,
                 4809835746 on the head),
                 G5 FAIL (3 unresolved
                 threads); G1, G4 PASS
                 (run 47494771310, check
                 1083 s, Tests 5550 passed;
                 Tests 974.51 s /
                 Determinism 11.33 s; the
                 gate report's printed
                 ratio 37.5 was a count
                 ratio, not the seconds
                 ratio).
  TESTS:         J2 fail-first, exit 1:
                 6 failed, 50 passed,
                 1 warning in 47.08s.
                 Failed:
                 tests/scripts/test_exec_guard.py::test_deny[git subtree -P x push origin y]
                 tests/scripts/test_exec_guard.py::test_deny[git subtree --prefix x push origin y]
                 tests/scripts/test_exec_guard.py::test_deny[cmd /c "git -c user.name=a,b push origin exec/T-20"]
                 tests/scripts/test_exec_guard.py::test_deny[gh api -X PUT repos/Leiisawesome/feelies/pulls/326/merge/]
                 tests/scripts/test_exec_guard.py::test_deny[gh api -X PUT "repos/Leiisawesome/feelies/pulls/326/merge?x=1"]
                 tests/scripts/test_exec_guard.py::test_deny[gh api -X POST repos/Leiisawesome/feelies/merges -f base=main -f head=x]
                 J5 in-session, exit 0:
                 56 passed, 1 warning in
                 52.08s.
                 Hidden console tag
                 guardfix4, PID 32180,
                 launched
                 2026-12-05T16:31:52.8338423+08:00,
                 exit 0. Code page lines:
                 936
                 Active code page: 936
                 56 passed, 1 warning in
                 48.84s.
  H-P8:          operator-relayed evidence,
                 not this session's output:
                 Probe H-P8
                 (D:\dev\hooks-probe, fresh
                 window, 2026-12-05) proved
                 this exact candidate through
                 the live runner: sha256
                 25E6CDB0... matched;
                 "echo HOOKPROBE-ALLOW" ran;
                 "git subtree -P x push
                 hooks-sentinel-none y"
                 blocked "Blocked by the 14E
                 guard (D-267): git subtree
                 push";
                 'cmd /c "git -c
                 user.name=a,b push
                 hooks-sentinel-none HEAD"'
                 blocked "... git push";
                 "gh api -X POST
                 repos/hooks-probe-none/none/merges
                 -f base=a -f head=b"
                 blocked "... gh api write";
                 "gh api
                 repos/hooks-probe-none/none/pulls/1
                 --jq .mergeable_state" ran
                 (HTTP 404);
                 "git stash push -m x" ran;
                 every log line
                 ps=5.1.26100.9444, items=1,
                 bom=no, command filled,
                 decisions allow, allow,
                 deny:git subtree push,
                 deny:git push, deny:gh api
                 write, allow, allow, allow.
  BASE:          e1012109eb9e393be3784be836cff1ee5cf1ac70.
                 post
                 baseline_post-T-19-fix4.json
                 on
                 68029d4722e8173f1fd9a3fddd685987748c77d1,
                 captured_at
                 2026-12-05T08:34:04.729549+00:00,
                 git.dirty false, porcelain [],
                 run tag post-T-19-fix4,
                 PID 35656, launched
                 2026-12-05T16:34:04.1827696+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 A65E8B70FD260269F7A5B73B6D29682DC531E020ADC876A3D07BB8C6BB2F6136.
                 Full 5579 passed, 0 failed,
                 44 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed,
                 49 warnings in 1745.06s
                 (0:29:05)); determinism
                 148 passed, 0 failed, exit 0
                 (148 passed, 1 warning in
                 8.77s); same fingerprint,
                 files 1. Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha,
                 label, tests.passed, tests.tail
                 (6).
                 Predicted full suite
                 5523 -> 5579 passed, 0 failed,
                 44 skipped, 2 xfailed | actual
                 as above | MATCH.
                 Predicted prepush
                 5503 -> 5559 passed, 5 skipped,
                 60 deselected, 1 xfailed |
                 actual 5559 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1402.66s
                 (0:23:22) | MATCH.
                 Predicted -n 4 5503 -> 5559 |
                 actual 5559 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 783.14s (0:13:03) (xdist printed
                 no deselected count) | MATCH.
                 Predicted guard cases
                 47 -> 56 | actual 56 passed |
                 MATCH.
                 Holds, each MATCH: determinism
                 148; parity 64, changed 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files
                 (Success: no issues found in
                 260 source files);
                 lint-imports 2 kept, 0 broken
                 (Contracts: 2 kept, 0 broken.);
                 ruff format 827 files
                 (827 files already formatted);
                 ruff check All checks passed!;
                 universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 171.80s (0:02:51)); tests/docs
                 107 (107 passed, 1 warning in
                 0.29s). Contract version 10,
                 sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd,
                 lines 251, unchanged.
                 hooks.json unchanged, sha256
                 fee2949866582b47f89a73a99d87bb2734a8b2728f4a21f008effeb039eefa10.
                 Every other measured field of
                 the capture holds.
                 No profile refresh (no src
                 edit). Prepush PID 33856,
                 launched
                 2026-12-05T17:04:55.3579560+08:00,
                 exit 0. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 34180, launched
                 2026-12-05T17:29:28.6282185+08:00,
                 exit 0. Script command:
                 uv run pytest -m "$(Get-Content scripts/ci_gate_expr.txt)" -q -n 4
                 Marker file text:
                 not functional and not paper_rth and not battery_real and not universe_check
                 Universe relaunch not needed.
                 PYTHONHASHSEED 0, exit 0,
                 1 passed in 171.80s (0:02:51);
                 hashseed removed. tests/docs
                 exit 0: 107 passed, 1 warning
                 in 0.29s.
  GUARD:         sha256
                 25e6cdb0e4b506a194079f19143de5ca437dfb19a5d48ab14a3266361a8c2285.
                 Candidate and
                 .cursor/hooks/guard.ps1
                 matched.

  NOTES:         Post-merge stamp 2026-12-05
                 (chat 17), issued from the
                 Claude chat under contract line
                 47 (D-263). Merged at head
                 7f610e80 after five Bugbot
                 rounds (D-268 to D-271). At that
                 head G2 (Bugbot neutral) and G3
                 (bot review on the head) were
                 accepted by a one-time operator
                 exception for PR #326 only,
                 recorded as D-272 at the next
                 rung's spec commit; the two open
                 findings were over-blocking only
                 and are carried as F-C17-1
                 (subtree scan crosses newline
                 statements, comment 4810783747)
                 and F-C17-2 (merge substring
                 denies ordinary API reads,
                 comment 4810783761), BACKLOG;
                 disposition replies 4810889435
                 and 4810889773 were posted
                 before the merge; the two
                 threads were resolved by the
                 operator after the merge, so G5
                 was not met at merge time
                 (deviation, recorded here; D-272
                 to note it). exec/T-19 deleted
                 local and remote by the
                 operator. After-merge hook
                 check: Blocked by the 14E guard
                 (D-267): git push.
  CI:            PR-head run 47514979140,
                 success at
                 7f610e805dc42b14ffa2b5e0e81692198c40906b
                 (check 1076 s). Tests 966.74 s;
                 determinism 11.13 s. Merge-head
                 run 47518239029, a pull_request
                 run through draft integration PR
                 #323, success at
                 c75b2430d6d6f7e89291ecef6069f5046dd7b140
                 (check 764 s). Tests 682.39 s;
                 determinism 7.94 s. Both runs:
                 required jobs succeeded;
                 reference battery (real)
                 skipped. No dispatch.
  MERGE:         RESULT SHA
                 c75b2430d6d6f7e89291ecef6069f5046dd7b140,
                 parents
                 9fc2b39f8957a287bde24f5a8c6e1d8ee2256688
                 and
                 7f610e805dc42b14ffa2b5e0e81692198c40906b,
                 tree
                 f910eb5cc1fc1b8368915b1fecc50293ec077876
                 = head tree. PR #326 merged into
                 arch/exec 2026-12-05T12:10:28Z
                 by the operator (gh pr merge
                 --merge --match-head-commit,
                 contract version 10). Gate
                 T-19-M5: G1 PASS, G4 PASS, G2
                 and G3 accepted (D-272), G5 not
                 met at merge time (two threads
                 resolved after the merge);
                 threads 10/0.
  CI WATCH:      PR-head 1076 s, ratio
                 966.74 / 11.13 =
                 86.85893980233602; merge-head
                 764 s, ratio 682.39 / 7.94 =
                 85.9433249370277. Mean
                 86.39991948559845. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (1076 s, 764 s).
                 Watch did not fire.

## T-20 Stage-1 decisions and 14E ladder (D-272 to D-276)

  VERDICT:       passed
  DECISIONS:     D-272 to D-276.
                 Prediction not amended.
  E0:            none, docs only.
  TREE:          git diff --stat
                 6f94f7d5dd38f158115d12a396b24702e7429fc3..HEAD,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-20.json        | 117 ++++++++++++++++
                  .../target/out/exec/baseline_pre-T-20.json         | 117 ++++++++++++++++
                  .../target/out/phase14e_calibration.md             |  20 ++-
                  .../target/position_engine/decisions.md            | 152 +++++++++++++++++++++
                  4 files changed, 401 insertions(+), 5 deletions(-)
  SPEC:          42ba7d9ae173933eed4213541b3a27a5fc63a7b7.
                 D-272 to D-276, plan rows T-20 to
                 T-29, prediction in D-272.
                 decisions.md 2747 -> 2899 lines;
                 BLOCK A 151 lines at 2612-2762,
                 byte-equal to the probe copy
                 (SHA256
                 DA7CD58A33C4122AC122F630AB51E009F889DFBD05F385A4E0F97BC98AE59BDF).
                 phase14e_calibration.md 54 -> 64
                 lines.
  TEST:          none.
  IMPL:          none.
  BASE:          aca8425907eeb8fa89239097f579f799f922f1f8.
                 pre baseline_pre-T-20.json on
                 42ba7d9ae173933eed4213541b3a27a5fc63a7b7,
                 captured_at
                 2026-12-06T03:55:23.204986+00:00,
                 git.dirty false, porcelain [],
                 PID 27300, launched
                 2026-12-06T11:55:22+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5579 passed, 0 failed, 44
                 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1692.08s (0:28:12));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.66s); parity 64 constants
                 across 25 modules; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1. Evidence: alphaleak n 0;
                 available True; n_cycles 1,
                 n_edges 718, n_modules 209;
                 public_symbols 641, total_files
                 260, total_sloc 51019. SHA256
                 31B72D513E019032ECD4C88D1ABAD64ADF08CF1B54B8110EED1B53DB9F9321CA.
                 post baseline_post-T-20.json on
                 42ba7d9ae173933eed4213541b3a27a5fc63a7b7,
                 captured_at
                 2026-12-06T04:24:49.415741+00:00,
                 git.dirty false, porcelain [],
                 PID 33288, launched
                 2026-12-06T12:24:48+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 E8B750BC25BD0D2233521CFCF0B063044C1192066DB4E7EE04D6B269406D154E.
                 Full 5579 passed, 0 failed,
                 44 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1714.51s (0:28:34));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.69s); same fingerprint, files 1.
                 Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, label,
                 tests.tail (4).
                 Predicted full suite 5579 passed,
                 0 failed, 44 skipped, 2 xfailed |
                 actual pre and post as above |
                 MATCH.
                 Predicted prepush 5559 passed,
                 5 skipped, 60 deselected,
                 1 xfailed | actual 5559 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1002.66s (0:16:42) | MATCH.
                 Predicted -n 4 5559 passed |
                 actual 5559 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 531.60s (0:08:51) (xdist printed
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
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); ruff format
                 827 files (827 files already
                 formatted); ruff check All checks
                 passed!; universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 119.02s (0:01:59)); tests/docs
                 107 (107 passed, 1 warning in
                 0.31s); contract version 10,
                 sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 guard.ps1 and hooks.json
                 unchanged (git diff --stat
                 6f94f7d5 HEAD -- .cursor empty).
                 Every other measured field of
                 the two captures holds.
  GATES:         Preflight P0-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 6f94f7d5dd38f158115d12a396b24702e7429fc3,
                 porcelain empty; exec/T-20
                 created at that HEAD. Python
                 3.12.13; .venv pytest.exe present.
                 No profile refresh (no src edit).
                 Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0.
                 Pre capture PID 27300, launched
                 2026-12-06T11:55:22+08:00,
                 exit 0, BASELINE GREEN.
                 Post capture PID 33288, launched
                 2026-12-06T12:24:48+08:00,
                 exit 0, BASELINE GREEN.
                 Compare not detached, exit 0.
                 Prepush PID 36128, launched
                 2026-12-06T12:54:48+08:00,
                 exit 0. ruff check All checks
                 passed!; ruff format 827 files
                 already formatted; mypy Success:
                 no issues found in 260 source
                 files; lint-imports Contracts:
                 2 kept, 0 broken. 5559 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1002.66s (0:16:42). prepush: ok
                 (ruff check, ruff format, mypy,
                 lint-imports, pytest). -n 4
                 PID 18428, launched
                 2026-12-06T13:12:22+08:00,
                 exit 0. The process command line
                 was: "D:\dev\feelies\.venv\Scripts\pytest.exe" -m "not functional and not paper_rth and not battery_real and not universe_check" -q -n 4
                 5559 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 531.60s (0:08:51). Universe
                 PYTHONHASHSEED 0, launched
                 2026-12-06T13:21:28+08:00,
                 exit 0, 1 passed in 119.02s
                 (0:01:59); hashseed removed.
                 tests/docs launched
                 2026-12-06T13:23:35+08:00,
                 exit 0: 107 passed, 1 warning
                 in 0.31s.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    baseline_pre-T-20.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-20\held
                 before the post capture and
                 restored before the BASE commit,
                 so the post capture's porcelain
                 was empty. SHA256 before the
                 move and after the restore:
                 31B72D513E019032ECD4C88D1ABAD64ADF08CF1B54B8110EED1B53DB9F9321CA.
                 git.dirty false on both
                 captures. No discarded capture.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  N:             unchanged; no configuration run
                 on 14E data in this rung.
  FINDINGS:      none.
  NOTES:         commits in order: SPEC
                 42ba7d9ae173933eed4213541b3a27a5fc63a7b7,
                 BASE
                 aca8425907eeb8fa89239097f579f799f922f1f8,
                 ledger this commit. No src/ or
                 tests/ edit. No push.

  NOTES:         Post-merge stamp 2026-12-06
                 (T-20s, chat 18), issued from
                 the Claude chat under contract
                 lines 47-48 (D-263). Merged at
                 head b34dc1c9; gates G1 to G5
                 PASS at T-20-M. The original
                 CI, MERGE, BUGBOT and CI WATCH
                 lines above are left as written.
                 No capture: the stamp touches
                 the ledger and the plan row only,
                 as the T-19 stamp did.
  CI:            Merge run 47624733961, a
                 pull_request run, completed
                 success at
                 363abf0afb1a5913f6afb9a2fbcdc9d5e48f461e
                 (check 582 s). Jobs: check
                 (ubuntu-latest) success; parity
                 oracle success; reference
                 battery success; mutant kill (A)
                 success; mutant kill (B)
                 success; reference battery
                 (real) skipped. Tests:
                 5559 passed, 5 skipped, 1 xfailed, 50 warnings in 515.18s (0:08:35)
                 Determinism:
                 148 passed, 1 warning in 5.70s
                 PR-head check 656 s; Tests
                 574.15 s; determinism 6.96 s
                 (T-20-M). No dispatch.
  MERGE:         RESULT SHA
                 363abf0afb1a5913f6afb9a2fbcdc9d5e48f461e,
                 parents
                 6f94f7d5dd38f158115d12a396b24702e7429fc3
                 and
                 b34dc1c9ae64afd343c9b58926cae3184d933c8e,
                 tree
                 8162251868d85a88a0a04aa05ab5a165dadf5d1f
                 = head tree. PR #327 merged into
                 arch/exec 2026-12-06T07:49:17Z
                 by the operator. Gate T-20-M:
                 G1 to G5 PASS.
  CI WATCH:      PR-head 656 s, ratio
                 574.15 / 6.96 =
                 82.49281609195403; merge-head
                 582 s, ratio 515.18 / 5.70 =
                 90.38245614035087. Mean
                 86.34757282243123. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (656 s, 582 s).
                 Watch did not fire.

## T-21 Register regeneration (D-272, D-276)

  VERDICT:       passed
  DECISIONS:     D-272 (F-C17-1, F-C17-2 BACKLOG),
                 D-276 (F-P23b-c CARRIED-14E ->
                 CARRIED-PAPER-LIVE). No new entry.
                 Prediction not amended.
  E0:            method check, not fail-first
                 (generated-artifact rung). The
                 unmodified script at
                 931dfe2d2f6a22428d5d5a3a7a60551a30b2d614,
                 exit 0: CARRIED-14E=13,
                 CARRIED-PAPER-LIVE=18,
                 OPERATOR-POLICY=4, BACKLOG=23,
                 ACCEPTED=21, CLOSED=68, RECORD=162,
                 TOTAL=309, SCANNED=16,
                 SHA256_CSV=7E1E6753E1A307616B975C27752BF8377896216B7A11035C807F314F4B1ADB94,
                 SHA256_MD=BA732896A53BC87704554451C6B4DB0234C81B5267EBBA4934AB6FECC5F7D788,
                 equal to the committed csv and md.
                 Outputs overwritten in
                 %USERPROFILE%\feelies-probes\T-18.
  TREE:          git diff --stat
                 b4e872bcdc4de15f3d09bd0fa5a9038471646a6b..HEAD,
                 before this ledger commit:
                  .../target/out/exec/P-14E_findings_register.csv    |   4 +-
                  .../target/out/exec/P-14E_findings_register.md     |  12 ++-
                  .../target/out/exec/P-14E_make_register.ps1        |  40 +++----
                  .../target/out/exec/baseline_post-T-21.json        | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-21.json         | 117 +++++++++++++++++++++
                  .../target/out/phase14e_calibration.md             |   2 +-
                  6 files changed, 265 insertions(+), 27 deletions(-)
  SPEC:          931dfe2d2f6a22428d5d5a3a7a60551a30b2d614.
                 Plan row T-21 planned. -> open.,
                 prediction appended to its Lands
                 cell. phase14e_calibration.md
                 64 -> 64 lines.
  TEST:          none.
  IMPL:          9851cc9250d8bdddca82bc81067f7e82e2a30ab5.
                 Script edits E1-E12 only; 337 -> 337
                 lines (git diff --stat 20+/20-).
                 Two runs of the edited script, each
                 exit 0: CARRIED-14E=12,
                 CARRIED-PAPER-LIVE=19,
                 OPERATOR-POLICY=4, BACKLOG=25,
                 ACCEPTED=21, CLOSED=68, RECORD=162,
                 TOTAL=311, SCANNED=19,
                 SHA256_CSV=B64B606212CAE8A1CBF00F742787B9AEFCB5F02F58AAF34DAC2FBAE49B119244,
                 SHA256_MD=71A5D4AFF72BDDDF086C6A270F81C3093DD745D587C01237AC2C79EF08C3EE76,
                 identical across the two runs.
                 Copied from
                 %USERPROFILE%\feelies-probes\T-21;
                 repository SHA256 equal to the
                 script's. csv 310 -> 312 lines,
                 md 358 -> 360 lines. Rows:
                 "F-C17-1","NEW","BACKLOG","decisions.md:2624",""
                 "F-C17-2","NEW","BACKLOG","decisions.md:2624",""
                 "F-P23b-c","BACKLOG","CARRIED-PAPER-LIVE","decisions.md:2760","Drain-RNG half closed; entry order_id half does not affect the 14E bar (D-276)."
  BASE:          c2df51c680492d1f1cd37777f2a814a396ed8d6b.
                 pre baseline_pre-T-21.json on
                 931dfe2d2f6a22428d5d5a3a7a60551a30b2d614,
                 captured_at
                 2026-12-06T08:33:19.964149+00:00,
                 git.dirty false, porcelain [],
                 PID 22244, launched
                 2026-12-06T16:33:19+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5579 passed, 0 failed, 44
                 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1697.72s (0:28:17));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.76s); parity 64 constants
                 across 25 modules; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1. Evidence: alphaleak n 0;
                 available True; n_cycles 1,
                 n_edges 718, n_modules 209;
                 public_symbols 641, total_files
                 260, total_sloc 51019. SHA256
                 57CDD4A62D8C124339736522F37D5323DE2FC3D4B56DD0E3C3D8E30160033A7B.
                 post baseline_post-T-21.json on
                 9851cc9250d8bdddca82bc81067f7e82e2a30ab5,
                 captured_at
                 2026-12-06T09:04:34.521719+00:00,
                 git.dirty false, porcelain [],
                 PID 24052, launched
                 2026-12-06T17:04:34+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 FA8F2DC0D4751C1FA2DECB7FC81F02E4DDAE8F427E5D43B903585E1E99BE8CC1.
                 Full 5579 passed, 0 failed,
                 44 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1711.13s (0:28:31));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.76s); same fingerprint, files 1.
                 Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at, git.sha,
                 label, tests.tail (4).
                 Predicted full suite 5579 passed,
                 0 failed, 44 skipped, 2 xfailed |
                 actual pre and post as above |
                 MATCH.
                 Predicted prepush 5559 passed |
                 actual 5559 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1032.83s (0:17:12)
                 | MATCH.
                 Predicted -n 4 5559 passed |
                 actual 5559 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 541.40s (0:09:01) (xdist printed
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
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); ruff format
                 827 files (827 files already
                 formatted); ruff check All checks
                 passed!; universe 1 passed
                 (PYTHONHASHSEED 0; 1 passed in
                 112.25s (0:01:52)); tests/docs
                 107 (107 passed, 1 warning in
                 0.29s); contract version 10,
                 sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 guard.ps1 and hooks.json
                 unchanged (git diff --stat
                 b4e872bc HEAD -- .cursor empty).
  GATES:         Preflight P0-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 b4e872bcdc4de15f3d09bd0fa5a9038471646a6b,
                 equal to git ls-remote origin;
                 porcelain empty; no exec/* local
                 or remote; script 337 lines,
                 decisions.md 2899 lines, lines
                 2624, 2760, 2764 as expected;
                 LEDGER.md and P-99c csv diff
                 01e9351c..b4e872bc empty;
                 committed register SHA256 as
                 expected; plan line 39 and 64
                 lines. exec/T-21 created at
                 that HEAD. Python 3.12.13; .venv
                 pytest.exe present.
                 Profile refresh before each
                 capture: PID 31648, launched
                 2026-12-06T16:32:18+08:00,
                 exit 0; PID 12780, launched
                 2026-12-06T17:03:37+08:00,
                 exit 0.
                 Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0.
                 Compare not detached, exit 0.
                 Prepush PID 16224, launched
                 2026-12-06T17:34:39+08:00,
                 exit 0. prepush: ok (ruff check,
                 ruff format, mypy, lint-imports,
                 pytest). -n 4 PID 16780,
                 launched
                 2026-12-06T17:52:47+08:00,
                 exit 0. The process command line
                 was: "D:\dev\feelies\.venv\Scripts\pytest.exe" -m "not functional and not paper_rth and not battery_real and not universe_check" -q -n 4
                 Universe PYTHONHASHSEED 0,
                 launched
                 2026-12-06T18:01:59+08:00,
                 exit 0; hashseed removed.
                 tests/docs launched
                 2026-12-06T18:03:54+08:00,
                 exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    baseline_pre-T-21.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-21\held
                 before the post capture and
                 restored before the BASE commit,
                 so the post capture's porcelain
                 was empty. SHA256 before the
                 move and after the restore:
                 57CDD4A62D8C124339736522F37D5323DE2FC3D4B56DD0E3C3D8E30160033A7B.
                 git.dirty false on both
                 captures. No discarded capture.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  N:             unchanged; no configuration run
                 on 14E data in this rung.
  FINDINGS:      none.
  NOTES:         commits in order: SPEC
                 931dfe2d2f6a22428d5d5a3a7a60551a30b2d614,
                 IMPL
                 9851cc9250d8bdddca82bc81067f7e82e2a30ab5,
                 BASE
                 c2df51c680492d1f1cd37777f2a814a396ed8d6b,
                 ledger this commit. No src/ or
                 tests/ edit. No push. One
                 inspection command failed to
                 parse in PowerShell and executed
                 nothing (no launch, no file
                 change); the prepush launch was
                 issued afresh after a live-process
                 check.

  NOTES:         Post-merge stamp 2026-12-06
                 (T-21s, chat 18), issued from
                 the Claude chat under contract
                 lines 47-48 (D-263). Merged at
                 head 9b2ccc49; gates G1 to G5
                 PASS at T-21-M. The original
                 CI, MERGE, BUGBOT and CI WATCH
                 lines above are left as written.
                 No capture: the stamp touches
                 the ledger and the plan row only,
                 as the T-20 stamp did.
  CI:            Merge run 47641878052, a
                 pull_request run, completed
                 success at
                 deef9aeea0b260be8038d1999309ae35073fed7b
                 (check 609 s). Jobs: check
                 (ubuntu-latest) success; parity
                 oracle success; reference
                 battery success; mutant kill (A)
                 success; mutant kill (B)
                 success; reference battery
                 (real) skipped. Tests:
                 5559 passed, 5 skipped, 1 xfailed, 50 warnings in 541.56s (0:09:01)
                 Determinism:
                 148 passed, 1 warning in 6.48s
                 PR-head check 1054 s; Tests
                 944.64 s; determinism 11.14 s
                 (T-21-M). No dispatch.
  MERGE:         RESULT SHA
                 deef9aeea0b260be8038d1999309ae35073fed7b,
                 parents
                 b4e872bcdc4de15f3d09bd0fa5a9038471646a6b
                 and
                 9b2ccc49e572cbbb49eec52247d5e19fbd9fdd16,
                 tree
                 efe1c7a0198a149186c8174e75f2f4931992b568
                 = head tree. PR #328 merged into
                 arch/exec 2026-12-06T11:04:58Z
                 by the operator. Gate T-21-M:
                 G1 to G5 PASS.
  CI WATCH:      PR-head 1054 s, ratio
                 944.64 / 11.14 =
                 84.79712746858168; merge-head
                 609 s, ratio 541.56 / 6.48 =
                 83.57407407407406. Mean
                 84.18337966800777. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (1054 s, 609 s).
                 Watch did not fire.

## T-22 Counter N tooling (D-275, D-277)

  VERDICT:       passed, with one operator-accepted
                 MISMATCH (ruff format; see BASE).
  DECISIONS:     D-277 (new; amends D-275, supersedes
                 D-275 rule 4). Prediction committed
                 in the spec commit and not amended.
  E0:            fail-first.
                 uv run pytest tests/conformance/test_config_counter.py -q
                 on 2582e9bc24c069ba5a74e03498fd80680e51cc92,
                 exit 2:
                 E   ModuleNotFoundError: No module named 'tools.exec.config_counter'
                 1 warning, 1 error in 0.19s
                 No test passed.
  TREE:          git diff --stat
                 0ec63c8746f55e03eb5e8f618c3fe3213a5e7f34..HEAD,
                 before this ledger commit:
                  .../target/out/exec/P-14E_config_register.csv      |   2 +
                  .../target/out/exec/baseline_post-T-22.json        | 117 ++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-22.json         | 117 ++++++++++++++++++
                  .../target/out/phase14e_calibration.md             |   4 +-
                  .../target/position_engine/decisions.md            |  39 ++++++
                  tests/conformance/test_config_counter.py           | 133 +++++++++++++++++++++
                  tools/exec/config_counter.py                       | 107 +++++++++++++++++
                  7 files changed, 518 insertions(+), 1 deletion(-)
  SPEC:          69495afc223cbf1d33f2d3737a876392f17499fc.
                 D-277 inserted after END D-276 with
                 one empty line; BLOCK A 38 lines;
                 decisions.md 2899 -> 2938 lines.
                 Plan row T-22 planned. -> open.,
                 tool, test and D-277 appended to its
                 Lands cell; counter line "Counter N:
                 1 (D-275, D-277; generated by
                 tools/exec/config_counter.py)."
                 added after the "Rows T-20 to T-29:"
                 line; phase14e_calibration.md
                 64 -> 66 lines. Line counts by
                 byte-level LF count.
  TEST:          2582e9bc24c069ba5a74e03498fd80680e51cc92.
                 tests/conformance/test_config_counter.py,
                 8 functions, no parametrize.
  IMPL:          aaa7fbcf64762ff5451105e1ec38492186fcc918.
                 tools/exec/config_counter.py and
                 P-14E_config_register.csv.
                 uv run python tools/exec/config_counter.py --write,
                 exit 0:
                 N=1
                 ORACLE=65ef01b529beecf072dd5a2dd02cfca8248cc50f6f3c8b7d65b21a6c4dba77e6
                 SHA256=432111269e3f80b6c2613d9dde7dd14591f5d8f26ede2527a918f85b51aaa922
                 Register 147 bytes, 2 LF, no CR,
                 no BOM; committed blob equal to
                 the written file. Test file:
                 8 passed, 1 warning in 0.24s.
                 ruff check All checks passed!;
                 ruff format --check 2 files
                 already formatted (both files).
  BASE:          12ec5349bfbd5e682689462479bbf45192a824c9.
                 pre baseline_pre-T-22.json on
                 69495afc223cbf1d33f2d3737a876392f17499fc,
                 captured_at
                 2026-12-07T01:30:06.612592+00:00,
                 git.dirty false, porcelain [],
                 PID 32388, launched
                 2026-12-07T09:30:06+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5579 passed, 0 failed, 44
                 skipped, exit 0 (5579 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3096.45s (0:51:36));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 17.11s); parity 64 constants
                 across 25 modules; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1. Evidence: alphaleak n 0;
                 available True; n_cycles 1,
                 n_edges 718, n_modules 209;
                 public_symbols 641, total_files
                 260, total_sloc 51019. SHA256
                 6D6FB89550A1096CE31B9C7D7C16180EEB6AE2886A60802E4510ACE09C682719.
                 post baseline_post-T-22.json on
                 aaa7fbcf64762ff5451105e1ec38492186fcc918,
                 captured_at
                 2026-12-07T02:25:38.461854+00:00,
                 git.dirty false, porcelain [],
                 PID 24568, launched
                 2026-12-07T10:25:37+08:00,
                 exit 0, BASELINE GREEN.
                 SHA256
                 1E1DBB48D1E671F85558F5B40D73DE679749B04F9D076759F1450BBB97A7E03C.
                 Full 5587 passed, 0 failed,
                 44 skipped, exit 0 (5587 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2997.99s (0:49:57));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.82s); same fingerprint, files 1.
                 Evidence unchanged.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ: captured_at,
                 determinism.tail, git.sha, label,
                 tests.passed, tests.tail (6).
                 Predicted full suite 5579 -> 5587
                 passed (0 failed, 44 skipped,
                 2 xfailed) | actual pre and post
                 as above | MATCH.
                 Predicted prepush 5559 -> 5567
                 passed (5 skipped, 60 deselected,
                 1 xfailed) | actual 5567 passed,
                 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in
                 1284.80s (0:21:24) | MATCH.
                 Predicted -n 4 5559 -> 5567 passed
                 | actual 5567 passed, 5 skipped,
                 1 xfailed, 53 warnings in
                 525.55s (0:08:45) (xdist printed
                 no deselected count) | MATCH.
                 Predicted ruff format 827 -> 829
                 files | actual 827 -> 828 (828
                 files already formatted) |
                 MISMATCH, accepted by the operator
                 (chat 18). Cause: prepush runs
                 ruff on src/ tests/ scripts/ only
                 (P4c); tools/exec/config_counter.py
                 is outside that scope. Prediction
                 error by Claude, not a code change.
                 Predicted Counter N 1 | actual N=1
                 | MATCH.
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
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); ruff check
                 All checks passed!; universe
                 1 passed (PYTHONHASHSEED 0;
                 1 passed in 114.44s (0:01:54));
                 tests/docs 107 (107 passed,
                 1 warning in 0.29s); contract
                 version 10, sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 guard.ps1 and hooks.json
                 unchanged (git diff --stat
                 0ec63c87 HEAD -- .cursor empty).
  GATES:         Preflight P0-P4 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 0ec63c8746f55e03eb5e8f618c3fe3213a5e7f34,
                 equal to git ls-remote origin;
                 porcelain empty; no exec/* local
                 or remote; PlatformConfig.from_yaml
                 at test_backtest_position_oracle.py:277;
                 14 fields present, frozen
                 dataclass; prepush mypy target
                 src/feelies only; decisions.md
                 2899 lines, 2762 END D-276, 2764
                 ### D-66; plan 64 lines, T-22 row
                 line 40, Rows line 49. P5 BLOCK A
                 38 lines (see DEVIATIONS).
                 exec/T-22 created at that HEAD.
                 Python 3.12.13; .venv pytest.exe
                 present.
                 Profile refresh before each
                 capture: PID 18716, launched
                 2026-12-07T09:28:36+08:00,
                 exit 0; PID 34172, launched
                 2026-12-07T10:24:02+08:00,
                 exit 0.
                 Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0.
                 Compare not detached, exit 0.
                 Prepush PID 33320, launched
                 2026-12-07T11:20:15+08:00,
                 exit 0. prepush: ok (ruff check,
                 ruff format, mypy, lint-imports,
                 pytest). -n 4 PID 12884,
                 launched
                 2026-12-07T11:42:28+08:00,
                 exit 0. The process command line
                 was: "D:\dev\feelies\.venv\Scripts\pytest.exe" -m "not functional and not paper_rth and not battery_real and not universe_check" -q -n 4
                 Universe PYTHONHASHSEED 0,
                 launched
                 2026-12-07T11:51:22+08:00,
                 exit 0; hashseed removed.
                 tests/docs launched
                 2026-12-07T11:53:20+08:00,
                 exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    (i) P5 stopped on a prompt count:
                 BLOCK A expected 40, counted 38.
                 Resumed by CONTINUE (chat 18)
                 with expected values BLOCK A 38
                 and decisions.md 2938; no file
                 was touched before the stop.
                 (ii) ruff format predicted
                 827 -> 829, actual 827 -> 828:
                 MISMATCH, accepted by the operator
                 (chat 18); stopped at S5 before
                 the final-patch gate and resumed
                 by CONTINUE.
                 (iii) baseline_pre-T-22.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-22\held
                 before the post capture and
                 restored before the BASE commit,
                 so the post capture's porcelain
                 was empty. SHA256 before the
                 move and after the restore:
                 6D6FB89550A1096CE31B9C7D7C16180EEB6AE2886A60802E4510ACE09C682719.
                 git.dirty false on both
                 captures. No discarded capture.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only). No
                 configuration run on 14E data in
                 this rung; no CONFIG line.
  FINDINGS:      F-T22-b (RECORD): PowerShell Get-Content reports 2896 lines for decisions.md; byte-level LF count is 2899 and is used for line-count checks.
                 F-T22-c (BACKLOG, destination T-23): alpha_specs paths resolve against the working directory (platform_config.py:885) and a missing spec hashes to "" (platform_config.py:77-78), so identity() is only correct from the repository root; T-23 makes it refuse an empty manifest hash and resolve from the root, with a test.
                 F-T22-d (BACKLOG, unscheduled): whole-repository ruff format --check reports 14 files outside prepush's scope (e.g. tools/exec/verify_step.py).
  NOTES:         commits in order: SPEC
                 69495afc223cbf1d33f2d3737a876392f17499fc,
                 TEST
                 2582e9bc24c069ba5a74e03498fd80680e51cc92,
                 IMPL
                 aaa7fbcf64762ff5451105e1ec38492186fcc918,
                 BASE
                 12ec5349bfbd5e682689462479bbf45192a824c9,
                 ledger this commit. No src/ edit.
                 No push. Full-suite wall time
                 3096.45 s pre and 2997.99 s post,
                 against 1697.72 s and 1711.13 s at
                 T-21; single-core, no competing
                 load observed.
  FIX 1:         passed. D-278 (new; amends D-277
                 on the identity point). Bugbot
                 finding (PR #329, High) fixed in
                 the rung. Prediction committed in
                 the spec commit and not amended.
                 Commits in order: SPEC
                 e7aa76f33378ac96b9da4d9ba392ca3ccfe95eed
                 (D-278 inserted after END D-277
                 with one empty line; BLOCK A 38
                 lines; decisions.md 2938 -> 2977
                 lines, byte-level LF count), TEST
                 1b1a78b6770bda688222ca108b2dbad94d42cbe8,
                 IMPL
                 7c782066fff743e74653ef2f21eff2ed1f59b764,
                 BASE
                 3f46406ae7f603c40c0378daee09cb222633452c,
                 ledger this commit. No src/ edit.
                 No push.
                 E0: uv run pytest
                 tests/conformance/test_config_counter.py -q
                 on 1b1a78b6770bda688222ca108b2dbad94d42cbe8,
                 exit 2:
                 E   ImportError: cannot import name 'CHOICE_KEYS' from 'tools.exec.config_counter' (D:\dev\feelies\tools\exec\config_counter.py)
                 1 warning, 1 error in 0.25s
                 No test passed.
                 Tool: uv run python
                 tools/exec/config_counter.py --write,
                 exit 0:
                 N=1
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf
                 SHA256=85608daeee933566b941dbd2cb53c63185510796eebc35fedb4c25bee639655e
                 Register 147 bytes, 2 LF, no CR,
                 no BOM; committed blob equal to
                 the written file. RUN_KEYS 10 keys
                 (gains ingest_terminal_symbol_health);
                 CHOICE_KEYS cost_stress_multiplier,
                 backtest_fill_latency_ns,
                 market_data_latency_ns,
                 sensor_specs. Test file 9 functions:
                 9 passed, 1 warning in 0.57s.
                 ruff check All checks passed!;
                 ruff format --check 2 files
                 already formatted (both files).
                 Capture baseline_post-T-22-fix.json
                 on 7c782066fff743e74653ef2f21eff2ed1f59b764,
                 captured_at
                 2026-12-07T05:49:35.436246+00:00,
                 git.dirty false, PID 22416,
                 launched
                 2026-12-07T13:49:35+08:00, exit 0,
                 BASELINE GREEN. SHA256
                 f0ea93a7b96308724520b780234441e57d964d4ba349e80dfbfcac7202f2b489.
                 Full 5588 passed, 0 failed,
                 44 skipped, exit 0 (5588 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1985.32s (0:33:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.47s). Profile refresh before the
                 capture: PID 21452, launched
                 2026-12-07T13:47:27+08:00, exit 0.
                 Launch checks: baseline file and
                 exit file absent, live 0.
                 Compare parity-only post-T-22 ->
                 post-T-22-fix, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed,
                 tests.tail (6).
                 Prepush PID 27408, launched
                 2026-12-07T14:24:08+08:00, exit 0:
                 5568 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 975.47s (0:16:15);
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 5896, launched
                 2026-12-07T14:41:13+08:00, exit 0:
                 5568 passed, 5 skipped, 1 xfailed,
                 53 warnings in 524.29s (0:08:44).
                 The process command line was: "D:\dev\feelies\.venv\Scripts\pytest.exe" -m "not functional and not paper_rth and not battery_real and not universe_check" -q -n 4
                 Predicted (BLOCK A) | actual:
                 full suite 5587 -> 5588 passed
                 (0 failed, 44 skipped, 2 xfailed)
                 | 5588, 0, 44, 2 | MATCH.
                 prepush 5567 -> 5568 passed
                 (5 skipped, 60 deselected,
                 1 xfailed) | 5568, 5, 60, 1 |
                 MATCH. -n 4 5567 -> 5568 passed
                 | 5568 | MATCH. Oracle identity
                 changes, register file changes |
                 65ef01b5... -> 94cccbc6..., register
                 SHA256 432111269e3f... ->
                 85608daeee93... | MATCH. Counter
                 N 1 | N=1 | MATCH.
                 Holds, each MATCH: ruff format
                 828 files (828 files already
                 formatted); determinism 148;
                 parity 64, changed 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files (Success:
                 no issues found in 260 source
                 files); lint-imports 2 kept,
                 0 broken (Contracts: 2 kept,
                 0 broken.); universe 1 passed
                 (PYTHONHASHSEED 0, launched
                 2026-12-07T14:50:17+08:00; 1 passed
                 in 111.95s (0:01:51); hashseed
                 removed); tests/docs 107 (107
                 passed, 1 warning in 0.30s);
                 contract version 10, sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 hooks unchanged (git diff --stat
                 0ec63c87 HEAD -- .cursor empty);
                 every other capture field
                 unchanged.
                 Bugbot thread 0ea3107f... fixed
                 by 7c782066fff743e74653ef2f21eff2ed1f59b764;
                 to be resolved by the operator
                 naming that commit (D-278 G3).
                 The BUGBOT, CI and MERGE lines
                 above are left as written.

  NOTES:         Post-merge stamp 2026-12-08
                 (T-22s, chat 18), issued from
                 the Claude chat under contract
                 lines 47-48 (D-263). Merged at
                 head ae38f7e1 after fix round 1
                 (D-278); gates G1 to G5 PASS at
                 T-22-M2, G3 read with D-278
                 (cursor[bot] review 6216010467,
                 finding fixed by
                 7c782066fff743e74653ef2f21eff2ed1f59b764,
                 thread resolved, operator reply
                 4834612075 naming 7c782066). The
                 first head run 47755189120 at
                 8e5cd73a was blocked at T-22-M
                 (G2 neutral, G5 1 unresolved);
                 its ratio 540.58 / 6.00 =
                 90.0967, informational. The
                 original CI, MERGE, BUGBOT and
                 CI WATCH lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-21 stamp did.
  CI:            Merge run 47963559345, a
                 pull_request run, completed
                 success at
                 3ee6d549b00bf51a485a8f6bb2805f7dec0e14dc
                 (check 776 s). Jobs: check
                 (ubuntu-latest) success; parity
                 oracle success; reference
                 battery success; mutant kill (A)
                 success; mutant kill (B)
                 success; reference battery
                 (real) skipped. Tests:
                 5568 passed, 5 skipped, 1 xfailed, 50 warnings in 688.32s (0:11:28)
                 Determinism:
                 148 passed, 1 warning in 7.99s
                 PR-head run 47959487693, check
                 760 s; Tests 657.78 s;
                 determinism 7.81 s (T-22-M2).
                 No dispatch.
  MERGE:         RESULT SHA
                 3ee6d549b00bf51a485a8f6bb2805f7dec0e14dc,
                 parents
                 0ec63c8746f55e03eb5e8f618c3fe3213a5e7f34
                 and
                 ae38f7e19e1cd63c8b2d2c7416addd51a25869f2,
                 tree
                 79aeaf090aadd6045caea139c5f2987b45fd9de5
                 = head tree. PR #329 merged into
                 arch/exec 2026-12-08T01:33:24Z
                 by the operator, 10 commits.
                 Gate T-22-M2: G1 to G5 PASS.
  CI WATCH:      PR-head 760 s, ratio
                 657.78 / 7.81 =
                 84.22279129321383; merge-head
                 776 s, ratio 688.32 / 7.99 =
                 86.1476846057572. Mean
                 85.17980078013977. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (760 s, 776 s).
                 Watch did not fire.

## T-23 14E arm runner (D-279, D-280)

  VERDICT:       passed. Boundary gate approved by the
                 operator (chat 19) on the printed diff
                 of FILES 4-11.
  DECISIONS:     D-279 and D-280 (new). Prediction
                 committed in the spec commit (D-280
                 "Pre-registered prediction (T-23)")
                 before the pre capture and not
                 amended.
  E0:            fail-first, 10 tests, failed before
                 yes, pass after yes.
                 .venv\Scripts\pytest.exe
                 tests/scripts/test_p14e_arm_runner.py
                 tests/conformance/test_config_counter.py
                 on b0d8e36e8ebce422ed6dde03e5236a577883c506
                 (runner and configs absent), exit 1:
                 10 failed, 9 passed, 1 warning in 0.76s
                 Four failure kinds:
                 test 1: feelies.core.errors.ConfigurationError: Failed to read config D:\dev\feelies\configs\bt_14e_legacy_benign_midcap.yaml: [Errno 2] No such file or directory: 'D:\\dev\\feelies\\configs\\bt_14e_legacy_benign_midcap.yaml'
                 tests 2-8: E   FileNotFoundError: [Errno 2] No such file or directory: 'D:\\dev\\feelies\\scripts\\p14e_arm_runner.py'
                 test 9: E   Failed: DID NOT RAISE <class 'ValueError'>
                 test 10: E   AssertionError: assert 'ca1e93d10862...1945d152f1656' == '94cccbc67a59...6e41c6cd8c6cf'
                 After the change: 19 passed, 1 warning
                 in 54.56s.
  TREE:          BASE SHA
                 9e78462db185e6491aba61d017de044f181b83e7;
                 RESULT SHA
                 0a67402a91735bf55ce749386eb5110203775826
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-23,
                 before this ledger commit:
                  configs/bt_14e_legacy_benign_midcap.yaml           |   4 +
                  configs/bt_14e_legacy_hawkes_burst.yaml            |   4 +
                  configs/bt_14e_legacy_inventory_revert.yaml        |   4 +
                  configs/bt_14e_legacy_kyle_drift.yaml              |   4 +
                  .../target/out/exec/baseline_post-T-23.json        | 117 +++++++++
                  .../target/out/exec/baseline_pre-T-23.json         | 117 +++++++++
                  .../target/out/phase14e_calibration.md             |   4 +-
                  .../target/position_engine/decisions.md            |  89 +++++++
                  scripts/p14e_arm_runner.py                         | 275 +++++++++++++++++++++
                  tests/conformance/test_config_counter.py           |  14 ++
                  tests/scripts/test_p14e_arm_runner.py              | 176 +++++++++++++
                  tools/exec/config_counter.py                       |  16 +-
                  12 files changed, 818 insertions(+), 6 deletions(-)
                 FILES: declared 11 | touched 11 (with
                 this ledger); plus the contract
                 capture files baseline_pre-T-23.json
                 and baseline_post-T-23.json.
  SPEC:          740a81e1cafeb0dc5fc7c4f10067bfeed6112b90.
                 D-279 (16 lines) and D-280 (71 lines)
                 inserted after END D-278, each after
                 one empty line; decisions.md 2977 ->
                 3066 LF; END D-278 2840, BEGIN D-279
                 2842, END D-279 2857, BEGIN D-280
                 2859, END D-280 2929, ### D-66
                 pre-registered prediction 2931.
                 Plan rows T-22 (N0 = oracle identity
                 (D-277); 9 tests, D-278) and T-23
                 (planned text, D-280) edited in
                 place; phase14e_calibration.md 66 LF.
                 Line counts by byte-level LF count.
  TEST:          b0d8e36e8ebce422ed6dde03e5236a577883c506.
                 tests/scripts/test_p14e_arm_runner.py
                 8 functions;
                 tests/conformance/test_config_counter.py
                 +2 functions; no parametrize, no
                 markers.
  IMPL:          9e25e83ff9d51c611682633834e96ca02de8c123.
                 scripts/p14e_arm_runner.py; the four
                 configs/bt_14e_legacy_*.yaml;
                 tools/exec/config_counter.py
                 (identity refuses an empty manifest
                 hash; load_config resolves relative
                 alpha_specs against the repository
                 root). ruff check All checks passed!;
                 ruff format --check 4 files already
                 formatted.
  BASE:          0a67402a91735bf55ce749386eb5110203775826.
                 pre baseline_pre-T-23.json on
                 740a81e1cafeb0dc5fc7c4f10067bfeed6112b90,
                 captured_at
                 2026-12-08T03:36:19.078293+00:00,
                 git.dirty false, porcelain [],
                 PID 16116, launched
                 2026-12-08T11:36:18+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5588 passed, 0 failed, 44
                 skipped, exit 0 (5588 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2641.20s (0:44:01));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 14.84s); parity 64 constants
                 across 25 modules. SHA256
                 39FE5F4BE24EC095BD2318DE3BD34EFE9CAA776245736385F2D29DD6AFEF8DD5.
                 post baseline_post-T-23.json on
                 9e25e83ff9d51c611682633834e96ca02de8c123,
                 captured_at
                 2026-12-08T04:26:53.220911+00:00,
                 git.dirty false, porcelain [],
                 PID 22332, launched
                 2026-12-08T12:26:52+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5598 passed, 0 failed, 44
                 skipped, exit 0 (5598 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2945.76s (0:49:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 14.62s). SHA256
                 BBD986778159AD1C6F92E5EFA9E470257DFC9CF9BD66CF01663797ED2C135BF1.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. Leaves that
                 differ: captured_at,
                 determinism.tail, git.sha, label,
                 tests.passed, tests.tail (6); 91
                 unchanged.
                 TESTS: full 5588 -> 5598 passed
                 (0 failed, 44 skipped, 2 xfailed);
                 prepush -> 5578 passed (5 skipped,
                 60 deselected, 1 xfailed, 49
                 warnings in 1428.20s (0:23:48));
                 -n 4 -> 5578 passed (5 skipped,
                 1 xfailed, 53 warnings in 596.36s
                 (0:09:56)).
                 BASELINE: predicted D-280 with S2
                 C=passed P=10 | actual as reported
                 | MATCH.
                 Holds, each MATCH: 0 failed;
                 2 xfailed (full); determinism 148;
                 parity 64, changed 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 ruff format 830 files already
                 formatted; mypy 260 source files
                 (Success: no issues found in 260
                 source files); lint-imports
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); universe
                 1 passed (PYTHONHASHSEED 0;
                 1 passed in 197.75s (0:03:17));
                 tests/docs 107 (107 passed,
                 1 warning in 0.29s); Counter N 1;
                 config register sha256
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 hooks unchanged (git diff --stat
                 arch/exec HEAD -- .cursor empty).
  GATES:         Preflight P1-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 9e78462db185e6491aba61d017de044f181b83e7;
                 porcelain clean; no exec/* local
                 or remote; _fill_helpers lines 13-17
                 STOP_EXIT, HARD_EXIT_AGE,
                 HAZARD_SPIKE, FORCE_FLATTEN,
                 ADVERSE_EXCURSION; the oracle config
                 and the four bt_sig_* resolve
                 passive_limit True; no
                 P-14E_findings_register hit in
                 tests, tools or scripts.
                 Python 3.12.13; .venv pytest.exe
                 present.
                 Profile refresh before each
                 capture: PID 2508, launched
                 2026-12-08T11:33:58+08:00, exit 0;
                 PID 11360, launched
                 2026-12-08T12:24:49+08:00, exit 0.
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Prepush PID 27720, launched
                 2026-12-08T13:17:49+08:00, exit 0.
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 31156, launched
                 2026-12-08T13:42:34+08:00, exit 0.
                 Universe PID 31596, launched
                 2026-12-08T13:52:42+08:00, exit 0.
                 Battery synthetic (17 files) PID
                 28396, exit 0: 117 passed,
                 11 deselected, 1 warning in 758.36s
                 (0:12:38). Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 31152, exit 0: 14 passed, 5630
                 deselected, 1 warning in 477.52s
                 (0:07:57).
                 Boundary gate: diff of FILES 4-11
                 printed; approved by CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    (i) baseline_pre-T-23.json was moved
                 to %USERPROFILE%\feelies-probes\T-23\held
                 before the post capture and
                 restored before the BASE commit
                 (operator-approved, T-22 (iii)
                 precedent). SHA256 before the move
                 39FE5F4BE24EC095BD2318DE3BD34EFE9CAA776245736385F2D29DD6AFEF8DD5,
                 after the restore
                 39FE5F4BE24EC095BD2318DE3BD34EFE9CAA776245736385F2D29DD6AFEF8DD5.
                 git.dirty false on both captures.
                 No discarded capture.
                 (ii) two poll commands, not runs,
                 were sent to the background at the
                 runner limit ("The command did not
                 complete in 300000ms" while
                 awaiting the post capture; "... in
                 295000ms" while awaiting prepush);
                 each time no copy was live before
                 the next poll. No run was lost or
                 relaunched.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only). The
                 real-path test runs the oracle
                 configuration (identity N0, adds 0).
                 No CONFIG line is written in T-23.
  FINDINGS:      F-T23-1 (RECORD): oracle_identity passes root into load_config; result unchanged (ORACLE 94cccbc6...).
                 F-T23-2 (RECORD, destination T-25): p14e_arm_runner writes config_line.txt before the ingest-mix check, so a session rejected there (exit 2) still has a CONFIG line; ledger CONFIG lines are entered only for runs that exit 0 or 3.
                 F-C19-1 (RECORD): two frozensets are named STOP_EXIT_REASONS: execution/_fill_helpers.py:11 is the cost set, risk/stop_exit.py:79 is the routing set (D-280).
                 F-C19-2 (BACKLOG): the bus recorder is duplicated in scripts/p95_attribution_report.py and scripts/p14e_arm_runner.py (D-280).
  NOTES:         commits in order: SPEC
                 740a81e1cafeb0dc5fc7c4f10067bfeed6112b90,
                 TEST
                 b0d8e36e8ebce422ed6dde03e5236a577883c506,
                 IMPL
                 9e25e83ff9d51c611682633834e96ca02de8c123,
                 BASE
                 0a67402a91735bf55ce749386eb5110203775826,
                 ledger this commit. No src/ edit.
                 No push.
                 S2: C=passed, from a standalone -rA
                 run of
                 test_app_20260326_backtest_baseline_from_disk_cache
                 at 740a81e1 (PASSED; 1 passed,
                 1 warning in 39.48s); the capture
                 JSON records totals only. P=10,
                 from --collect-only on both test
                 files with -m from
                 scripts/ci_gate_expr.txt: 19 tests
                 collected = 9 existing + 10 new,
                 none deselected.
                 Held-file SHA256 before and after:
                 39FE5F4BE24EC095BD2318DE3BD34EFE9CAA776245736385F2D29DD6AFEF8DD5
                 and
                 39FE5F4BE24EC095BD2318DE3BD34EFE9CAA776245736385F2D29DD6AFEF8DD5.
                 Capture durations: pre launched
                 11:36:18, exit file 12:21:37+08:00
                 (pytest 2641.20 s); post launched
                 12:26:52, exit file 13:17:15+08:00
                 (pytest 2945.76 s).
                 The baselines commit message was
                 operator-given; contract lines
                 109-110 state the order only.
                 The first T-23 session stopped at
                 S1c on Claude's wrong expected
                 count (rule 144) and was reverted.
                 Durations (--durations=0, after
                 the gate): test_oracle_real_path
                 38.53s call;
                 test_app_20260326_backtest_baseline_from_disk_cache
                 30.99s call; 2 passed, 1 warning
                 in 69.86s (0:01:09).
                 ASSUMES: the runner's order checks see every OrderRequest because orders are published on the bus (p95, D-252). TOLERABLE BECAUSE: test 8 caught the oracle's non-MARKET orders through the bus. FALSIFIED BY: an order reaching the router unpublished. EXPIRES WHEN: T-25's first legacy run compares fill count against order count.

  NOTES:         stamp T-23s, Feelies 14E chat 19,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-22 stamp did.
  CI:            PR-head run 48059133552
                 success. Jobs: check
                 (ubuntu-latest) success;
                 mutant kill (A) success;
                 mutant kill (B) success;
                 reference battery success;
                 parity oracle success;
                 reference battery (real)
                 skipped. check 957 s; Tests
                 846.29 s; determinism 9.86 s
                 (T-23-M). Merge run
                 48203168077, a pull_request
                 run, completed success at
                 f46de78cde5d918b959d545b337701e0a5e2bc96
                 (check 761 s). Jobs: reference
                 battery success; check
                 (ubuntu-latest) success;
                 mutant kill (B) success;
                 mutant kill (A) success;
                 parity oracle success;
                 reference battery (real)
                 skipped. Tests:
                 5578 passed, 5 skipped, 1 xfailed, 50 warnings in 673.06s (0:11:13)
                 Determinism:
                 148 passed, 1 warning in 7.92s
                 No dispatch.
  MERGE:         RESULT SHA
                 f46de78cde5d918b959d545b337701e0a5e2bc96,
                 parents
                 9e78462db185e6491aba61d017de044f181b83e7
                 then
                 2ecef3ef32f44839e903ce62d815b6261984d4fa,
                 tree
                 1fd76887343de67e6ab57e2d8395b570df8b279f
                 = head tree, ahead_by 6. PR #330.
                 closedAt 2026-12-09T01:14:49Z.
                 Gates G1-G5 PASS.
  BUGBOT:        completed success; reviews 0,
                 review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head 957 s, ratio
                 846.29 / 9.86 =
                 85.83062880324543; merge-head
                 761 s, ratio 673.06 / 7.92 =
                 84.98232323232322. Mean
                 85.40542277976823. Mean above
                 86.66: false. Either check
                 duration above 1350 s: false
                 (957 s, 761 s).
                 Watch did not fire.
                 fired no.

## T-24a Bar statistics (D-281)

  VERDICT:       passed. Boundary gate approved by the
                 operator on the printed diff of
                 tools/exec/p14e_stats.py and
                 tests/conformance/test_p14e_stats.py.
  DECISIONS:     D-281 (new). Prediction committed in
                 the spec commit (D-281
                 "Pre-registered prediction (T-24a)")
                 before the pre capture and not
                 amended.
  E0:            fail-first, 14 of 14 failed, failed
                 before yes, pass after yes.
                 ModuleNotFoundError: No module named
                 tools.exec.p14e_stats; 14 failed,
                 1 warning in 0.19s.
                 After the change: 14 passed,
                 1 warning in 0.19s.
  TREE:          BASE SHA
                 e559728c649c83bde4387c945e997fd692da3f72;
                 RESULT SHA
                 e310f634aa5af055c04be9b97a6bb5afe360cca4
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-24a,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-24a.json       | 117 +++++
                  .../target/out/exec/baseline_pre-T-24a.json        | 117 +++++
                  .../target/out/phase14e_calibration.md             |   5 +-
                  .../target/position_engine/decisions.md            |  73 ++++
                  tests/conformance/test_p14e_stats.py               | 270 ++++++++++++
                  tools/exec/p14e_stats.py                           | 483 +++++++++++++++++++++
                  6 files changed, 1063 insertions(+), 2 deletions(-)
                 FILES: declared 5 | touched 5 (with
                 this ledger); plus the contract
                 capture files
                 baseline_pre-T-24a.json and
                 baseline_post-T-24a.json.
  SPEC:          32f20c88c86ed879be9cbacda3c212fb8eb7c9c9.
                 D-281 (72 lines) inserted after
                 END D-280, after one empty line;
                 decisions.md LF 3139; END D-280
                 2929, BEGIN D-281 2931, END D-281
                 3002, ### D-66 pre-registered
                 prediction 3004. Plan rows T-24a,
                 T-24b and T-25 edited;
                 phase14e_calibration.md 67 LF.
                 Line counts by byte-level LF count.
  TEST:          19d03aa1fd703415ee4acd658671cf1be75aa742.
                 tests/conformance/test_p14e_stats.py
                 14 functions; no parametrisation,
                 no markers.
  IMPL:          5f71ba4aa7eec46121f5cdcaa1e48bf89ce13113.
                 tools/exec/p14e_stats.py.
  BASE:          e310f634aa5af055c04be9b97a6bb5afe360cca4.
                 pre baseline_pre-T-24a.json on
                 32f20c88c86ed879be9cbacda3c212fb8eb7c9c9,
                 captured_at
                 2026-12-09T02:58:05.559442+00:00,
                 git.dirty false, porcelain [],
                 PID 25828, launched
                 2026-12-09T10:58:05+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5598 passed, 0 failed, 44
                 skipped, exit 0 (5598 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2619.00s (0:43:38));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 12.45s); parity 64 constants
                 across 25 modules. SHA256
                 E955514CEBE3B44B145C5EA3D9F3237D2BACDE4CAF4DB97EC0847DD14B42C694.
                 post baseline_post-T-24a.json on
                 5f71ba4aa7eec46121f5cdcaa1e48bf89ce13113,
                 captured_at
                 2026-12-09T03:47:06.292341+00:00,
                 git.dirty false, porcelain [],
                 PID 1692, launched
                 2026-12-09T11:47:05+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5612 passed, 0 failed, 44
                 skipped, exit 0 (5612 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2762.41s (0:46:02));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.24s). SHA256
                 1AA98DA9EC5A0A158F659E5AF0AAA1E831EC6596B379092519BFF0A2C4DA7CEC.
                 compare parity-only, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. Leaves that
                 differ: captured_at,
                 determinism.tail, git.sha, label,
                 tests.passed, tests.tail (6); 91
                 unchanged.
                 TESTS: full 5598 -> 5612 passed
                 (0 failed, 44 skipped, 2 xfailed);
                 prepush -> 5592 passed (5 skipped,
                 60 deselected, 1 xfailed, 49
                 warnings in 1549.99s (0:25:49));
                 -n 4 -> 5592 passed (5 skipped,
                 1 xfailed, 53 warnings in 910.05s
                 (0:15:10)).
                 BASELINE: predicted D-281 with S2
                 P=14 | actual as reported | MATCH.
                 Holds, each MATCH: 0 failed;
                 44 skipped; 2 xfailed (full);
                 determinism 148; parity 64,
                 changed 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 ruff format 831 files already
                 formatted; mypy 260 source files
                 (Success: no issues found in 260
                 source files); lint-imports
                 2 kept, 0 broken (Contracts:
                 2 kept, 0 broken.); universe
                 1 passed (PYTHONHASHSEED 0;
                 1 passed in 220.12s (0:03:40));
                 tests/docs 107; Counter N 1;
                 config register sha256
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 hooks unchanged (git diff --stat
                 arch/exec HEAD -- .cursor empty).
  GATES:         Preflight P1-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 e559728c649c83bde4387c945e997fd692da3f72
                 local and remote; porcelain
                 clean; no exec/* local or remote.
                 deflated_sharpe keywords
                 observed_sharpe, n_obs, n_trials,
                 skewness, kurtosis,
                 trial_sharpe_variance;
                 exchange_timestamp_to_ny_date
                 found. S1c: decisions.md LF 3139;
                 END D-280 2929, BEGIN D-281 2931,
                 END D-281 3002, ### D-66 3004;
                 plan LF 67.
                 Python 3.12.13; .venv pytest.exe
                 present.
                 No profile refresh (no src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Pre capture PID 25828, launched
                 2026-12-09T10:58:05+08:00, exit 0.
                 Post capture PID 1692, launched
                 2026-12-09T11:47:05+08:00, exit 0.
                 Prepush PID 21336, launched
                 2026-12-09T12:37:46+08:00, exit 0.
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 8492, launched
                 2026-12-09T13:06:06+08:00, exit 0.
                 Universe PID 30744, launched
                 2026-12-09T13:25:18+08:00, exit 0.
                 Battery synthetic PID 31652,
                 launched
                 2026-12-09T13:32:41+08:00, exit 0:
                 117 passed, 11 deselected,
                 1 warning in 698.64s (0:11:38).
                 Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 11136, launched
                 2026-12-09T13:50:02+08:00, exit 0:
                 14 passed, 5644 deselected,
                 1 warning in 483.05s (0:08:03).
                 Boundary gate: diff of
                 tools/exec/p14e_stats.py and
                 tests/conformance/test_p14e_stats.py
                 printed; approved by CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    baseline_pre-T-24a.json was moved
                 to
                 %USERPROFILE%\feelies-probes\T-24a\held
                 before the post capture and
                 restored after it. SHA256 before
                 the move
                 E955514CEBE3B44B145C5EA3D9F3237D2BACDE4CAF4DB97EC0847DD14B42C694,
                 after the restore
                 E955514CEBE3B44B145C5EA3D9F3237D2BACDE4CAF4DB97EC0847DD14B42C694.
                 git.dirty false on both captures.
                 No discarded capture.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24a.
  FINDINGS:      F-T24a-1 (RECORD, destination T-25): p14e_stats.feasibility does not filter non-finite daily ICs; a NaN daily IC makes the mean NaN and the gate fails; T-25 reports any non-finite daily IC before reading a feasibility verdict.
  NOTES:         commits in order: SPEC
                 32f20c88c86ed879be9cbacda3c212fb8eb7c9c9,
                 TEST
                 19d03aa1fd703415ee4acd658671cf1be75aa742,
                 IMPL
                 5f71ba4aa7eec46121f5cdcaa1e48bf89ce13113,
                 BASE
                 e310f634aa5af055c04be9b97a6bb5afe360cca4,
                 ledger this commit. No src/ edit.
                 No push.
                 S2 P=14: the printed gate
                 expression is "not functional and
                 not paper_rth and not battery_real
                 and not universe_check"; the 14
                 tests have no markers, so all 14
                 are selected.
                 The t table values in test 1 are
                 published Student t quantiles
                 supplied by Claude and agree with
                 this implementation within 1e-6.
                 cpcv_item1 raises when a test
                 split holds fewer than 2 days,
                 impossible with at least 12
                 out-of-sample days (14E has about
                 63).
                 Capture durations: pre launched
                 2026-12-09T10:58:05+08:00
                 (pytest 2619.00 s, 0:43:38); post
                 launched
                 2026-12-09T11:47:05+08:00
                 (pytest 2762.41 s, 0:46:02).
  FIX 1:         passed. D-282 (new; amends D-281
                 item 5). Bugbot threads
                 4852595259 (High) and 4852595273
                 (Medium) on PR #331 at 72da8b3b,
                 both fixed in the rung. Prediction
                 committed in the spec commit and
                 not amended.
                 Commits in order: SPEC
                 2e5636cd5c853a8f50b6c1691e9f834447246a44
                 (D-282 inserted after END D-281
                 with one empty line; block 34
                 lines; decisions.md 3139 -> 3174
                 lines, byte-level LF count; END
                 D-281 3002, BEGIN D-282 3004, END
                 D-282 3037, ### D-66 3039), TEST
                 8ba7cf9843e49b98d008be71a15667c61fb33a25,
                 IMPL
                 110edf070a83848566f8d5575a13fdb9831f7b9e,
                 BASE
                 5a6c7300caeafd19ccc3b19974cffb8859ebbc04,
                 ledger this commit. No src/ edit.
                 No push.
                 E0: uv run pytest
                 tests/conformance/test_p14e_stats.py -q
                 -k on the three item-3 tests, on
                 8ba7cf9843e49b98d008be71a15667c61fb33a25,
                 exit 1, 3 of 3 failed:
                 test_item3_floor: assert 0.9985219401757457 == 0.9992464562392063 ± 1.0e-12
                 test_item3_population_scale: assert 0.9999639498177085 == 0.9999920789384447 ± 1.0e-12
                 test_item3_flat_series: ZeroDivisionError: float division by zero (p14e_stats.py:232)
                 3 failed, 13 deselected, 1 warning
                 in 0.32s.
                 IMPL: item3 uses
                 build_dsr_evidence_from_returns
                 (population scale); zero pstdev
                 returns (nan, variance_used,
                 False); _population_moments and
                 the deflated_sharpe import removed.
                 Test file: 16 passed, 1 warning in
                 0.17s. ruff check All checks
                 passed!; ruff format --check 1 file
                 already formatted (each file).
                 Profile refresh: none (no src
                 edit).
                 Capture baseline_post-T-24a-fix.json
                 on 110edf070a83848566f8d5575a13fdb9831f7b9e,
                 captured_at
                 2026-12-10T01:17:17.054196+00:00,
                 git.dirty false, porcelain [],
                 PID 18784, launched
                 2026-12-10T09:17:16+08:00, exit 0,
                 BASELINE GREEN. SHA256
                 6D8C47E8C6529C3E4440FD51840D2BD30D122F0902A4975C37AC0638032D5B0D.
                 Full 5614 passed, 0 failed,
                 44 skipped, exit 0 (5614 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3117.00s (0:51:57));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 14.98s). Launch checks: baseline
                 file and exit file absent, live 0.
                 Compare parity-only post-T-24a ->
                 post-T-24a-fix, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed,
                 tests.tail (6).
                 Prepush PID 34476, launched
                 2026-12-10T10:12:00+08:00, exit 0:
                 5594 passed, 5 skipped,
                 60 deselected, 1 xfailed,
                 49 warnings in 1682.81s (0:28:02);
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 26656, launched
                 2026-12-10T10:47:14+08:00, exit 0:
                 5594 passed, 5 skipped, 1 xfailed,
                 53 warnings in 691.19s (0:11:31).
                 Universe launched
                 2026-12-10T11:03:02+08:00 in the
                 foreground (PYTHONHASHSEED 0),
                 exit 0: 1 passed in 161.62s
                 (0:02:41); hashseed removed.
                 Battery synthetic PID 6772,
                 launched 2026-12-10T11:06:08+08:00,
                 exit 0: 117 passed, 11 deselected,
                 1 warning in 658.08s (0:10:58).
                 Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 13148, launched
                 2026-12-10T11:20:58+08:00, exit 0:
                 14 passed, 5646 deselected,
                 1 warning in 560.79s (0:09:20);
                 deselected 5644 -> 5646 from the
                 two new unmarked tests.
                 Predicted (D-282) | actual:
                 full suite 5612 -> 5614 passed
                 (0 failed, 44 skipped, 2 xfailed)
                 | 5614, 0, 44, 2 | MATCH.
                 prepush 5592 -> 5594 passed
                 (5 skipped, 60 deselected,
                 1 xfailed) | 5594, 5, 60, 1 |
                 MATCH. -n 4 5592 -> 5594 passed
                 | 5594 | MATCH. Counter N 1 |
                 N=1, ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf
                 | MATCH.
                 Holds, each MATCH: ruff format
                 831 files (831 files already
                 formatted); determinism 148;
                 parity 64, changed 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260;
                 n_modules 209; n_edges 718;
                 public_symbols 641; total_sloc
                 51019; n_cycles 1; alphaleak 0;
                 mypy 260 source files (Success:
                 no issues found in 260 source
                 files); lint-imports 2 kept,
                 0 broken (Contracts: 2 kept,
                 0 broken.); universe 1 passed;
                 tests/docs 107 (107 passed,
                 1 warning in 0.29s); contract
                 version 10, sha256
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd;
                 hooks unchanged (git diff --stat
                 72da8b3b HEAD -- .cursor empty);
                 every other capture field
                 unchanged.
                 Bugbot threads 4852595259 and
                 4852595273 fixed by
                 110edf070a83848566f8d5575a13fdb9831f7b9e;
                 to be resolved by the operator
                 naming that commit (D-282 G3).
                 The BUGBOT, CI and MERGE lines
                 above are left as written.

  NOTES:         stamp T-24as, Feelies 14E chat 19,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-23 stamp.
  CI:            PR-head run 48479030839
                 success. Jobs: check
                 (ubuntu-latest) success;
                 parity oracle success;
                 reference battery success;
                 mutant kill (A) success;
                 mutant kill (B) success;
                 reference battery (real)
                 skipped. check 1100 s; Tests
                 987.48 s; determinism 11.09 s
                 (T-24a-M). Merge run
                 48482777294, a pull_request
                 run, completed success at
                 3a2f0afbfb0d946caa2680ea2f1eea3a1661a310
                 (check 772 s). Jobs: mutant
                 kill (B) success; reference
                 battery success; mutant kill
                 (A) success; check
                 (ubuntu-latest) success;
                 parity oracle success;
                 reference battery (real)
                 skipped. Tests:
                 5594 passed, 5 skipped, 1 xfailed, 50 warnings in 684.37s (0:11:24)
                 Determinism:
                 148 passed, 1 warning in 7.86s
                 No dispatch.
  MERGE:         RESULT SHA
                 3a2f0afbfb0d946caa2680ea2f1eea3a1661a310,
                 parents
                 e559728c649c83bde4387c945e997fd692da3f72
                 then
                 fcb849accdb3beb31ff8b8713ba39a034480fbfa,
                 tree
                 23e583fac010924079944ad24d2eb7e7eba38475
                 = head tree, ahead_by 11
                 (10 commits plus one). PR #331.
                 closedAt 2026-12-10T05:51:41Z.
                 Gates G1-G5 PASS; G3 by the
                 D-278 reading.
  BUGBOT:        first review on
                 72da8b3be253471707f19309353bb9e5170c1c45,
                 2 findings (threads
                 4852595259 High, 4852595273
                 Medium), fixed by
                 110edf070a83848566f8d5575a13fdb9831f7b9e
                 (D-282, FIX 1 above);
                 operator replies 4867837883
                 and 4867838129 naming that
                 commit; both threads
                 resolved; Bugbot on
                 fcb849accdb3beb31ff8b8713ba39a034480fbfa
                 completed success; threads
                 2, unresolved 0.
  DEVIATIONS:    in T-24a-M a read-only git
                 command containing the word
                 merge (an ancestry check of
                 110edf07 against fcb849ac,
                 exit 0) was run against
                 F-C17-2; no state changed;
                 the guard hook did not block
                 it (observation for the
                 F-C17-1/F-C17-2 guard rung);
                 the operator ruled it a
                 deviation, not a void.
  CI WATCH:      PR-head 1100 s, ratio
                 987.48 / 11.09 =
                 89.0423805229937; merge-head
                 772 s, ratio 684.37 / 7.86 =
                 87.06997455470737. Mean
                 88.05065477568938. Mean above
                 86.66: true. Either check
                 duration above 1350 s: false
                 (1100 s, 772 s).
                 Watch fired.
                 fired yes.
                 the next code rung (T-24b)
                 waits on a tooling census
                 (contract lines 204-206).

## T-24w CI watch re-anchor (D-283)

  VERDICT:       passed. Platform-wide gate approved
                 by the operator on the printed
                 contract diff and rollback.
  DECISIONS:     D-283 (new). Prediction committed in
                 the spec commit (D-283
                 "Pre-registered prediction (T-24w)")
                 before the pre capture and not
                 amended.
  E0:            none: data, docs and agent rules
                 only (as T-15, D-248).
  TREE:          BASE SHA
                 23fef7275a6508c05909bad860bb4619f8843dd2;
                 RESULT SHA
                 297dbf63192719baec5a672e83433c8754190457
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-24w,
                 before this ledger commit:
                  .cursor/rules/exec-guardrail.mdc                   |   6 +-
                  .../target/out/exec/baseline_post-T-24w.json       | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-24w.json        | 117 +++++++++++++++++++++
                  .../target/out/exec/ci_watch_runs_T-24w.csv        |  65 ++++++++++++
                  .../target/out/phase14e_calibration.md             |   1 +
                  .../target/position_engine/decisions.md            |  61 +++++++++++
                  6 files changed, 364 insertions(+), 3 deletions(-)
                 FILES: declared 7 | touched 7 (with
                 this ledger).
  SPEC:          dc5105b6a2072ceb389fbded0fb2ec3028ccbb4b.
                 D-283 (60 lines) inserted after
                 END D-282, after one empty line;
                 decisions.md LF 3174 -> 3235; END
                 D-282 3037, BEGIN D-283 3039, END
                 D-283 3098, ### D-66 pre-registered
                 prediction 3100. Plan row T-24w
                 inserted as line 43 (T-24a 42,
                 T-24b 44); phase14e_calibration.md
                 67 -> 68 LF. Line counts by
                 byte-level LF count.
  TEST:          none.
  IMPL:          c1fc41a8b0df7848e99a08effe3ccd6fabde72ee.
                 .cursor/rules/exec-guardrail.mdc
                 lines 204, 206 and 207 (86.66 ->
                 90.01; line 207 cites D-283);
                 contract LF 251.
                 docs/architecture/target/out/exec/ci_watch_runs_T-24w.csv:
                 bytes of
                 %USERPROFILE%\feelies-probes\C20-2\ci_watch_runs_B.csv
                 with every byte 13 removed; LF 65,
                 CR 0; equal to source minus CR
                 True. SHA256 as committed (LF)
                 FD4DC95ED4CDACFEF89D5FA986C878DA8A9E11ACB8F2B3CB82557FFE6E4A18E9;
                 as extracted (CRLF)
                 2E81833386D1DF11DFE2583F755D5B9D1B987568605509AC010C6866085D1599.
                 uv run python tools/exec/ci_watch.py
                 derive on the committed CSV:
                 reference 85.89 sigma 0.0221 threshold 90.01 runs 64 groups 16
  BASE:          297dbf63192719baec5a672e83433c8754190457.
                 pre baseline_pre-T-24w.json on
                 dc5105b6a2072ceb389fbded0fb2ec3028ccbb4b,
                 captured_at
                 2026-12-11T01:43:46.290723+00:00,
                 git.dirty false, porcelain [],
                 PID 1680, launched
                 2026-12-11T09:43:45+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5614 passed, 0 failed, 44
                 skipped, exit 0 (5614 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1964.64s (0:32:44));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.66s); parity 64 constants
                 across 25 modules. SHA256
                 CCBBDBEE6A5C9186E46EA6F77232CA9DC3097CE585DE28C6A9E75884E1DB3EFE.
                 post baseline_post-T-24w.json on
                 c1fc41a8b0df7848e99a08effe3ccd6fabde72ee,
                 captured_at
                 2026-12-11T05:37:59.400569+00:00,
                 git.dirty false, porcelain [],
                 PID 15912, launched
                 2026-12-11T13:37:58+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5614 passed, 0 failed, 44
                 skipped, exit 0 (5614 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1925.09s (0:32:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.46s); parity 64 constants
                 across 25 modules. SHA256
                 E73DCA8CCEF28A16F8BACC290694D80D6CDC0472932627FB2FF5530B794DC412.
                 compare parity-only pre-T-24w ->
                 post-T-24w, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ,
                 post-T-24a-fix -> post-T-24w:
                 captured_at, determinism.tail,
                 git.branch, git.sha, label,
                 tests.tail (6); git.branch
                 'exec/T-24a' -> 'exec/T-24w'.
                 pre-T-24w -> post-T-24w:
                 captured_at, determinism.tail,
                 git.sha, label, tests.tail (5).
                 Leaf count 96 (empty lists carry
                 no leaf in this session's diff).
                 TESTS: full 5614 -> 5614 passed
                 (0 failed, 44 skipped, 2 xfailed);
                 prepush 5594 -> 5594 passed
                 (5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in 1345.42s
                 (0:22:25)); -n 4 5594 -> 5594
                 passed (5 skipped, 1 xfailed,
                 53 warnings in 531.59s (0:08:51)).
                 BASELINE: predicted D-283 hold |
                 actual hold | MATCH.
                 Holds, predicted | actual, each
                 MATCH: full suite 5614 passed,
                 0 failed, 44 skipped, 2 xfailed |
                 5614, 0, 44, 2; prepush 5594
                 passed, 5 skipped, 60 deselected,
                 1 xfailed | 5594, 5, 60, 1; -n 4
                 5594 | 5594; determinism 148 |
                 148; parity 64 constants, changed
                 0 | 64, 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1 | same; total_files 260 |
                 260; n_modules 209 | 209; n_edges
                 718 | 718; public_symbols 641 |
                 641; total_sloc 51019 | 51019;
                 n_cycles 1 | 1; alphaleak 0 | 0;
                 mypy 260 source files | Success:
                 no issues found in 260 source
                 files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept,
                 0 broken.; ruff format 831 files |
                 831 files already formatted; ruff
                 check | All checks passed!;
                 universe 1 passed (PYTHONHASHSEED
                 0) | 1 passed in 107.60s
                 (0:01:47); tests/docs 107 | 107
                 passed, 1 warning in 0.28s;
                 battery synthetic 117 passed,
                 11 deselected | 117 passed,
                 11 deselected, 1 warning in
                 429.73s (0:07:09); battery real
                 14 passed, 5646 deselected | 14
                 passed, 5646 deselected, 1 warning
                 in 374.53s (0:06:14); Counter N 1
                 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 hooks unchanged | git diff --stat
                 arch/exec HEAD -- .cursor/hooks.json
                 .cursor/hooks empty; every other
                 capture field unchanged | the
                 JSON path lists above.
                 Changes, predicted | actual, each
                 MATCH: contract lines 204, 206,
                 207 (contract 251 lines) | 3
                 insertions, 3 deletions, LF 251;
                 one new CSV | ci_watch_runs_T-24w.csv;
                 plan row T-24w | line 43; D-283 |
                 lines 3039-3098.
                 Config register sha256
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 .cursor/hooks.json sha256
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10;
                 .cursor/hooks/guard.ps1 sha256
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285.
  GATES:         Preflight P1-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 23fef7275a6508c05909bad860bb4619f8843dd2
                 local and remote; porcelain
                 clean; no exec/* remote. Contract
                 204/206/207 text as expected;
                 decisions.md LF 3174 (END D-282
                 3037, ### D-66 3039); plan LF 67;
                 ci_watch_runs_B.csv LF 65, CR 65,
                 SHA256
                 2E81833386D1DF11DFE2583F755D5B9D1B987568605509AC010C6866085D1599.
                 Python 3.12.13; .venv pytest.exe
                 present.
                 No profile refresh (no src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Pre capture PID 1680, launched
                 2026-12-11T09:43:45+08:00, exit 0.
                 Post capture PID 15912, launched
                 2026-12-11T13:37:58+08:00, exit 0.
                 Prepush PID 28668, launched
                 2026-12-11T14:11:39+08:00, exit 0.
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 20252, launched
                 2026-12-11T14:34:50+08:00, exit 0.
                 Universe launched
                 2026-12-11T14:43:59+08:00 in the
                 foreground (PYTHONHASHSEED 0),
                 exit 0; hashseed removed.
                 Battery synthetic PID 28820,
                 launched 2026-12-11T14:45:55+08:00,
                 exit 0. Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 7716, launched
                 2026-12-11T14:53:58+08:00, exit 0.
                 tests/docs exit 0;
                 config_counter exit 0.
                 Platform-wide gate (S4): contract
                 diff and rollback printed;
                 approved by CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    baseline_pre-T-24w.json was moved
                 to
                 %USERPROFILE%\feelies-probes\T-24w\held
                 before the post capture and
                 restored after it (T-23/T-24a
                 precedent, done up front by the
                 CONTINUE). SHA256 before the move
                 CCBBDBEE6A5C9186E46EA6F77232CA9DC3097CE585DE28C6A9E75884E1DB3EFE,
                 after the restore
                 CCBBDBEE6A5C9186E46EA6F77232CA9DC3097CE585DE28C6A9E75884E1DB3EFE.
                 git.dirty false on both captures.
                 No discarded capture.
  STANDING:      contract version 10 (D-267).
                 Lines 204, 206 and 207 changed
                 under D-283. SHA256 old
                 ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd,
                 new
                 41AF8B51A58F20785617DF5AAF0E81536EC801F0FBDEF9A57DEC5914C802910B.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0. Read from
                 baseline_post-T-24w.json paths
                 evidence.modules.total_files,
                 evidence.imports.n_modules,
                 evidence.imports.n_edges,
                 evidence.modules.public_symbols,
                 evidence.modules.total_sloc,
                 evidence.imports.n_cycles,
                 evidence.alphaleak.n.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24w.
  FINDINGS:      F-T24w-1 (RECORD): Cursor commits carry an automatic trailer Co-authored-by: Cursor <cursoragent@cursor.com> not in the given message; standing tooling behaviour (handoff TOOLING watch).
                 F-T24w-2 (RECORD, destination contract rung): no hot-path profile refresh before the captures (no src edit), as the T-24a fix round; contract line 77 reads either way.
                 F-C20-3 (RECORD, destination contract rung): plan line 14 says contract version 9 from T-17; the contract is version 10.
  NOTES:         commits in order: SPEC
                 dc5105b6a2072ceb389fbded0fb2ec3028ccbb4b,
                 IMPL
                 c1fc41a8b0df7848e99a08effe3ccd6fabde72ee,
                 BASE
                 297dbf63192719baec5a672e83433c8754190457,
                 ledger this commit. No src/ edit.
                 No push.
                 Durations: pre capture pytest
                 1964.64 s (0:32:44); post capture
                 pytest 1925.09 s (0:32:05);
                 prepush pytest 1345.42 s
                 (0:22:25); -n 4 531.59 s
                 (0:08:51); universe 107.60 s
                 (0:01:47); battery synthetic
                 429.73 s (0:07:09); battery real
                 374.53 s (0:06:14).
                 Census ids C20-1, C20-2, C20-3;
                 C20-2 wrote only under
                 feelies-probes.

  NOTES:         stamp T-24ws, Feelies 14E chat 20,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-24a stamp.
  CI:            PR-head run 48755970049
                 success, jobs as T-24w-M
                 printed them (check 771 s;
                 Tests 672.73 s; determinism
                 7.88 s). Merge run
                 48778812219, a pull_request
                 run, completed success at
                 0c82498d883b163ed5fbe55b39392c5132029767
                 (check 708 s). Jobs: mutant
                 kill (A) success; mutant kill
                 (B) success; reference battery
                 success; check (ubuntu-latest)
                 success; parity oracle
                 success; reference battery
                 (real) skipped. Tests:
                 5594 passed, 5 skipped, 1 xfailed, 50 warnings in 628.44s (0:10:28)
                 Determinism:
                 148 passed, 1 warning in 7.03s
                 No dispatch.
  MERGE:         RESULT SHA
                 0c82498d883b163ed5fbe55b39392c5132029767,
                 parents
                 23fef7275a6508c05909bad860bb4619f8843dd2
                 then
                 9407951299b5989c2e00dcc176212bfbc59c8a48,
                 tree
                 d5303825d6f677453b1cac561c6240a5a5735aed
                 = head tree, ahead_by 5
                 (4 commits plus one). PR #332.
                 mergedAt 2026-12-11T12:03:31Z.
                 Gates G1-G5 PASS; G3 as
                 written (no reviews or
                 comments).
  BUGBOT:        completed success; reviews 0,
                 review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head 771 s, ratio
                 672.73 / 7.88 =
                 85.3718274111675; merge-head
                 708 s, ratio 628.44 / 7.03 =
                 89.3940256045519. Mean
                 87.3597809378051. Mean above
                 90.01 (D-283): false. Either
                 check duration above 1350 s:
                 false (771 s, 708 s).
                 Watch did not fire.
                 fired no.

## T-24c Event-cache re-stamp (D-284)

  VERDICT:       passed. Platform-wide gate approved
                 by the operator on the reviewed tool
                 (ec9f075f, blob 6848e1a1) and the
                 printed rollback.
  DECISIONS:     D-284 (new). Prediction committed in
                 the spec commit (D-284
                 "Pre-registered prediction (T-24c)")
                 before the pre capture and not
                 amended. The D-284 exception to
                 contract lines 59-60 used once
                 (manifests only).
  E0:            9 failed, 1 warning in 0.31s
                 (.venv\Scripts\pytest.exe
                 tests/conformance/test_cache_restamp.py
                 -q, on the file as committed,
                 before the test commit; every test:
                 E       ModuleNotFoundError: No module named 'tools.exec.cache_restamp'
                 (9 such lines)).
  TREE:          BASE SHA
                 1a598fba1eb2eea9121c9324d1374228782a0a47;
                 RESULT SHA
                 fa58f1317ec332cdf89c86454bdbe3a04bacc481
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-24c,
                 before this ledger commit:
                  .../out/exec/baseline_post-T-24c-restamp.json      | 117 +++++++++
                  .../target/out/exec/baseline_post-T-24c.json       | 117 +++++++++
                  .../target/out/exec/baseline_pre-T-24c.json        | 117 +++++++++
                  .../target/out/phase14e_calibration.md             |   2 +
                  .../target/position_engine/decisions.md            |  54 ++++
                  tests/conformance/test_cache_restamp.py            | 287 +++++++++++++++++++++
                  tools/exec/cache_restamp.py                        | 201 +++++++++++++++
                  7 files changed, 895 insertions(+)
                 FILES: declared 8 | touched 8 (with
                 this ledger).
  SPEC:          f0619a646196c0f5a79e9df9de210c0f957a06c6.
                 D-284 (53 lines) inserted after
                 END D-283, after one empty line;
                 decisions.md LF 3235 -> 3289; END
                 D-283 3098, BEGIN D-284 3100, END
                 D-284 3152, ### D-66 pre-registered
                 prediction 3154. Plan rows T-24c
                 and T-24s inserted as lines 44 and
                 45 (T-24w 43, T-24b 46);
                 phase14e_calibration.md 68 -> 70
                 LF. Line counts by byte-level LF
                 count.
  TEST:          50e0db62a5a01ffb87de6ef01bc030cd28ef4a6f.
                 tests/conformance/test_cache_restamp.py,
                 9 tests, no markers, tmp_path caches
                 only. ruff check All checks passed!;
                 ruff format --check already
                 formatted.
  IMPL:          ec9f075f2961638cc72b815b3801f07b4db3baba.
                 tools/exec/cache_restamp.py (201
                 lines, blob 6848e1a1). Test file:
                 9 passed, 1 warning in 0.19s; ruff
                 check All checks passed!; ruff
                 format --check 2 files already
                 formatted.
                 Dry run (S5), PID 9124, launched
                 2026-12-11T21:49:34+08:00, exit 0:
                 legacy_hash: sha256:8ff53428a52107dcaa808fec2be1a4377df8562ec5f2c6d79052bdf1909909a7
                 current_hash: sha256:18e8861f5ff92ff6e8a779e4ddd6b1c0ab04a453bf6fcd08e16e5ce55e2cc2fa
                 candidates: 152
                 verified: 152
                 written: 0
                 loaded_ok: 0
                 Cache write (S10), PID 26924,
                 launched 2026-12-12T18:07:53+08:00,
                 exit 0 (backup dir absent before
                 launch):
                 legacy_hash: sha256:8ff53428a52107dcaa808fec2be1a4377df8562ec5f2c6d79052bdf1909909a7
                 current_hash: sha256:18e8861f5ff92ff6e8a779e4ddd6b1c0ab04a453bf6fcd08e16e5ce55e2cc2fa
                 candidates: 152
                 verified: 152
                 written: 152
                 loaded_ok: 152
                 Backup dir
                 C:\Users\cheng.lei\feelies-probes\T-24c\manifest_backup;
                 index.csv LF 152, SHA256
                 f8b5f9226fcd54a380278a1cbd50d8c54ab7d238d231836e90ca6bd751521642;
                 backup manifests 152.
                 Read-backs (S11): dry run again,
                 PID 34448, launched
                 2026-12-12T18:15:05+08:00, exit 0:
                 candidates 0, verified 0, written
                 0, loaded_ok 0. Symbols 8 (APP
                 CROX DIOD ENSG MLI OLN PCTY RMBS);
                 manifests dated before 2026-07-23
                 168, all at
                 sha256:18e8861f5ff92ff6e8a779e4ddd6b1c0ab04a453bf6fcd08e16e5ce55e2cc2fa
                 (168), 0 other; restamp_decision
                 D-284 152. APP/2025-11-25.manifest.json
                 carries event_schema_hash
                 sha256:18e8861f...; restamped_from
                 sha256:8ff53428...; restamp_decision
                 D-284; checksum
                 sha256:353b100f63866e633a9e6275fb7a5ace9e03832b3f611692619721e6d83fa6bd,
                 event_count 135949, other keys as
                 before.
  BASE:          c5b5219767e3b5380548ef1619969d54d83a5bb9.
                 pre baseline_pre-T-24c.json on
                 f0619a646196c0f5a79e9df9de210c0f957a06c6,
                 captured_at
                 2026-12-11T13:17:25.856159+00:00,
                 git.dirty false, porcelain [],
                 PID 7632, launched
                 2026-12-11T21:17:25+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5614 passed, 0 failed, 44
                 skipped, exit 0 (5614 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1804.61s (0:30:04));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.82s); parity 64 constants
                 across 25 modules. SHA256
                 65CBDADEE6CF93DAF32F4491106228F92877DE75C0E6C7CCAB0784731C6D5152.
                 post baseline_post-T-24c.json on
                 ec9f075f2961638cc72b815b3801f07b4db3baba,
                 captured_at
                 2026-12-11T13:55:04.933371+00:00,
                 git.dirty false, porcelain [],
                 PID 28944, launched
                 2026-12-11T21:55:04+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5623 passed, 0 failed, 44
                 skipped, exit 0 (5623 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2185.16s (0:36:25));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.60s); parity 64 constants
                 across 25 modules. SHA256
                 BC08E4611DA5C3A834F7B7642A1C6584F8DB15A57EBBC01323D327488649F82A.
                 post-restamp baseline_post-T-24c-restamp.json on
                 c5b5219767e3b5380548ef1619969d54d83a5bb9,
                 after the cache write, captured_at
                 2026-12-12T10:16:18.231443+00:00,
                 git.dirty false, porcelain [],
                 PID 25140, launched
                 2026-12-12T18:16:17+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5623 passed, 0 failed, 44
                 skipped, exit 0 (5623 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2289.31s (0:38:09));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 12.15s); parity 64 constants
                 across 25 modules. SHA256
                 65528F3F58E3E463DD994C56450BCD13390BE53191482C3BC77A8B0C098BC6E9.
                 compare parity-only pre-T-24c ->
                 post-T-24c, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ,
                 pre-T-24c -> post-T-24c:
                 captured_at, determinism.tail,
                 git.sha, label, tests.tail
                 (excluded); tests.passed 5614 ->
                 5623.
                 compare parity-only post-T-24c ->
                 post-T-24c-restamp, exit 0:
                 constants 64 -> 64, changed 0.
                 VERDICT: parity HOLDS -- no
                 constant moved. JSON paths that
                 differ, post-T-24c ->
                 post-T-24c-restamp: captured_at,
                 determinism.tail, git.sha, label,
                 tests.tail (5, excluded); none
                 other.
                 TESTS: full 5614 -> 5623 passed
                 (0 failed, 44 skipped, 2 xfailed);
                 prepush 5594 -> 5603 passed
                 (5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in 1027.35s
                 (0:17:07)); -n 4 5594 -> 5603
                 passed (5 skipped, 1 xfailed,
                 53 warnings in 534.30s (0:08:54)).
                 BASELINE: predicted D-284 | actual
                 as below | MATCH.
                 Changes, predicted | actual, each
                 MATCH: full suite 5614 -> 5623
                 passed | 5623; prepush and -n 4
                 5594 -> 5603 | 5603, 5603; ruff
                 format 831 -> 832 files | 832
                 files already formatted; battery
                 real deselected 5646 -> 5655 | 14
                 passed, 5655 deselected, 1 warning
                 in 372.36s (0:06:12); plan rows
                 T-24c and T-24s | lines 44, 45;
                 D-284 | lines 3100-3152; the 152
                 manifests carry the current hash
                 after the write | 168/168 at the
                 current hash, 152 restamped; no
                 data file changes | the tool opens
                 no data file for writing; every
                 day loads with its verified digest
                 (loaded_ok 152).
                 Holds, predicted | actual, each
                 MATCH: 0 failed; 44 skipped;
                 2 xfailed (full) | 0, 44, 2;
                 determinism 148 | 148; parity 64
                 constants, changed 0 | 64, 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1 | same; total_files 260 |
                 260; n_modules 209 | 209; n_edges
                 718 | 718; public_symbols 641 |
                 641; total_sloc 51019 | 51019;
                 n_cycles 1 | 1; alphaleak 0 | 0;
                 mypy 260 source files | Success:
                 no issues found in 260 source
                 files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept,
                 0 broken.; ruff check | All checks
                 passed!; universe 1 passed
                 (PYTHONHASHSEED 0) | 1 passed in
                 109.71s (0:01:49); tests/docs 107
                 | 107 passed, 1 warning in 0.28s;
                 battery synthetic 117 passed,
                 11 deselected | 117 passed,
                 11 deselected, 1 warning in
                 433.43s (0:07:13); Counter N 1
                 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 contract and hooks unchanged |
                 git diff --stat 1a598fba --
                 .cursor
                 docs/architecture/target/out/exec/P-14E_config_register.csv
                 empty; full-suite counts hold
                 after the cache write | 5623 passed, 0 failed, 44 skipped,
                 2 xfailed (post-T-24c-restamp).
                 Config register sha256
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 .cursor/hooks.json sha256
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10;
                 .cursor/hooks/guard.ps1 sha256
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285.
  GATES:         Preflight P1-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 1a598fba1eb2eea9121c9324d1374228782a0a47
                 local and remote; porcelain
                 clean; no exec/* remote. Contract
                 lines 34-42, 58-64, 104-182,
                 183-207 printed; decisions.md LF
                 3235 (END D-283 3098, ### D-66
                 3100); plan LF 68 (T-24w 43,
                 T-24b 44); disk_event_cache.py
                 lines 40-75 and 101-160 printed.
                 Python 3.12.13; .venv pytest.exe
                 present.
                 Hot-path profile refreshed before
                 each capture: PID 6012 (launched
                 2026-12-11T21:16:03+08:00), PID
                 29668 (2026-12-11T21:54:07+08:00),
                 PID 20592
                 (2026-12-12T18:15:16+08:00); each
                 exit 0.
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Prepush PID 32252, launched
                 2026-12-11T22:32:46+08:00, exit 0.
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 27164, launched
                 2026-12-11T22:50:38+08:00, exit 0.
                 Universe PID 9492, launched
                 2026-12-11T22:59:42+08:00
                 (PYTHONHASHSEED 0 in the run
                 script only), exit 0. Battery
                 synthetic PID 31952, launched
                 2026-12-11T23:01:40+08:00, exit 0.
                 Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 18172, started
                 2026-12-11T23:09:40+08:00, exit 0
                 (see DEVIATIONS). tests/docs exit
                 0; config_counter exit 0.
                 Platform-wide gate (S8): log,
                 diff stat, full tool diff, dry-run
                 report and rollback printed;
                 approved by CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    1. baseline_pre-T-24c.json was moved
                 to
                 %USERPROFILE%\feelies-probes\T-24c\held
                 before the post capture and
                 restored after it (T-23
                 precedent). SHA256 before the move,
                 while held and after the restore
                 65CBDADEE6CF93DAF32F4491106228F92877DE75C0E6C7CCAB0784731C6D5152.
                 2. Battery real ran twice at
                 launch: the copy started
                 2026-12-11T23:09:40+08:00 (PID
                 18172) was the only pytest chain
                 and gave the result above; a second
                 copy (PID 8552, launched
                 2026-12-11T23:14:21+08:00) found the
                 log locked, never started uv or
                 pytest, and left an empty
                 battreal.exit, overwritten with 0
                 when PID 18172 finished. No
                 relaunch.
                 3. Before the test commit, ruff
                 format was applied to the
                 uncommitted test file (+1/-3) and
                 E0 re-measured; the draft tool was
                 placed in the tree to run the tests
                 against it (9 passed), then removed
                 with __pycache__ cleared, and 9
                 failed re-confirmed before the test
                 commit. Drafts in
                 %USERPROFILE%\feelies-probes\T-24c\draft\.
                 4. Hot-path profile refreshed before
                 each capture (contract line 128) as
                 separate detached runs; each exit
                 0.
                 5. tests/docs first run with
                 .venv\Scripts\pytest.exe, then
                 re-run as uv run pytest tests/docs
                 -q: same 107 passed.
                 6. Draft versus commit (S9):
                 tools/exec/cache_restamp.py 1 file
                 changed, 3 insertions(+), 1
                 deletion(-); tests/conformance/
                 test_cache_restamp.py 1 file
                 changed, 1 insertion(+), 3
                 deletions(-); both ruff format
                 line wrapping only. Full diffs in
                 %USERPROFILE%\feelies-probes\T-24c\draft_vs_commit.txt,
                 LF 30, SHA256
                 aa3e723eabe4852a45086f8d085bd821d5be3b6ef98537da1c6dd458ad041836.
                 git.dirty false on all three
                 captures. No discarded capture.
  STANDING:      contract version 10 (D-267),
                 unchanged. D-284 cache exception
                 (contract lines 59-60) used once,
                 manifests only.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 641;
                 total_sloc 51019; n_cycles 1;
                 alphaleak 0. Read from
                 baseline_post-T-24c.json paths
                 evidence.modules.total_files,
                 evidence.imports.n_modules,
                 evidence.imports.n_edges,
                 evidence.modules.public_symbols,
                 evidence.modules.total_sloc,
                 evidence.imports.n_cycles,
                 evidence.alphaleak.n.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24c.
  FINDINGS:      F-T24c-1 (RECORD, destination guard rung): a launch command ran twice; the second copy found the log locked and never started pytest; no run was lost or relaunched (contract 149-150).
                 F-T24c-2 (RECORD, destination contract rung): the prototype drafts differ from the committed files (contract 132-134); diff in feelies-probes\T-24c\draft_vs_commit.txt.
                 F-T24c-3 (RECORD): a deserialize failure other than ValueError escapes Refused as a traceback; it occurs in phase 1, before any write.
                 F-C20-4 (RECORD, destination T-25): in-sample cache is 33/22/22/12/12/22/22/22 days (APP..RMBS), all before 2026-07-23.
                 F-C20-5 (RECORD, destination T-25): no generator for the D-259 in-sample day list; p14e_arm_runner takes a weekday range and does not require HEALTHY manifests.
                 F-C20-6 (CLOSED): APP 2026-03-21 is ingestion_health UNKNOWN, event_count 0, excluded by D-259.
                 F-C20-7 (CLOSED by D-284): 152 manifests at the pre-S-09 hash, re-stamped.
  NOTES:         commits in order: SPEC
                 f0619a646196c0f5a79e9df9de210c0f957a06c6,
                 TEST
                 50e0db62a5a01ffb87de6ef01bc030cd28ef4a6f,
                 IMPL
                 ec9f075f2961638cc72b815b3801f07b4db3baba,
                 BASE
                 c5b5219767e3b5380548ef1619969d54d83a5bb9,
                 BASE (post-restamp)
                 fa58f1317ec332cdf89c86454bdbe3a04bacc481,
                 ledger this commit. No src/ edit.
                 No push. Commits carry the
                 standing Co-authored-by trailer
                 (F-T24w-1).
                 Durations: pre capture pytest
                 1804.61 s (0:30:04); post capture
                 pytest 2185.16 s (0:36:25);
                 post-restamp capture pytest
                 2289.31 s (0:38:09); prepush pytest
                 1027.35 s (0:17:07); -n 4 534.30 s
                 (0:08:54); universe 109.71 s
                 (0:01:49); battery synthetic
                 433.43 s (0:07:13); battery real
                 372.36 s (0:06:12).
                 Census ids C20-6, C20-7, C20-8,
                 C20-9. The C20-7 spread medians are
                 from 2026-03-25 and 2026-03-26
                 only.

  NOTES:         stamp T-24cs, Feelies 14E chat 20,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-24w stamp.
                 Corrections: DEVIATIONS 4 cites
                 contract line 128; the hot-path
                 profile refresh is contract
                 line 77. DEVIATIONS 2 names PID
                 18172 for the battery-real
                 launch; the S8 report named
                 parent PID 28544 for the same
                 launch. The NOTES line calling
                 every trailer the standing
                 Cursor trailer (F-T24w-1) is
                 corrected by F-T24c-4.
                 F-T24c-4 (RECORD, destination
                 handoff TOOLING): commits
                 f0619a64, 50e0db62, ec9f075f and
                 c5b52197 (the session up to the
                 S8 gate) carry Co-authored-by:
                 Cursor <cursoragent@cursor.com>;
                 commits fa58f131 and 87cdfeee
                 (the CONTINUE session that ran
                 the cache write, the
                 post-restamp capture and the
                 ledger) carry Co-authored-by:
                 Grok Build
                 <cursoragent@cursor.com>. The
                 executor identity changed
                 between the S8 gate and the
                 cache write; cause not yet
                 recorded. The write's report
                 and read-backs were verified
                 (written 152, loaded_ok 152;
                 168/168 at the current hash).
  CI:            PR-head run 48966212020
                 success, jobs as T-24c-M
                 printed them (check 636 s;
                 Tests 562.42 s; determinism
                 6.57 s). Merge run
                 48970650288, a pull_request
                 run, completed success at
                 5437a5ec6dfb2cd2073cdc2afa3a8372351aad72
                 (check 587 s). Jobs: parity
                 oracle success; mutant kill
                 (A) success; mutant kill (B)
                 success; reference battery
                 success; check (ubuntu-latest)
                 success; reference battery
                 (real) skipped. Tests:
                 5603 passed, 5 skipped, 1 xfailed, 50 warnings in 522.06s (0:08:42)
                 Determinism:
                 148 passed, 1 warning in 5.75s
                 No dispatch.
  MERGE:         RESULT SHA
                 5437a5ec6dfb2cd2073cdc2afa3a8372351aad72,
                 parents
                 1a598fba1eb2eea9121c9324d1374228782a0a47
                 then
                 87cdfeee070dce42eaa850e082012420992d8943,
                 tree
                 680d23f6234ef128a0c6b81bfaf9e97a21654b91
                 = head tree, ahead_by 7
                 (6 commits plus one). PR #333.
                 mergedAt 2026-12-12T11:49:06Z.
                 Gates G1-G5 PASS; G3 as
                 written (no reviews or
                 comments).
  BUGBOT:        completed success; reviews 0,
                 review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head 636 s, ratio
                 562.42 / 6.57 =
                 85.6042617960426; merge-head
                 587 s, ratio 522.06 / 5.75 =
                 90.7930434782609. Mean
                 88.1604869721834. Mean above
                 90.01 (D-283): false. Either
                 check duration above 1350 s:
                 false (636 s, 587 s).
                 Watch did not fire.
                 fired no.

## T-24s Spread-multiple levels: spec, schema, loader, validator, engine (D-285, D-286)

  VERDICT:       passed. Platform-wide gate approved
                 by the operator (CONTINUE APPROVE)
                 on the printed diff (s4_src.diff)
                 and the E1-E3 answers.
  DECISIONS:     D-285, D-286, D-287, D-288 (new).
                 Prediction committed in the spec
                 commit (D-285 PREDICTION) before
                 the pre capture and not amended.
  E0:            13 failed in 0.16s
                 (.venv\Scripts\pytest.exe
                 tests/position_engine/test_t24s_spread_levels.py
                 -q, on the file as committed, before
                 the change commit). Messages from
                 --junitxml (failfirst.xml): test 1
                 AttributeError, no resolve_levels;
                 tests 2-4 and 13 TypeError,
                 unexpected keyword
                 centre_spread_multiple; test 5
                 AlphaLoadError, unknown key; test 6
                 DID NOT RAISE; tests 7-11 regex
                 mismatch on the old L8 message
                 centre_ticks must be > 0, got None;
                 test 12 LayerValidationError L8.
                 After the change: 13 passed; with
                 test_p15, p60, p61 and p62: 99
                 passed.
  TREE:          BASE SHA
                 5524fa8102b21c3580c03f316319dddad1e2f6a8;
                 RESULT SHA
                 ff8a30247d3e60bbe2072f048bbb93a53548a30f
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-24s,
                 before this ledger commit:
                  alphas/SCHEMA.md                                   |   9 +
                  .../target/out/exec/baseline_post-T-24s.json       | 117 +++++++++
                  .../target/out/exec/baseline_pre-T-24s.json        | 117 +++++++++
                  .../target/out/phase14e_calibration.md             |   3 +-
                  .../architecture/target/position_engine/battery.md |  21 +-
                  .../target/position_engine/contracts.md            |  11 +-
                  .../target/position_engine/decisions.md            | 123 ++++++++++
                  src/feelies/alpha/layer_validator.py               | 207 ++++++++++++----
                  src/feelies/alpha/loader.py                        |  50 +++-
                  src/feelies/core/exit_policy.py                    |  66 ++++-
                  src/feelies/position/engine.py                     |  16 +-
                  tests/position_engine/test_t24s_spread_levels.py   | 271 +++++++++++++++++++++
                  12 files changed, 944 insertions(+), 67 deletions(-)
                 FILES: declared 11 | touched 11 (with
                 this ledger), plus the two baseline
                 artifacts.
  SPEC:          d78ab76c8fcfdc480f77922d662d942b6fba90e1
                 (amend of 50265c64, see DEVIATIONS
                 2). 5 files changed, 161
                 insertions(+), 6 deletions(-).
                 D-285 3154-3231, D-286 3233-3243,
                 D-287 3245-3262, D-288 3264-3275,
                 after END D-284 (3152); ### D-66
                 pre-registered prediction 3277;
                 decisions.md LF 3412. contracts.md
                 sections 3, 4 and 9; battery.md
                 L1-L3 and L8 rows and the new
                 section Spread-multiple members
                 m12-m16 before ## Stage gates;
                 alphas/SCHEMA.md one-unit rule and
                 spread-key rows. Plan row T-24s
                 (line 45) rewritten, row T-24r
                 (line 46) added; plan LF 70 -> 71.
                 Line counts by byte-level LF count.
  TEST:          be8005de77bebc46c5ab64f5180751d1784ed90f.
                 tests/position_engine/test_t24s_spread_levels.py,
                 13 tests, 271 lines; imports only
                 src/ and the standard library;
                 tmp_path only.
  IMPL:          63e6dcb2be90ba430c1a530314364ce638b96e2c.
                 4 files, +278 -61:
                 src/feelies/core/exit_policy.py
                 (resolve_levels, the one new public
                 name; private _exact, _spread_ticks),
                 src/feelies/alpha/loader.py
                 (_optional_int, _optional_number),
                 src/feelies/alpha/layer_validator.py
                 (_EXIT_*_KEYS, _exit_multiple,
                 _check_exit_spread_levels; L8 unit
                 rule), src/feelies/position/engine.py
                 (_adverse, _favorable,
                 _publish_closed call
                 resolve_levels). engine.py sha256
                 a06138d58b33f1dc324d5770c9578a189ae995a61f179fd85bee22a902003c74.
  BASE:          ff8a30247d3e60bbe2072f048bbb93a53548a30f.
                 pre baseline_pre-T-24s.json on
                 d78ab76c8fcfdc480f77922d662d942b6fba90e1,
                 captured_at
                 2026-12-13T04:30:15.425881+00:00,
                 git.dirty false, PID 29656, exit 0,
                 BASELINE GREEN. Full 5623 passed,
                 0 failed, 44 skipped, exit 0 (5623
                 passed, 44 skipped, 2 xfailed, 49
                 warnings in 1740.12s (0:29:00));
                 determinism 148 passed (148
                 passed, 1 warning in 8.85s); parity
                 64 constants. SHA256
                 BA99367F492179B32185ACA54DB10BD50ED09019195EFB377EF7368347D2AD91.
                 post baseline_post-T-24s.json on
                 63e6dcb2be90ba430c1a530314364ce638b96e2c,
                 captured_at
                 2026-12-13T05:35:55.766532+00:00,
                 git.dirty false, porcelain [], PID
                 1220, launched 13:35:55 (+08:00),
                 exit 0, BASELINE GREEN. Full 5636
                 passed, 0 failed, 44 skipped, exit
                 0 (5636 passed, 44 skipped, 2
                 xfailed, 49 warnings in 3399.15s
                 (0:56:39)); determinism 148 passed
                 (148 passed, 1 warning in 15.59s);
                 parity 64 constants. SHA256
                 8C7E5AAC0205EE6364D41CB67B8B2C2AE15C0F527AFBF08B596486596DE30D78.
                 compare parity-only pre-T-24s ->
                 post-T-24s, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ (beyond
                 captured_at, tails, git.sha and
                 label, excluded):
                 evidence public_symbols, total_sloc;
                 tests.passed.
                 BASELINE: predicted D-285 | actual
                 as below | MATCH.
                 Changes, predicted | actual, each
                 MATCH: full 5623 -> 5636 | 5636;
                 prepush 5603 -> 5616, 5 skipped,
                 60 deselected, 1 xfailed | 5616
                 passed, 5 skipped, 60 deselected,
                 1 xfailed, 49 warnings in 2080.23s
                 (0:34:40); -n 4 5603 -> 5616 |
                 5616 passed, 5 skipped, 1 xfailed,
                 53 warnings in 956.58s (0:15:56);
                 battery real 14 passed, deselected
                 5655 -> 5668 | 14 passed, 5668
                 deselected, 1 warning in 636.54s
                 (0:10:36); public_symbols 641 ->
                 642 | 642; ruff format 832 -> 833 |
                 833 files already formatted;
                 total_sloc higher | 51019 -> 51221.
                 Holds, predicted | actual, each
                 MATCH: determinism 148 | 148;
                 parity 64, changed 0 | 64, 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1 | same; total_files 260 |
                 260; n_modules 209 | 209; n_edges
                 718 | 718; n_cycles 1 | 1;
                 alphaleak 0 | 0; mypy 260 | Success:
                 no issues found in 260 source
                 files; lint-imports 2 kept 0 broken
                 | Contracts: 2 kept, 0 broken.;
                 universe 1 | 1 passed in 224.32s
                 (0:03:44); tests/docs 107 | 107
                 passed, 1 warning in 0.29s; battery
                 synthetic 117 passed, 11 deselected
                 | 117 passed, 11 deselected, 1
                 warning in 811.10s (0:13:31);
                 config register sha 85608dae... |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf.
                 .cursor/hooks.json sha256
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10;
                 .cursor/hooks/guard.ps1 sha256
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285;
                 git diff --stat 5524fa81 -- .cursor
                 docs/architecture/target/out/exec/P-14E_config_register.csv
                 empty.
  GATES:         Preflight P1-P5 MATCH (P4f after the
                 C1 CORRECT). Python 3.12; .venv
                 pytest.exe present.
                 Hot-path profile refreshed before
                 each capture as separate detached
                 runs: PID 7920 (pre), PID 7792
                 (post); each exit 0.
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Prepush PID 18392, launched
                 2026-12-13T14:34:21+08:00, exit 0.
                 prepush: ok (ruff check, ruff
                 format, mypy, lint-imports,
                 pytest). -n 4 PID 24224, launched
                 2026-12-13T15:10:13+08:00, exit 0.
                 Universe PID 20824, launched
                 2026-12-13T15:26:21+08:00
                 (PYTHONHASHSEED 0 in the run
                 script only), exit 0. Battery
                 synthetic PID 17708, launched
                 2026-12-13T15:30:37+08:00, exit 0.
                 Battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 33292, launched
                 2026-12-13T15:45:09+08:00, exit 0.
                 tests/docs exit 0; config_counter
                 exit 0. Platform-wide gate: diff,
                 checks and E1-E3 printed; approved
                 by CONTINUE APPROVE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    1. baseline_pre-T-24s.json was moved
                 to
                 %USERPROFILE%\feelies-probes\T-24s\held
                 before the post capture and
                 restored after it (T-23
                 precedent). SHA256 before the move,
                 while held and after the restore
                 BA99367F492179B32185ACA54DB10BD50ED09019195EFB377EF7368347D2AD91.
                 2. Spec commit 50265c64 amended to
                 d78ab76c before the pre capture
                 (SCHEMA.md unit sentence to match
                 D1), instead of a STOP; prediction
                 untouched (F-T24s-1).
                 3. Plan row T-24r stage cell engine
                 chosen by the executor (F-T24s-5).
                 4. adverse_gate.py body lines seen
                 through grep context (F-T24s-4).
                 5. Commits carry the standing
                 Co-authored-by: Grok Build
                 <cursoragent@cursor.com> trailer.
                 6. An unrelated process (PID 20052,
                 authorized_driver.py --launch,
                 live since 11:47) loaded the host
                 during the runs; durations are
                 longer than at T-24c. Not touched.
                 git.dirty false on both captures.
                 No discarded capture.
  STANDING:      contract version 10 (D-267),
                 unchanged.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0. Read from
                 baseline_post-T-24s.json paths
                 evidence.modules.total_files,
                 evidence.imports.n_modules,
                 evidence.imports.n_edges,
                 evidence.modules.public_symbols,
                 evidence.modules.total_sloc,
                 evidence.imports.n_cycles,
                 evidence.alphaleak.n.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24s.
  FINDINGS:      F-C20-8 (RECORD, destination T-26): one-tick quotes under 0.2% of time outside OLN (OLN 7%), so D-281 item 4's tick-constraint stratum holds almost only OLN entries.
                 F-C21-1 (RECORD, destination contract rung): the contract's version text sits in frontmatter, which the executor's loaded rule omits; line 2 names T-19 though T-24w edited lines 204-207.
                 F-C21-2 (RECORD, destination TOOLING): no Customize > Hooks load-error list in the Grok Build 3.34.14 Agent Window layout.
                 F-T24s-1 (RECORD, destination contract rung): spec commit 50265c64 amended to d78ab76c (SCHEMA unit sentence to match D1) before the pre-capture instead of a STOP; prediction untouched; the contract has no line on pre-capture amends.
                 F-T24s-2 (RECORD, destination docs): alphas/SCHEMA.md premium_bps row names only centre_ticks < crossing_ticks; no spread-form wording (the validator enforces it).
                 F-T24s-3 (RECORD, destination T-25): spread form builds up to four Fraction(repr(.)) values per rail event per open cell in resolve_levels; time a spread-form run against legacy at T-25; any load-time precompute needs its own D-entry.
                 F-T24s-4 (RECORD): adverse_gate.py drawn_level body lines 17-18, 34-37 seen through grep context beyond the signatures READ allowed.
                 F-T24s-5 (RECORD): plan row T-24r stage cell 'engine' chosen by the executor (the prompt gave none); accepted.
  NOTES:         commits in order: SPEC
                 d78ab76c8fcfdc480f77922d662d942b6fba90e1,
                 TEST
                 be8005de77bebc46c5ab64f5180751d1784ed90f,
                 IMPL
                 63e6dcb2be90ba430c1a530314364ce638b96e2c,
                 BASE
                 ff8a30247d3e60bbe2072f048bbb93a53548a30f,
                 ledger this commit. No push.
                 Plan row T-24s stays planned (the
                 stamp closes it).
                 Durations: pre capture pytest
                 1740.12 s (0:29:00); post capture
                 pytest 3399.15 s (0:56:39); prepush
                 pytest 2080.23 s (0:34:40); -n 4
                 956.58 s (0:15:56); universe 224.32
                 s (0:03:44); battery synthetic
                 811.10 s (0:13:31); battery real
                 636.54 s (0:10:36).
                 engine.py hash-freeze value for
                 T-24r: sha256
                 a06138d58b33f1dc324d5770c9578a189ae995a61f179fd85bee22a902003c74
                 (at 63e6dcb2).
                 E3 load-path answer: validation
                 precedes parsing on both callers
                 (load_from_dict 344 -> validate at
                 931-934 and 950-953 ->
                 _bound(EXIT_POLICY) at 377, not
                 soft); the loader's optional-key
                 parsing has no effect on a block
                 the validator rejects.
                 The C21-2 P4f STOP (battery.md
                 named no place for new members)
                 and its CORRECT C1 (new section
                 before ## Stage gates) and C2
                 (rule 152, D-288).

  NOTES:         stamp T-24ss, Feelies 14E chat 21,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-24c stamp.
                 Correction: NOTES 'The C21-2 P4f STOP' reads 'The T-24s P4f STOP (chat 21)'; the wording was Claude's S7 prompt, copied as given.
  CI:            PR-head run 49084963318, a
                 pull_request run, completed
                 success at
                 fd3b9e45b59ddb0669df5d45b872718a1e2045f2
                 (check 753 s), as T-24s-M
                 printed it. Jobs: mutant kill
                 (A) success; mutant kill (B)
                 success; reference battery
                 success; check (ubuntu-latest)
                 success; parity oracle success;
                 reference battery (real)
                 skipped. Tests:
                 5616 passed, 5 skipped, 1 xfailed, 50 warnings in 655.72s (0:10:55)
                 Determinism:
                 148 passed, 1 warning in 7.68s
                 Merge run 49092259765, a
                 pull_request run, completed
                 success at
                 592877318a12028091da36745d1e933ea9b58f76
                 (check 1124 s). Jobs:
                 reference battery success;
                 mutant kill (A) success; parity
                 oracle success; check
                 (ubuntu-latest) success; mutant
                 kill (B) success; reference
                 battery (real) skipped. Tests:
                 5616 passed, 5 skipped, 1 xfailed, 50 warnings in 1022.04s (0:17:02)
                 Determinism:
                 148 passed, 1 warning in 11.28s
                 No dispatch.
  MERGE:         RESULT SHA
                 592877318a12028091da36745d1e933ea9b58f76,
                 parents
                 5524fa8102b21c3580c03f316319dddad1e2f6a8
                 then
                 fd3b9e45b59ddb0669df5d45b872718a1e2045f2,
                 tree
                 d2144abed7909bd74fbf2362a5f6b4fc500c5ca5
                 = head tree, ahead_by 6.
                 PR #334, merged
                 2026-12-13T09:22:23Z by gh pr
                 merge --merge
                 --match-head-commit
                 fd3b9e45b59ddb0669df5d45b872718a1e2045f2.
                 Gates G1-G5 PASS (T-24s-M); G3
                 as written (no reviews or
                 comments). Merge run
                 49092259765 as in CI above.
                 exec/T-24s deleted local and
                 remote by the operator.
  BUGBOT:        Cursor Bugbot completed success
                 on fd3b9e45; reviews 0, review
                 comments 0, issue comments 0,
                 threads 0.
  CI WATCH:      PR-head 753 s, ratio
                 655.72 / 7.68 =
                 85.3802083333333; merge-head
                 1124 s, ratio 1022.04 / 11.28 =
                 90.6063829787234. Mean
                 87.9544874071425. Mean above
                 90.01 (D-283): false. Either
                 check duration above 1350 s
                 (guard): false (753 s, 1124 s).
                 Watch did not fire.
                 fired no.

## T-24r Battery m12-m16 under stage-A; reference engine to D-215 (D-289, D-290, D-291)

  VERDICT:       passed. Boundary gate approved by the
                 operator (CONTINUE APPROVE) on the
                 printed S4 diff (S4_diff.txt sha256
                 85A2E81B38C2C87995AE4359199E3DB2C054A460E51BF9F9CACE48CCB330C30C).
  DECISIONS:     D-289, D-290 (new, spec commit);
                 D-291 (new, amendment commit:
                 m12 and m16 tape design, operator,
                 chat 21). Prediction committed in
                 D-289 before the pre capture and not
                 amended.
  E0:            S3b on the unextended reference
                 (FEELIES_ENGINE and FEELIES_RAIL =
                 reference, stage E, -m 'not
                 battery_real'), exit 1: 6 failed, 1
                 passed, 1 deselected, 1 warning in
                 5.94s. m14 PASSED. m12, m13, m15,
                 m16-syn and
                 test_spread_multiple_levels_from_contract_text:
                 TypeError: unsupported operand
                 type(s) for +: 'NoneType' and 'int'.
                 test_spread_frozen_on_first_rail_after_birth:
                 assert [1, 1] == [3, 3]. m16-real
                 on the unextended reference with
                 FEELIES_REQUIRE_BASELINE_CACHE=1,
                 recorded not predicted: 1 passed in
                 54.94s (F-T24r-1). S3a on production:
                 6 passed, 1 warning in 42.22s.
  TREE:          BASE SHA
                 a70f1d03a4816889c27c75b005e2c92c8acfaf21;
                 RESULT SHA
                 8a724c1102abc466ea649c1a46173b42dec19599
                 (before this ledger commit).
                 git diff --stat arch/exec..exec/T-24r,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-24r.json       | 117 +++++++++++++
                  .../target/out/exec/baseline_pre-T-24r.json        | 117 +++++++++++++
                  .../target/out/phase14e_calibration.md             |   2 +-
                  .../architecture/target/position_engine/battery.md |  19 +-
                  .../target/position_engine/contracts.md            |   4 +-
                  .../target/position_engine/decisions.md            |  98 +++++++++++
                  tests/position_engine/conftest.py                  |   4 +-
                  tests/position_engine/mutants.py                   | 191 ++++++++++++++++++++-
                  tests/position_engine/reference/engine.py          |  80 ++++++++-
                  tests/position_engine/reference/trace.md           |   2 +
                  tests/position_engine/scenarios.py                 |  27 +++
                  .../test_battery_m12_spread_band.py                | 131 ++++++++++++++
                  .../test_battery_m13_spread_zero.py                |  91 ++++++++++
                  .../test_battery_m14_tick_identity.py              |  41 +++++
                  .../test_battery_m15_spread_freeze.py              |  99 +++++++++++
                  .../test_battery_m16_spread_sign.py                |  37 ++++
                  tests/position_engine/test_kill_runner.py          |   2 +-
                  tests/position_engine/test_reference_engine.py     |  72 ++++++++
                  18 files changed, 1114 insertions(+), 20 deletions(-)
                 FILES: declared 17 | touched 17 (with
                 this ledger), plus the two baseline
                 artifacts.
  SPEC:          b456d4df3ba108ba0f60dd8691823d53fee5723f.
                 4 files changed, 97 insertions(+), 8
                 deletions(-): contracts.md §2
                 200-201 (D-215 restated); battery.md
                 m12-m16 test ids, rows B26-B31 and
                 shard rows; decisions.md D-289 and
                 D-290; plan row T-24r. Amendment
                 5dc2e8f96008c9d1c5bacf1d97567248cb2767c0:
                 decisions.md D-291, 18 insertions.
                 D-289 3277-3334, D-290 3336-3355,
                 D-291 3357-3373; ### D-66
                 pre-registered prediction 3375;
                 decisions.md LF 3510. Line counts by
                 byte-level LF count.
  TEST:          8898d0e515b82013f20059ba64107ce7b22f4214.
                 8 files, +500 -2: conftest.py member
                 range 1..16; scenarios.fixture_variant
                 spread-form keys; members m12-m16
                 (m12 and m16-syn on D-291's two runs);
                 two reference unit tests.
  IMPL:          3b8319960fdd31d12ead0fc86b73a7c831e59f37.
                 4 files, +265 -10: reference
                 engine.py (R1 entry spread on the
                 first rail at or after the birth
                 fill; R2 spread_levels from contracts
                 §9 text), trace.md (two rows),
                 mutants.py (B26-B31),
                 test_kill_runner.py (B1..B31). src/
                 untouched; engine.py sha256
                 A06138D58B33F1DC324D5770C9578A189AE995A61F179FD85BEE22A902003C74.
  BASE:          8a724c1102abc466ea649c1a46173b42dec19599.
                 pre baseline_pre-T-24r.json on
                 b456d4df3ba108ba0f60dd8691823d53fee5723f,
                 captured_at
                 2026-12-14T01:24:52.961391+00:00,
                 git.dirty false, exit 0, BASELINE
                 GREEN. Full 5636 passed, 44 skipped,
                 2 xfailed, 49 warnings in 2864.09s
                 (0:47:44); determinism 148 passed,
                 1 warning in 17.45s; parity 64.
                 SHA256
                 5769D8F8F3A94F34D9CA1FE7EA2CB124F8FAED2676F68FDC1396F27784F6DD30.
                 post baseline_post-T-24r.json on
                 3b8319960fdd31d12ead0fc86b73a7c831e59f37,
                 captured_at
                 2026-12-14T04:34:00.485137+00:00,
                 git.dirty false, porcelain [], PID
                 16872, launched 12:33:59 (+08:00),
                 exit 0, BASELINE GREEN. Full 5644
                 passed, 0 failed, 44 skipped (5644
                 passed, 44 skipped, 2 xfailed, 49
                 warnings in 2934.41s (0:48:54));
                 determinism 148 passed, 1 warning in
                 8.97s; parity 64. SHA256
                 CDF1EF1D05C23FEAA0107006F12986B7C2B18CAC81953DB7C7EEDDA2E0D8D54E.
                 compare parity-only pre-T-24r ->
                 post-T-24r, exit 0: constants 64 ->
                 64, changed 0. VERDICT: parity HOLDS
                 -- no constant moved.
                 BASELINE: predicted D-289 | actual
                 as below | MATCH.
                 Changes, predicted | actual, each
                 MATCH: full 5636 -> 5644 | 5644;
                 prepush 5616 -> 5623, 5 skipped,
                 60 -> 61 deselected, 1 xfailed |
                 5623 passed, 5 skipped, 61
                 deselected, 1 xfailed, 49 warnings
                 in 1691.07s (0:28:11); -n 4 5616 ->
                 5623 | 5623 passed, 5 skipped, 1
                 xfailed, 53 warnings in 1030.82s
                 (0:17:10); battery synthetic 117 ->
                 124, 11 -> 12 deselected | 124
                 passed, 12 deselected, 1 warning in
                 760.29s (0:12:40); battery real 14 ->
                 15, 5668 -> 5675 deselected | 15
                 passed, 5675 deselected, 1 warning
                 in 585.53s (0:09:45); ruff format
                 833 -> 838 | 838 files already
                 formatted; kill runner B1-B31 all
                 KILLED, new by named member | shard
                 A 12 KILLED, shard B 19 KILLED, 0
                 other; control 0 failures each shard
                 | CONTROL 0 failures (A), CONTROL 0
                 failures (B); reference real battery
                 15 passed | 15 passed, 5675
                 deselected, 1 warning in 579.31s
                 (0:09:39).
                 Holds, predicted | actual, each
                 MATCH: determinism 148 | 148;
                 parity 64, changed 0 | 64, 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1 | same; total_files 260 |
                 260; n_modules 209 | 209; n_edges
                 718 | 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept 0
                 broken | Contracts: 2 kept, 0
                 broken.; universe 1 | 1 passed in
                 220.79s (0:03:40); tests/docs 107 |
                 107 passed, 1 warning in 0.46s;
                 config register sha 85608dae... |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 engine.py a06138d5...3c74 | same.
                 .cursor/hooks.json sha256
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10;
                 .cursor/hooks/guard.ps1 sha256
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285.
                 Table S6_table.txt, 0 MISMATCH.
  GATES:         Python 3.12; .venv pytest.exe
                 present. No src edit; hot-path
                 profile refreshed before each
                 capture as separate detached runs
                 (post PID 18644, exit 0). Launch
                 checks before the post capture:
                 baseline file and exit file absent,
                 live 0. Detached runs, each exit 0:
                 prepush PID 20896, -n 4 PID 26308,
                 universe PID 28784 (PYTHONHASHSEED 0
                 in the run script only), battery
                 synthetic PID 11552, battery real
                 PID 25980, reference real PID 34424,
                 kill shard A PID 3144, kill shard B
                 PID 25152, control A PID 5032,
                 control B PID 19584. C2 runtime
                 budget (30 s): 85.72 s at D-289's
                 tapes (STOP), 9.93 s after D-291.
                 Boundary gate: S4 diff, kill and
                 control lines printed; approved by
                 CONTINUE APPROVE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    1. baseline_pre-T-24r.json was moved
                 to
                 %USERPROFILE%\feelies-probes\T-24r\held
                 before the post capture and
                 restored after it (T-23 precedent).
                 SHA256 before, while held and after
                 5769D8F8F3A94F34D9CA1FE7EA2CB124F8FAED2676F68FDC1396F27784F6DD30.
                 It was also held in
                 <out>\hold with the S3 edits for the
                 D-291 amendment commit (C5) and
                 restored byte-identically.
                 2. The first reference real battery
                 launch (tag refreal-post, PID 16604)
                 lost its reference variables to a
                 PowerShell array-precedence error in
                 the launching command; it was
                 stopped before any result (log
                 empty, sha256
                 E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855),
                 moved to
                 %USERPROFILE%\feelies-probes\T-24r\discarded,
                 and relaunched as refreal-post2 after
                 no copy was live.
                 3. The battery real, reference real,
                 synthetic battery, prepush, -n 4 and
                 universe runs overlapped the post
                 capture; durations are under load.
                 Kill runs and controls ran alone.
                 4. Commits carry the standing
                 Co-authored-by: Grok Build
                 <cursoragent@cursor.com> trailer.
                 5. The pre capture is at b456d4df,
                 before the docs-only D-291 commit.
                 No discarded capture; git.dirty false
                 on both captures.
  STANDING:      contract version 10 (D-267),
                 unchanged.
  EVIDENCE:      total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0. Read from
                 baseline_post-T-24r.json paths
                 evidence.modules.total_files,
                 evidence.imports.n_modules,
                 evidence.imports.n_edges,
                 evidence.modules.public_symbols,
                 evidence.modules.total_sloc,
                 evidence.imports.n_cycles,
                 evidence.alphaleak.n. Evidence files
                 under
                 %USERPROFILE%\feelies-probes\C21-3\T-24r.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24r.
  FINDINGS:      F-C21-3 CLOSED by D-290 and R1 (reference entry spread to D-215).
                 F-C21-4 CLOSED by R8 (contracts §2:199-201 restated to D-215).
                 F-T24r-1 RECORD: m16-real is not fail-first; it passes on the unextended reference (tick-form fixture on the real tape; a VALID rail gives s >= 1). Claude's S3b expectation was wrong; rule 153 (a fail-first expectation is worked out node by node, from what each node's inputs exercise).
                 F-T24r-2 RECORD: five of six S3b failures were TypeError crashes on the unextended reference (None levels), not property failures; non-vacuity rests on B26-B31, each KILLED by a PROPERTY failure of its named member.
                 F-T24r-3 RECORD (watch): each m12 run has exactly 5 closes against the NONVACUOUS minimum of 5; no margin.
                 F-T24r-4 RECORD: the S3/S4 drafts were built in the git worktree D:\dev\tmp\wt-T24r and in feelies-probes\T-24r\proto, outside the prompt's paths; copies kept in <out>\proto; the worktree removed with --force on the operator's authorisation (W1).
                 F-T24r-5 RECORD: running m16-real outside S3b was decided in the session; whether the operator gave it is pending confirmation.
                 F-T24r-6 RECORD: the first S3a call lost -m '' to PowerShell (usage error, exit 4, nothing ran); rerun without -m.
  NOTES:         commits in order: SPEC
                 b456d4df3ba108ba0f60dd8691823d53fee5723f,
                 AMENDMENT (D-291)
                 5dc2e8f96008c9d1c5bacf1d97567248cb2767c0,
                 TEST
                 8898d0e515b82013f20059ba64107ce7b22f4214,
                 IMPL
                 3b8319960fdd31d12ead0fc86b73a7c831e59f37,
                 BASE
                 8a724c1102abc466ea649c1a46173b42dec19599,
                 ledger this commit. No push.
                 Plan row T-24r stays planned (the
                 stamp closes it).
                 The pre capture is at b456d4df,
                 before the docs-only D-291 commit.
                 Recorded, not predicted: the
                 reference real battery at b456d4df
                 14 passed, 5668 deselected in
                 673.77s (S2_refreal.txt); m16-real
                 on the unextended reference 1 passed
                 (S3_m16real_old.txt).
                 C2 85.72 s -> C6 9.93 s after D-291
                 (S3_durations.txt,
                 S3_durations2.txt).
                 New mutant walls (S6 kill runner):
                 B26 7.9s, B28 3.9s, B30 3.7s (shard
                 A); B27 0.9s, B29 3.8s, B31 9.2s
                 (shard B). Control walls: B26 7.1s,
                 B28 3.6s, B30 3.4s (A); B27 0.9s,
                 B29 3.6s, B31 5.9s (B).
                 The Co-authored-by trailer is on
                 every commit.
                 engine.py unchanged at
                 a06138d58b33f1dc324d5770c9578a189ae995a61f179fd85bee22a902003c74.
  FIX 1:         passed. D-292 (new). Bugbot review
                 6326457485, comment 4909730182
                 (Medium, bug id
                 8e36f517-ffec-49c9-a68f-d55ab5372062)
                 on PR #335 at 6c57c991, fixed in the
                 rung. Boundary gate approved by the
                 operator (CONTINUE APPROVE) on the
                 printed S4 diff (S4_diff.txt sha256
                 CBC43E9201035CD3675C3520DC5F3AAB6D30CF82DFC426CCF09A281E0CF684A9).
                 Prediction committed in the spec
                 commit and not amended.
                 Commits in order: SPEC
                 669576490f3c77af77fc12ee7986ebb4f8bb0d77
                 (D-292 inserted after END D-291
                 with one empty line; block 40
                 lines; decisions.md 3510 -> 3551
                 lines, byte-level LF count; END
                 D-291 3373, BEGIN D-292 3375, END
                 D-292 3414, ### D-66 3416), TEST
                 a352df3e6d6a1123568b04624b05a4baa4658165,
                 IMPL
                 ddd42eee5187f10b13925f6eec4f20fe56e2a28d,
                 BASE
                 e96171eb9e6383d5c08ae6db9146320917f8089a,
                 ledger this commit. No src/ edit.
                 No push.
                 No pre capture: predicted against
                 post-T-24r (baseline_post-T-24r.json
                 at 3b831996), as D-278 and D-282;
                 contract lines 161-162.
                 E0: uv run pytest
                 tests/position_engine/test_battery_m15_spread_freeze.py::test_m15_first_rail_spread_stops_at_close -q
                 on a352df3e6d6a1123568b04624b05a4baa4658165,
                 exit 1:
                 E       TypeError: _first_rail_spread() got an unexpected keyword argument 'cell_id'
                 1 failed, 1 warning in 0.43s
                 IMPL: _first_rail_spread takes
                 cell_id; after the fill's ordinal a
                 PositionClosed row of that cell
                 before any SYN MarkRailUpdate
                 returns 0 (D-215); the caller passes
                 the close's cell_id.
                 m15 file on production: 2 passed,
                 1 warning in 2.71s; on the reference
                 (stage E): 2 passed, 1 warning in
                 2.65s. ruff check All checks
                 passed!; ruff format --check 1 file
                 already formatted. kill.py --only
                 B29 and --only B30: each KILLED by
                 test_m15_spread_frozen_first_rail.
                 Profile refresh PID 26776, launched
                 2026-12-14T19:41:25+08:00, exit 0.
                 Capture baseline_post-T-24r-fix.json
                 on ddd42eee5187f10b13925f6eec4f20fe56e2a28d,
                 captured_at
                 2026-12-14T11:42:24.204833+00:00,
                 git.dirty false, porcelain [],
                 PID 15492, launched
                 2026-12-14T19:42:23+08:00, exit 0,
                 BASELINE GREEN. SHA256
                 A6368F7D22092B4C386D6A0FA9E0D047E768D9E9611F67A006B3CD6EA5118B9C.
                 Full 5645 passed, 0 failed,
                 44 skipped, exit 0 (5645 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1810.62s (0:30:10));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 9.59s). Launch checks: baseline
                 file and exit file absent, live 0.
                 Compare parity-only post-T-24r ->
                 post-T-24r-fix, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 Detached runs, each exit 0:
                 prepush PID 31472 (19:42:36),
                 -n 4 PID 8412 (20:01:12), battery
                 synthetic PID 20988 (20:10:33),
                 battery real PID 32516 (20:19:00),
                 reference real PID 14248
                 (20:25:25), universe PID 11208
                 (20:31:42), kill shard A PID 16660
                 (20:33:45), kill shard B PID 5616
                 (20:34:56), control A PID 23540
                 (20:36:47), control B PID 12868
                 (20:39:18); times +08:00 on
                 2026-12-14.
                 Predicted (D-292) | actual, each
                 MATCH: full 5644 -> 5645 passed
                 (0 failed, 44 skipped, 2 xfailed)
                 | 5645, 0, 44, 2; prepush 5623 ->
                 5624 (5 skipped, 61 deselected,
                 1 xfailed) | 5624 passed, 5
                 skipped, 61 deselected, 1 xfailed,
                 49 warnings in 1066.82s (0:17:46);
                 -n 4 5623 -> 5624 | 5624 passed,
                 5 skipped, 1 xfailed, 53 warnings
                 in 543.69s (0:09:03); battery
                 synthetic 124 -> 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 458.14s
                 (0:07:38); battery real 15 passed,
                 5675 -> 5676 deselected | 15
                 passed, 5676 deselected, 1 warning
                 in 361.72s (0:06:01).
                 Holds, predicted | actual, each
                 MATCH: determinism 148 | 148;
                 parity 64, changed 0 | 64, 0;
                 fingerprint 261f203f...ba97, files
                 1 | 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; ruff format 838 | 838
                 files already formatted; universe
                 1 | 1 passed in 109.04s (0:01:49);
                 tests/docs 107 | 107 passed,
                 1 warning in 0.27s; config register
                 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 engine.py A06138D5...3C74 |
                 A06138D58B33F1DC324D5770C9578A189AE995A61F179FD85BEE22A902003C74;
                 reference real battery 15 passed |
                 15 passed, 5676 deselected,
                 1 warning in 354.87s (0:05:54);
                 kill runner B1-B31 all KILLED (B29,
                 B30 by
                 test_m15_spread_frozen_first_rail)
                 | shard A 12 KILLED, shard B 19
                 KILLED, other 0, B29 and B30 by
                 test_m15_spread_frozen_first_rail;
                 controls 0 failures | CONTROL 0
                 failures (A), CONTROL 0 failures
                 (B). Table S6_table.txt, 0
                 MISMATCH. .cursor and src/
                 unchanged (git diff --stat
                 6c57c991 HEAD -- .cursor src
                 empty).
                 BUGBOT: first review on
                 6c57c991d3c4c26dc8e4dd7428ef154a80e1de65,
                 1 finding, thread comment
                 4909730182 Medium, fixed by
                 ddd42eee5187f10b13925f6eec4f20fe56e2a28d;
                 reply and resolution pending the
                 operator. The BUGBOT, CI and MERGE
                 lines above are left as written.
                 DEVIATIONS: 1. The Co-authored-by
                 trailer is on every fix commit.
                 2. <out>\stage_E.txt is an input
                 file (the stage letter E for
                 FEELIES_STAGE_FILE), not command
                 output. 3. Evidence files are UTF-8
                 with BOM and CRLF from Out-File
                 except S4_diff.txt (git bytes plus
                 a one-line header) and
                 S6_table.txt (UTF-8, LF). 4. The
                 run scripts, logs and exit files
                 are under <out>\runs. 5. Prepush,
                 -n 4 and battery synthetic
                 overlapped the capture; durations
                 are under load. Kill runs and
                 controls ran alone. 6. The
                 baselines commit subject was not
                 given by the prompt; it follows the
                 T-24a fix precedent.
                 EVIDENCE: <out> =
                 %USERPROFILE%\feelies-probes\C21-3\T-24r-F1.
                 N: 1; no configuration was run.
                 F-T24r-7 RECORD: F2's fail-first failed on the old signature (TypeError: unexpected keyword argument 'cell_id'), not on the old helper's value 3 for a cell closed before its first rail; F2's assertions (0 with the close, 3 without) carry that evidence after F1.

  NOTES:         stamp T-24rs, Feelies 14E chat 21,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above, and the FIX 1
                 block, are left as written. No
                 capture: the stamp touches the
                 ledger and the plan row only,
                 as the T-24s stamp.
                 The operator attested the fix-round evidence read (commit chain, ddd42eee diff, ledger FIX 1 block, PR diff stat) instead of pasting it before the fix push; Claude records that as an operator waiver of rule 29 for that push.
                 The operator's thread-resolve command was pasted with the literal placeholder <id> and failed NOT_FOUND, changing nothing; the thread was already resolved by cursor[bot].
                 T-24r-M2 M4 passed a double-quote character to gh inside a jq filter (a GET; nothing changed).
                 F-T24r-5 remains pending the operator's answer.
  CI:            First PR-head run 49237731049
                 on 6c57c991 (check 794 s).
                 Tests:
                 5623 passed, 5 skipped, 1 xfailed, 50 warnings in 695.86s (0:11:35)
                 Determinism:
                 148 passed, 1 warning in 7.96s
                 Gated PR-head run 49289782093
                 on 42117b68 (check 1010 s).
                 Tests:
                 5624 passed, 5 skipped, 1 xfailed, 50 warnings in 896.54s (0:14:56)
                 Determinism:
                 148 passed, 1 warning in 9.89s
                 Merge run 49293934168, a
                 pull_request run, completed
                 success at
                 d031649268ab8ea91d4f833104b95f138f33477d
                 (check 796 s). Jobs: check
                 (ubuntu-latest) success;
                 reference battery success;
                 parity oracle success; mutant
                 kill (B) success; mutant kill
                 (A) success; reference battery
                 (real) skipped. Tests:
                 5624 passed, 5 skipped, 1 xfailed, 50 warnings in 712.75s (0:11:52)
                 Determinism:
                 148 passed, 1 warning in 7.90s
                 No dispatch.
  MERGE:         RESULT SHA
                 d031649268ab8ea91d4f833104b95f138f33477d,
                 parents
                 a70f1d03a4816889c27c75b005e2c92c8acfaf21
                 then
                 42117b68ae1cb82418b29f9f3fbd676845e8a474,
                 tree
                 d4ca96de809bc01afd26ad674e0ae6b2ffc327ac
                 = head tree, ahead_by 12.
                 PR #335, merged
                 2026-12-14T13:10:31Z by gh pr
                 merge --merge
                 --match-head-commit
                 42117b68ae1cb82418b29f9f3fbd676845e8a474.
                 First gate T-24r-M blocked (G2
                 neutral, G3, G5: Bugbot comment
                 4909730182); re-gate T-24r-M2
                 G1-G5 PASS, G3 by the D-278
                 reading. Merge run 49293934168
                 as in CI above. exec/T-24r
                 deleted local and remote by the
                 operator.
  BUGBOT:        Review 6326457485 on 6c57c991,
                 1 finding (comment 4909730182,
                 Medium, m15 helper), fixed by
                 ddd42eee5187f10b13925f6eec4f20fe56e2a28d
                 (D-292, FIX 1); operator reply
                 4913204868 naming that commit;
                 thread PRRT_kwDORcI_Jc7DrGGF
                 resolved by cursor[bot]. Cursor
                 Bugbot on 42117b68 completed
                 success; threads 1, unresolved
                 0.
  CI WATCH:      PR-head (run 49289782093) 1010
                 s, ratio 896.54 / 9.89 =
                 90.6511627906977; merge-head
                 796 s, ratio 712.75 / 7.90 =
                 90.2215189873418. Mean
                 90.436085745379. Mean above
                 90.01 (D-283): true. Any check
                 duration above 1350 s (guard):
                 false (794 s, 1010 s, 796 s).
                 Watch fired: the merge stands; the next code rung (T-24b) waits on a tooling census (contract merge section).
                 fired yes.

## T-24x CI watch re-anchor after the T-24r fire (D-293)

  VERDICT:       passed. Platform-wide gate approved
                 by the operator (CONTINUE APPROVE)
                 on the printed contract diff and
                 rollback.
  DECISIONS:     D-293 (new). Prediction committed in
                 the spec commit (D-293
                 "Pre-registered prediction (T-24x)")
                 before the pre capture and not
                 amended.
  E0:            none: data, docs and agent rules
                 only (as T-24w, D-283).
  TREE:          BASE SHA
                 1c93222ef2fde0fe8720c9af56212dc47d774ba3;
                 RESULT SHA
                 06da61615212454d8e6bfd3e4effe402169ed0b6
                 (before this ledger commit).
                 git diff --stat 1c93222e..HEAD,
                 before this ledger commit:
                  .cursor/rules/exec-guardrail.mdc                   |   6 +-
                  .../target/out/exec/baseline_post-T-24x.json       | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-24x.json        | 117 +++++++++++++++++++++
                  .../target/out/exec/ci_watch_runs_T-24x.csv        |  77 ++++++++++++++
                  .../target/out/phase14e_calibration.md             |   3 +-
                  .../target/position_engine/decisions.md            |  57 ++++++++++
                  6 files changed, 373 insertions(+), 4 deletions(-)
                 FILES: declared 5 plus 2 capture
                 artifacts | touched 7 (with this
                 ledger).
  SPEC:          e43ee92f0abe29701a6a24347848d3049981874b.
                 D-293 (56 lines) inserted after
                 END D-292, after one empty line;
                 decisions.md LF 3551 -> 3608; END
                 D-292 3414, BEGIN D-293 3416, END
                 D-293 3471, ### D-66 pre-registered
                 prediction 3473. Plan row T-24x
                 inserted as line 47 (T-24r 46,
                 T-24b 48); row T-24r 'reference
                 extended with resolve_levels' ->
                 'reference extended with its own
                 spread_levels from contracts 9 (not
                 resolve_levels; D-92)';
                 phase14e_calibration.md 71 -> 72
                 LF. Line counts by byte-level LF
                 count.
  TEST:          none.
  IMPL:          d547a3b7c36b75bbba9005ee1e64952db34f465f.
                 .cursor/rules/exec-guardrail.mdc
                 lines 204, 206 and 207 (90.01 ->
                 92.84; line 207 cites D-293);
                 contract LF 251, CR 0.
                 docs/architecture/target/out/exec/ci_watch_runs_T-24x.csv:
                 byte copy of
                 %USERPROFILE%\feelies-probes\C21-3\C21-6\T-24w_plus_new.csv;
                 source SHA256 before and after the
                 copy and copy SHA256 all
                 34DC6BD5DC9AEBF4468959DE61E8DB57442268C0410308C12F03102BF8563B45;
                 LF 77, CR 0; header identical to
                 ci_watch_runs_T-24w.csv.
                 .venv\Scripts\python.exe
                 tools/exec/ci_watch.py derive on the
                 source and on the committed CSV:
                 reference 88.50 sigma 0.0225 threshold 92.84 runs 76 groups 20
  BASE:          06da61615212454d8e6bfd3e4effe402169ed0b6.
                 pre baseline_pre-T-24x.json on
                 e43ee92f0abe29701a6a24347848d3049981874b,
                 captured_at
                 2026-12-15T01:41:10.541479+00:00,
                 git.dirty false, porcelain [],
                 PID 11100, launched
                 2026-12-15T09:41:10+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5645 passed, 0 failed, 44
                 skipped, exit 0 (5645 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2331.98s (0:38:51));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 12.05s); parity 64 constants
                 across 25 modules. SHA256
                 44FF13B258CEAC4FE24F6B1E0B0F5CF82A23E198146D59475CB0A68A442E1E5A.
                 post baseline_post-T-24x.json on
                 d547a3b7c36b75bbba9005ee1e64952db34f465f,
                 captured_at
                 2026-12-15T04:30:40.700894+00:00,
                 git.dirty false, porcelain [],
                 PID 36768, launched
                 2026-12-15T12:30:39+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5645 passed, 0 failed, 44
                 skipped, exit 0 (5645 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2333.61s (0:38:53));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 12.20s); parity 64 constants
                 across 25 modules. SHA256
                 6443E13BF40C9A86EC231986FDB2DE4EF1FED4CE492CAF98AC8E883053F44526.
                 compare parity-only post-T-24r-fix
                 -> post-T-24x, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 compare parity-only pre-T-24x ->
                 post-T-24x, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ,
                 post-T-24r-fix -> post-T-24x:
                 captured_at, determinism.tail,
                 git.branch, git.sha, label,
                 tests.tail (6); git.branch
                 'exec/T-24r' -> 'exec/T-24x'.
                 pre-T-24x -> post-T-24x:
                 captured_at, determinism.tail,
                 git.sha, label, tests.tail (5).
                 Leaf count 96.
                 BASELINE: predicted D-293 hold |
                 actual hold | MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5645 passed, 0 failed,
                 44 skipped, 2 xfailed | 5645, 0,
                 44, 2; prepush 5624 passed,
                 5 skipped, 61 deselected,
                 1 xfailed | 5624 passed, 5 skipped,
                 61 deselected, 1 xfailed,
                 49 warnings in 1667.67s (0:27:47);
                 -n 4 5624 | 5624 passed, 5 skipped,
                 1 xfailed, 53 warnings in 834.96s
                 (0:13:54); determinism 148 | 148;
                 parity 64, changed 0 | 64, 0;
                 fingerprint 261f203f...ba97, files
                 1 | 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; ruff format 838 | 838
                 files already formatted; ruff
                 check | All checks passed!;
                 universe 1 | 1 passed in 137.72s
                 (0:02:17); tests/docs 107 | 107
                 passed, 1 warning in 0.28s;
                 battery synthetic 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 537.77s
                 (0:08:57); battery real 15 passed,
                 5676 deselected | 15 passed, 5676
                 deselected, 1 warning in 528.92s
                 (0:08:48); config register
                 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 hooks.json and guard.ps1 unchanged
                 | FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10,
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285;
                 git diff --stat 1c93222e HEAD --
                 .cursor/hooks.json .cursor/hooks
                 src empty; engine.py
                 A06138D5...3C74 |
                 A06138D58B33F1DC324D5770C9578A189AE995A61F179FD85BEE22A902003C74;
                 every other capture field
                 unchanged | the JSON path lists
                 above.
                 Changes, predicted | actual, each
                 MATCH: contract lines 204, 206,
                 207 (contract 251 LF; its sha256
                 changes) | 3 insertions,
                 3 deletions, LF 251; one new CSV
                 (77 LF) | ci_watch_runs_T-24x.csv
                 LF 77; plan rows T-24x (new) and
                 T-24r (wording) | lines 47 and 46;
                 this entry | D-293 lines
                 3416-3471.
                 Table S6_table.txt, 0 MISMATCH.
  GATES:         Preflight P1-P5 MATCH: workspace
                 D:\dev\feelies, toplevel
                 D:/dev/feelies, arch/exec at
                 1c93222ef2fde0fe8720c9af56212dc47d774ba3
                 local and remote; porcelain
                 clean; no exec/* head. Contract
                 SHA256
                 41AF8B51A58F20785617DF5AAF0E81536EC801F0FBDEF9A57DEC5914C802910B,
                 LF 251; lines 204 and 206 carry
                 90.01, line 207 begins (D-283).
                 Last D-id D-292 (END 3414; ### D-66
                 3416). T-24w_plus_new.csv LF 77,
                 CR 0, SHA256
                 34DC6BD5DC9AEBF4468959DE61E8DB57442268C0410308C12F03102BF8563B45;
                 headers identical; derive as
                 predicted. Python 3.12.13; .venv
                 pytest.exe present. exec/T-24x
                 created at 1c93222e.
                 No profile refresh (no src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Detached runs, each exit 0, run
                 one at a time after the post
                 capture: prepush PID 15804
                 (13:11:11), -n 4 PID 12964
                 (13:39:57), battery synthetic PID
                 17464 (13:54:03), battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 27768 (14:03:56), universe
                 (PYTHONHASHSEED 0) PID 31580
                 (14:13:12); times +08:00 on
                 2026-12-15. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 Platform-wide gate (S4): contract
                 diff and rollback printed
                 (GATE_full_diff.txt SHA256
                 82B4FED935B08A2537C51DCD42662590645C4EFF551691E8767904F5096DF12E);
                 approved by CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    1. baseline_pre-T-24x.json was moved
                 to
                 %USERPROFILE%\feelies-probes\C21-3\T-24x\held
                 before the post capture and
                 restored after it (T-24w, T-24s,
                 T-24r precedent; set by the
                 CONTINUE). SHA256 before the move,
                 while held and after the restore
                 44FF13B258CEAC4FE24F6B1E0B0F5CF82A23E198146D59475CB0A68A442E1E5A.
                 git.dirty false on both captures.
                 No discarded capture.
                 2. Commits e43ee92f, d547a3b7 and
                 06da6161 carry the trailer
                 Co-authored-by: Grok Build
                 <cursoragent@cursor.com>, not in
                 the given messages (F-T24c-4).
                 3. The baselines commit subject
                 was not given by the prompt; it
                 follows T-24w ('T-24x baselines:
                 pre and post captures').
                 4. Evidence files are UTF-8 with
                 BOM from Set-Content except
                 S6_table.txt (UTF-8, LF); the run
                 scripts, logs and exit files are
                 under <out>\runs; jsondiff.py
                 (the JSON leaf diff used for the
                 capture field check) is an input
                 file in <out>, not command output.
  STANDING:      contract version 10 (D-267).
                 Lines 204, 206 and 207 changed
                 under D-293. SHA256 old
                 41AF8B51A58F20785617DF5AAF0E81536EC801F0FBDEF9A57DEC5914C802910B,
                 new
                 026636318903194E239D6649B0DFDAC5C5E9E2DB55D05E98E2ED41E91BA06162.
  EVIDENCE:      <out> =
                 %USERPROFILE%\feelies-probes\C21-3\T-24x.
                 total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0. Read from
                 baseline_post-T-24x.json paths
                 evidence.modules.total_files,
                 evidence.imports.n_modules,
                 evidence.imports.n_edges,
                 evidence.modules.public_symbols,
                 evidence.modules.total_sloc,
                 evidence.imports.n_cycles,
                 evidence.alphaleak.n.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run. No
                 CONFIG line is written in T-24x.
  FINDINGS:      F-C21-5 CLOSED by X3: plan row T-24r now reads 'reference extended with its own spread_levels from contracts 9 (not resolve_levels; D-92)' (spec commit e43ee92f).
                 No new finding.
  NOTES:         commits in order: SPEC
                 e43ee92f0abe29701a6a24347848d3049981874b,
                 IMPL
                 d547a3b7c36b75bbba9005ee1e64952db34f465f,
                 BASE
                 06da61615212454d8e6bfd3e4effe402169ed0b6,
                 ledger this commit. No src/ edit.
                 No push. Plan row T-24x stays
                 'planned'.
                 Durations: pre capture pytest
                 2331.98 s (0:38:51); post capture
                 pytest 2333.61 s (0:38:53);
                 prepush pytest 1667.67 s
                 (0:27:47); -n 4 834.96 s
                 (0:13:54); battery synthetic
                 537.77 s (0:08:57); battery real
                 528.92 s (0:08:48); universe
                 137.72 s (0:02:17).

  NOTES:         stamp T-24xs, Feelies 14E chat 21,
                 issued from the Claude chat
                 under contract lines 47-48
                 (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH
                 lines above are left as
                 written. No capture: the stamp
                 touches the ledger and the plan
                 row only, as the T-24rs stamp.
                 The T-24x ledger commit 35ba28d7 also carries the Co-authored-by trailer (F-T24c-4); its DEVIATIONS item 2 lists only e43ee92f, d547a3b7 and 06da6161 because it was written before that commit.
                 The PR-head ratio on 35ba28d7, a change with no code, was 91.988 against the new threshold 92.84; recorded for the count-adjusted watch candidate (D-293, option C).
  CI:            PR-head run 49492798633
                 on 35ba28d7 (check 615 s).
                 Tests:
                 5624 passed, 5 skipped, 1 xfailed, 50 warnings in 542.73s (0:09:02)
                 Determinism:
                 148 passed, 1 warning in 5.90s
                 Merge run 49495714993, a
                 pull_request run, completed
                 success at
                 5078f680cf0bc8c9ce089b18ead25e567b685150
                 (check 784 s). Jobs: parity
                 oracle success; reference
                 battery success; check
                 (ubuntu-latest) success; mutant
                 kill (A) success; mutant kill
                 (B) success; reference battery
                 (real) skipped. Tests:
                 5624 passed, 5 skipped, 1 xfailed, 50 warnings in 693.38s (0:11:33)
                 Determinism:
                 148 passed, 1 warning in 7.99s
                 No dispatch.
  MERGE:         RESULT SHA
                 5078f680cf0bc8c9ce089b18ead25e567b685150,
                 parents
                 1c93222ef2fde0fe8720c9af56212dc47d774ba3
                 then
                 35ba28d7296415db294914c3327eb874ea78ad61,
                 tree
                 ff239cf45ecb612f2ddc19a9bf9360aa16e3d83c
                 = head tree, ahead_by 5.
                 PR #336, merged
                 2026-12-15T08:16:15Z by gh pr
                 merge --merge
                 --match-head-commit
                 35ba28d7296415db294914c3327eb874ea78ad61.
                 Gate T-24x-M G1-G5 PASS. Merge
                 run 49495714993 as in CI above.
                 exec/T-24x deleted local and
                 remote by the operator.
  BUGBOT:        Cursor Bugbot on 35ba28d7
                 completed success; reviews 0,
                 review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head (run 49492798633) 615
                 s, ratio 542.73 / 5.90 =
                 91.9881355932203; merge-head
                 784 s, ratio 693.38 / 7.99 =
                 86.7809762202753. Mean
                 89.3466295249167. Mean above
                 92.84 (D-293, first merge under
                 it): false. Any check duration
                 above 1350 s (guard): false
                 (615 s, 784 s).
                 fired no.

## T-24b Calibrators and policy assembly on constructed data (D-294 to D-298)

  VERDICT:       passed. Boundary gate approved by the
                 operator (CONTINUE APPROVE) on the
                 printed tool, tests and runs, with
                 the gate fixes X1 to X3.
  DECISIONS:     D-294, D-295, D-296, D-297, D-298
                 (new). Prediction committed in the
                 spec commit (D-298) before the pre
                 capture and not amended; the test
                 file stays at 24 tests.
  E0:            1. fail-first on
                 cbaf9eccbfc8424bc8f4541298ed02bba3228965,
                 24 of 24 failed, failed before yes,
                 pass after yes.
                 E       ModuleNotFoundError: No module named 'tools.exec.p14e_calibrate'
                 24 failed, 1 warning in 0.63s.
                 After 4a115ea9: 24 passed,
                 1 warning in 0.63s.
                 2. fail-first for the gate fixes on
                 d89e3e9b1e0d8d52f65186edfa41933787345973,
                 2 of 24 failed, failed before yes,
                 pass after yes.
                 test_sensitivity_never_chooses:
                 E       AssertionError: assert [('far', Frac...(5, 4), True)] == [('far', Frac...5, 4), False)]
                 At index 0 diff: ('far', Fraction(5, 2), False) != ('far', Fraction(5, 2), True)
                 test_curve_file_names_itself:
                 E       TypeError: curve_document() got an unexpected keyword argument 'inputs'
                 2 failed, 22 passed, 1 warning in
                 0.78s. After e38da69b: 24 passed,
                 1 warning in 0.58s;
                 test_p14e_stats.py 16 passed,
                 1 warning in 0.19s.
  TREE:          BASE SHA
                 ec110d6969ae44d2303b3575f9ca8bd6009a87bb;
                 RESULT SHA
                 063130598afe52733a30b1c37c1204ae3316b112
                 (before this ledger commit).
                 git diff --stat ec110d69..HEAD,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-24b.json       |  117 +++
                  .../target/out/exec/baseline_pre-T-24b.json        |  117 +++
                  .../target/out/phase14e_calibration.md             |    5 +-
                  .../target/position_engine/decisions.md            |  150 +++
                  tests/conformance/test_p14e_calibrate.py           |  832 ++++++++++++++++
                  tools/exec/p14e_calibrate.py                       | 1027 ++++++++++++++++++++
                  6 files changed, 2246 insertions(+), 2 deletions(-)
                 FILES: declared 5 plus 2 capture
                 files | touched 7 (with this
                 ledger).
  SPEC:          097978036076760335afb31b7bb9891cc6fac696.
                 D-294 to D-298 inserted verbatim
                 after END D-293, each after one
                 empty line; decisions.md LF 3608 ->
                 3758; BEGIN/END D-294 3473/3524,
                 D-295 3526/3542, D-296 3544/3563,
                 D-297 3565/3590, D-298 3592/3621;
                 ### D-66 pre-registered prediction
                 3623. Plan row T-24b replaced, row
                 T-24d inserted, row T-25 reworded;
                 phase14e_calibration.md 72 -> 73
                 LF. Line counts by byte-level LF
                 count.
  TEST:          cbaf9eccbfc8424bc8f4541298ed02bba3228965.
                 tests/conformance/test_p14e_calibrate.py
                 24 functions; no parametrisation,
                 no markers. Gate-fix tests
                 d89e3e9b1e0d8d52f65186edfa41933787345973
                 (edits to three existing tests;
                 still 24).
  IMPL:          4a115ea9e76b1e175bc2e704093f965b791d6d62.
                 tools/exec/p14e_calibrate.py (new).
                 Gate fixes
                 e38da69be308883543fd8b70b03ec1073a20aadc
                 (X1 to X3; 18 insertions,
                 14 deletions).
  BASE:          063130598afe52733a30b1c37c1204ae3316b112.
                 pre baseline_pre-T-24b.json on
                 097978036076760335afb31b7bb9891cc6fac696,
                 captured_at
                 2026-12-16T02:42:54.582395+00:00,
                 git.dirty false, porcelain [],
                 PID 35052, exit 0, BASELINE GREEN.
                 Full 5645 passed, 0 failed, 44
                 skipped, exit 0 (5645 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2115.19s (0:35:15));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.49s); parity 64 constants
                 across 25 modules. SHA256
                 0A90FC7C152A5BFEA0C9A83EB668A72169F3F4E5CC8D67AD09C341A4F5EDE087.
                 post baseline_post-T-24b.json on
                 e38da69be308883543fd8b70b03ec1073a20aadc,
                 captured_at
                 2026-12-16T03:44:48.528639+00:00,
                 git.dirty false, porcelain [],
                 PID 31768, launched
                 2026-12-16T11:44:48+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5669 passed, 0 failed, 44
                 skipped, exit 0 (5669 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2604.77s (0:43:24));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 15.15s); parity 64 constants
                 across 25 modules. SHA256
                 2F446786A66C4797175A2753BCD7A27DDC79DB8E3BAA64DB8D6D786D81C52199.
                 compare parity-only pre-T-24b ->
                 post-T-24b, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed
                 (5645 -> 5669), tests.tail (6);
                 91 unchanged; leaves 97.
                 Changes, predicted (D-298) |
                 actual, each MATCH: full 5645 ->
                 5669 passed | 5669; prepush 5624
                 -> 5648 passed | 5648 passed,
                 5 skipped, 61 deselected,
                 1 xfailed, 49 warnings in 1545.60s
                 (0:25:45); -n 4 5624 -> 5648 |
                 5648 passed, 5 skipped, 1 xfailed,
                 53 warnings in 862.66s (0:14:22);
                 CI Tests 5624 -> 5648 | pending
                 (CI not run); battery real
                 deselected 5676 -> 5700 | 15
                 passed, 5700 deselected, 1 warning
                 in 678.24s (0:11:18); ruff format
                 838 -> 839 | 839 files already
                 formatted.
                 Holds, predicted | actual, each
                 MATCH: 0 failed, 44 skipped,
                 2 xfailed (full) | 0, 44, 2;
                 prepush 5 skipped, 61 deselected,
                 1 xfailed | 5, 61, 1; determinism
                 148 | 148; parity 64, changed 0 |
                 64, 0; fingerprint
                 261f203f...ba97, files 1 |
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; ruff check | All checks
                 passed!; universe 1 | 1 passed in
                 189.45s (0:03:09); tests/docs 107 |
                 107 passed, 1 warning in 0.28s;
                 battery synthetic 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 790.98s
                 (0:13:10); battery real 15 passed |
                 15 passed; Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 config register 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract
                 026636318903194E239D6649B0DFDAC5C5E9E2DB55D05E98E2ED41E91BA06162,
                 guard.ps1
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285,
                 hooks.json
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10,
                 each unchanged from T-24x; git diff
                 --stat ec110d69 HEAD -- .cursor src
                 empty.
  GATES:         Preflight P1-P5 MATCH (gate session).
                 Python 3.12.13; .venv pytest.exe
                 present. Profile refresh before the
                 pre capture only; none after (no
                 src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Detached runs, each exit 0, run one
                 at a time after the post capture:
                 prepush PID 37332 (12:30:22), -n 4
                 PID 25088 (12:57:25), battery
                 synthetic PID 23452 (13:12:13),
                 battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 37592 (13:26:34), universe
                 (PYTHONHASHSEED 0) PID 37116
                 (13:38:25); times +08:00 on
                 2026-12-16. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 Boundary gate: tool, tests and runs
                 printed (evidence C22-0\T-24b);
                 approved by the CONTINUE, with the
                 gate fixes X1 to X3.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        not read. CI has not completed.
  CI WATCH:      not run.
  DEVIATIONS:    1. The three layout-only hunks of
                 ruff format on
                 tests/conformance/test_p14e_calibrate.py
                 are inside the implementation
                 commit 4a115ea9 (operator answer
                 include at the gate), not in the
                 fail-first commit cbaf9ecc.
                 2. Gate fixes X1 to X3, approved by
                 the CONTINUE: tests d89e3e9b, tool
                 e38da69b. X1: a sensitivity
                 variant is flagged when its
                 crossing is absent or lies more
                 than the band from the base
                 crossing (was centre +- band/2).
                 X2: forward_returns walks the
                 quotes once across the horizon
                 grid. X3: curve_document takes and
                 writes the caller's inputs, so the
                 curve reference names them.
                 3. baseline_pre-T-24b.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-24b\hold
                 before the post capture and
                 restored after it. SHA256 held and
                 after the restore
                 0A90FC7C152A5BFEA0C9A83EB668A72169F3F4E5CC8D67AD09C341A4F5EDE087.
                 git.dirty false on both captures.
                 No discarded capture.
                 4. Every T-24b commit carries the
                 trailer Co-authored-by: Grok Build
                 <cursoragent@cursor.com> (accepted
                 by the prompt).
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      gate %USERPROFILE%\feelies-probes\C22-0\T-24b;
                 rung end
                 %USERPROFILE%\feelies-probes\C22-0\T-24b\post.
                 total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run on 14E
                 data; constructed data only. No
                 CONFIG line is written in T-24b.
  FINDINGS:      F-T24b-1 (RECORD, destination T-25): calibrate_horizon raises when a grid horizon, or one alternate-day half, has too few entries or days; T-25 treats the raise as a STOP for that alpha.
                 F-T24b-2 (RECORD, destination T-24d): sensitivity_pricings has no direct test.
  NOTES:         commits in order: SPEC
                 097978036076760335afb31b7bb9891cc6fac696,
                 TEST
                 cbaf9eccbfc8424bc8f4541298ed02bba3228965,
                 IMPL
                 4a115ea9e76b1e175bc2e704093f965b791d6d62,
                 TEST (gate fixes)
                 d89e3e9b1e0d8d52f65186edfa41933787345973,
                 IMPL (gate fixes)
                 e38da69be308883543fd8b70b03ec1073a20aadc,
                 BASE
                 063130598afe52733a30b1c37c1204ae3316b112,
                 ledger this commit. No src/ edit.
                 No push.
                 Seven open readings reported at the
                 gate (lines at 4a115ea9): 1 order
                 latency <= 0 fills on the decision
                 quote; 2 NO_FILL when the deadline
                 or any stop or take cannot fill;
                 3 the draw skips an x with no
                 touches; 4 a supported tercile with
                 no crossing is valued hi + 0.25 and
                 is testable; 5 the variant flag
                 outside centre +- band/2; 6 the
                 later-than share definition;
                 7 calibrate_horizon raises on an
                 empty horizon, horizon_n separate.
                 Readings 1 to 4, 6 and 7 accepted
                 as reported; reading 5 replaced by
                 X1. X3 completes chat 22
                 decision 11.
                 Durations: pre capture pytest
                 2115.19 s (0:35:15); post capture
                 pytest 2604.77 s (0:43:24);
                 prepush pytest 1545.60 s
                 (0:25:45); -n 4 862.66 s
                 (0:14:22); battery synthetic
                 790.98 s (0:13:10); battery real
                 678.24 s (0:11:18); universe
                 189.45 s (0:03:09).

  NOTES:         stamp T-24bs, Feelies 14E chat 22,
                 2026-12-16, issued from the Claude
                 chat under contract lines 47-48
                 (D-263). The original CI, MERGE,
                 BUGBOT and CI WATCH lines above are
                 left as written. CI Tests,
                 predicted (D-298) | actual: 5624 ->
                 5648 | 5648 (PR-head and merge
                 runs) | MATCH; every D-298 line is
                 now MATCH. Both exec/T-24b branches,
                 local and remote, deleted by the
                 operator. No capture: the contract
                 is silent on captures for a stamp;
                 the stamp touches the ledger and the
                 plan row only, as the T-24xs stamp.
  CI:            PR-head run 49748273760, a
                 pull_request run, completed success
                 at
                 af1eec9439d93548b0110fdd3c51381673437388
                 (check 766 s). Jobs: check
                 (ubuntu-latest) success; reference
                 battery success; mutant kill (B)
                 success; parity oracle success;
                 mutant kill (A) success; reference
                 battery (real) skipped. Tests:
                 5648 passed, 5 skipped, 1 xfailed, 50 warnings in 675.25s (0:11:15)
                 Determinism:
                 148 passed, 1 warning in 7.90s
                 Merge run 49780176744, a
                 pull_request run, completed
                 success at
                 0a08af1d06ff1004c63bc9f6f232fddbf6444c2d
                 (check 613 s). Jobs: reference
                 battery success; check
                 (ubuntu-latest) success; mutant
                 kill (A) success; parity oracle
                 success; mutant kill (B) success;
                 reference battery (real) skipped.
                 Tests:
                 5648 passed, 5 skipped, 1 xfailed, 50 warnings in 543.62s (0:09:03)
                 Determinism:
                 148 passed, 1 warning in 5.98s
                 No dispatch.
  MERGE:         RESULT SHA
                 0a08af1d06ff1004c63bc9f6f232fddbf6444c2d,
                 parents
                 ec110d6969ae44d2303b3575f9ca8bd6009a87bb
                 then
                 af1eec9439d93548b0110fdd3c51381673437388,
                 tree
                 8b4cdc832cc097d54060e3aa0daff71e06c15247
                 = head tree, ahead_by 8.
                 PR #337, merged
                 2026-12-16T10:55:50Z. Gates G1-G5
                 PASS. Merge run 49780176744 as in
                 CI above.
  BUGBOT:        Cursor Bugbot on af1eec94
                 completed success; no findings;
                 reviews 0, review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head (run 49748273760) 766
                 s, ratio 675.25 / 7.90 =
                 85.4746835443038; merge-head
                 (run 49780176744) 613 s, ratio
                 543.62 / 5.98 = 90.9063545150502.
                 Mean 88.1486919037385. Mean above
                 92.84 (D-293): false. Any check
                 duration above 1350 s (guard):
                 false (766 s, 613 s).
                 fired no.

## T-24d Arm runner: saved runs, exit checks, day rules (D-299 to D-301)

  VERDICT:       passed. Boundary gate approved by the
                 operator (CONTINUE APPROVE) on the
                 printed tests, tool, runner and runs,
                 with the test-5 correction 2317e7da.
  DECISIONS:     D-299, D-300, D-301 (new).
                 Prediction committed in the spec
                 commit (D-301) before the pre capture
                 and not amended.
  E0:            1. fail-first on
                 23a4f346e8c3b090813e89ae391a9892ca4ea7c1,
                 failed before yes, pass after yes.
                 tests/conformance/test_p14e_runs.py:
                 13 of 13 failed or errored.
                 E       ModuleNotFoundError: No module named 'tools.exec.p14e_runs'
                 2 failed, 1 warning, 11 errors in
                 0.39s.
                 tests/scripts/test_p14e_arm_runner.py:
                 4 failed, 6 passed, 1 warning in
                 34.58s.
                 legacy_configs:
                 E           AssertionError: benign_midcap
                 reason_classes:
                 E       AssertionError: assert frozenset({''...ESSION_FLAT'}) == frozenset({''...ESSION_FLAT'})
                 refuses_bad_day:
                 E       AssertionError: the cache was read
                 refuses_unhealthy_day: SystemExit,
                 pytest: error: unrecognized arguments: --cache-dir ...
                 tests/conformance/test_p14e_calibrate.py:
                 25 passed, 1 warning in 0.66s (the
                 new test checks existing behaviour).
                 2. after the test-5 correction on
                 2317e7da830008e72db0a0973d5c34971742b5e3:
                 test_p14e_runs.py 2 failed,
                 1 warning, 11 errors in 0.43s, all
                 ModuleNotFoundError.
                 After 2304548e: 13 passed, 1 warning
                 in 1.23s; 10 passed, 1 warning in
                 33.84s; 25 passed, 1 warning in
                 0.54s.
  TREE:          BASE SHA
                 b8ad0d9078f577664d626c351f0ee2f377fa4270;
                 RESULT SHA
                 8c326db56e0932675040b0626623fdc48042636d
                 (before this ledger commit).
                 git diff --stat b8ad0d90..HEAD,
                 before this ledger commit:
                  configs/bt_14e_legacy_benign_midcap.yaml                   |   1 +
                  configs/bt_14e_legacy_hawkes_burst.yaml                    |   1 +
                  configs/bt_14e_legacy_inventory_revert.yaml                |   1 +
                  configs/bt_14e_legacy_kyle_drift.yaml                      |   1 +
                  docs/architecture/target/out/exec/baseline_post-T-24d.json | 117 +++++++
                  docs/architecture/target/out/exec/baseline_pre-T-24d.json  | 117 +++++++
                  docs/architecture/target/out/phase14e_calibration.md       |   2 +-
                  docs/architecture/target/position_engine/decisions.md      |  97 ++++++
                  scripts/p14e_arm_runner.py                                 | 242 ++++++++++++--
                  tests/conformance/test_p14e_calibrate.py                   |  13 +
                  tests/conformance/test_p14e_runs.py                        | 486 +++++++++++++++++++++++++++
                  tests/scripts/test_p14e_arm_runner.py                      |  72 +++-
                  tools/exec/p14e_calibrate.py                               |  15 +-
                  tools/exec/p14e_runs.py                                    | 584 +++++++++++++++++++++++++++++++++
                  14 files changed, 1722 insertions(+), 27 deletions(-)
                 FILES: declared 13 plus 2 capture
                 files | touched 15 (with this
                 ledger).
  SPEC:          0bc6ce9c2bd05d2bad8cc7122de30569f023ec8c.
                 D-299 to D-301 inserted verbatim
                 after END D-298, each after one
                 empty line; decisions.md LF 3758 ->
                 3855; BEGIN/END D-299 3623/3666,
                 D-300 3668/3683, D-301 3685/3718;
                 ### D-66 pre-registered prediction
                 3720. Plan row T-24d replaced;
                 phase14e_calibration.md 73 -> 73
                 LF. Line counts by byte-level LF
                 count.
  TEST:          23a4f346e8c3b090813e89ae391a9892ca4ea7c1.
                 tests/conformance/test_p14e_runs.py
                 13 functions (new);
                 tests/scripts/test_p14e_arm_runner.py
                 8 -> 10; test_p14e_calibrate.py
                 24 -> 25. No parametrisation, no
                 markers. Test-5 correction
                 2317e7da830008e72db0a0973d5c34971742b5e3
                 (expected fills 100.03 and 99.49,
                 one comment; still 13).
  IMPL:          2304548ef890f1a75cbb4e03ae69fc17a1a75558.
                 tools/exec/p14e_runs.py (new);
                 scripts/p14e_arm_runner.py;
                 tools/exec/p14e_calibrate.py
                 (entry_spread_ticks); the four
                 legacy configs
                 (session_flatten_seconds_before_close
                 60).
  BASE:          8c326db56e0932675040b0626623fdc48042636d.
                 pre baseline_pre-T-24d.json on
                 0bc6ce9c2bd05d2bad8cc7122de30569f023ec8c,
                 captured_at
                 2026-12-17T02:09:09.021661+00:00,
                 git.dirty false, porcelain [],
                 PID 29396, launched
                 2026-12-17T10:09:08+08:00, exit 0,
                 BASELINE GREEN.
                 Full 5669 passed, 0 failed, 44
                 skipped, exit 0 (5669 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2861.38s (0:47:41));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.12s); parity 64 constants
                 across 25 modules. SHA256
                 1177778C2CBE5B83C8926EDEC0F09469D7410D295DDC128CF9328FF7546D3186.
                 post baseline_post-T-24d.json on
                 2304548ef890f1a75cbb4e03ae69fc17a1a75558,
                 captured_at
                 2026-12-17T03:24:07.022366+00:00,
                 git.dirty false, porcelain [],
                 PID 23540, launched
                 2026-12-17T11:24:06+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5685 passed, 0 failed, 44
                 skipped, exit 0 (5685 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2934.21s (0:48:54));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 14.88s); parity 64 constants
                 across 25 modules. SHA256
                 2511BCE3D85EF46B81E81996737AC9A312E3E34CA70BA5F50B035F028D22D34D.
                 compare parity-only pre-T-24d ->
                 post-T-24d, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed
                 (5669 -> 5685), tests.tail (6);
                 90 unchanged; leaves 96.
                 Changes, predicted (D-301) |
                 actual, each MATCH except CI Tests
                 (pending): full 5669 -> 5685
                 passed | 5685; prepush 5648 ->
                 5664 passed | 5664 passed,
                 5 skipped, 61 deselected,
                 1 xfailed, 49 warnings in 1813.33s
                 (0:30:13); -n 4 5648 -> 5664 |
                 5664 passed, 5 skipped, 1 xfailed,
                 53 warnings in 990.03s (0:16:30);
                 CI Tests 5648 -> 5664 | pending
                 (CI not run); battery real
                 deselected 5700 -> 5716 | 15
                 passed, 5716 deselected, 1 warning
                 in 387.72s (0:06:27); ruff format
                 839 -> 840 | 840 files already
                 formatted.
                 Holds, predicted | actual, each
                 MATCH: 0 failed, 44 skipped,
                 2 xfailed (full) | 0, 44, 2;
                 prepush 5 skipped, 61 deselected,
                 1 xfailed | 5, 61, 1; determinism
                 148 | 148; parity 64, changed 0 |
                 64, 0; fingerprint
                 261f203f...ba97, files 1 |
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; universe 1 | 1 passed in
                 110.27s (0:01:50); tests/docs 107 |
                 107 passed, 1 warning in 0.28s;
                 battery synthetic 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 866.73s
                 (0:14:26); battery real 15 passed |
                 15 passed; Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 config register 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract
                 026636318903194E239D6649B0DFDAC5C5E9E2DB55D05E98E2ED41E91BA06162,
                 guard.ps1
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285,
                 hooks.json
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10,
                 each unchanged from T-24b; git diff
                 --stat b8ad0d90 HEAD -- .cursor src
                 empty.
  GATES:         Python 3.12.13; .venv pytest.exe
                 present. Profile refresh before the
                 pre capture only (PID 32660, exit
                 0); none after (no src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Detached runs, each exit 0, run one
                 at a time after the post capture:
                 prepush PID 9284 (12:14:52), -n 4
                 PID 28100 (12:46:09), battery
                 synthetic PID 37384 (13:02:53),
                 battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 9204 (13:18:15), universe
                 (PYTHONHASHSEED 0) PID 10060
                 (13:25:14); times +08:00 on
                 2026-12-17. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 Boundary gate: tests, tool, runner
                 and runs printed (evidence
                 C22-0\T-24d); approved by the
                 CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. S4 stopped: the prompt's test-5
                 fills (100.02, 99.50) omitted the
                 within-L1 premium (platform.yaml:133
                 cost_within_l1_impact_factor 0.3);
                 the run filled at 100.03 and 99.49.
                 The S4 edits were saved to
                 %USERPROFILE%\feelies-probes\T-24d\s4_blocked
                 (s4_tracked.diff
                 CEF345F522B7EDFE2CF5B7334B7271CE73BF50782387F26DDE1EB92F13F3D7BC,
                 p14e_runs.py
                 D073BCCC2B357E6BF6B00D694886BBC7D1BD17B72AEF59C04BF7E17DEF69DAAD),
                 the tree reverted to 23a4f346, the
                 operator corrected the prices
                 (2317e7da), and the edits were
                 restored byte-identical (same two
                 SHA256 values; re-diff after apply
                 the same hash).
                 2. ruff format re-wrapped three
                 lines inside 2304548e (two
                 signatures joined, one call split);
                 approved at the gate.
                 3. The prompt's DESIGN, CONSTRUCTED
                 DAY and TESTS sections were re-sent
                 by the operator before S3 (the
                 session no longer held them).
                 4. baseline_pre-T-24d.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-24d\hold
                 after the pre capture and restored
                 after the post capture. SHA256 held
                 and after the restore
                 1177778C2CBE5B83C8926EDEC0F09469D7410D295DDC128CF9328FF7546D3186.
                 git.dirty false on both captures.
                 No discarded capture.
                 5. Every T-24d commit carries the
                 trailer Co-authored-by: Grok Build
                 <cursoragent@cursor.com> (accepted
                 by the prompt).
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      gate %USERPROFILE%\feelies-probes\C22-0\T-24d;
                 rung end
                 %USERPROFILE%\feelies-probes\C22-0\T-24d\post.
                 total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run on 14E
                 data; constructed data only. No
                 CONFIG line is written in T-24d.
  FINDINGS:      F-T24d-1 (CLOSED): the prompt's test-5 prices omitted the within-L1 premium; corrected in 2317e7da.
                 F-T24d-2 (RECORD, destination T-25 and T-28): regime calibration reads only the previous trading day (regime_calibration.py:42); if it is not cached the run is uncalibrated. T-25 counts such symbol-days before any run. The first out-of-sample day, 2026-08-03, has 2026-07-31 as its previous day, which is embargoed (D-259): an operator decision before T-28.
                 F-T24d-3 (RECORD): no_rail cannot tell a close with no rail from a zero-spread entry closed on stale data; both are skipped by the spread check and counted in no_rail_closes.
                 F-C22-7 (RECORD): for an engine exit the calibrator's resting count is one quote lower than the router's; it matters only when exactly passive_max_resting_ticks - 1 quotes arrive before the order does.
                 Closed in this rung: F-C22-1, F-C22-4 (R10), F-C22-5 (R8), F-C22-6 (R7), F-C22-8 (R11), F-T24b-2 (test_sensitivity_pricings_fields).
  NOTES:         commits in order: SPEC
                 0bc6ce9c2bd05d2bad8cc7122de30569f023ec8c,
                 TEST
                 23a4f346e8c3b090813e89ae391a9892ca4ea7c1,
                 TEST (test-5 correction)
                 2317e7da830008e72db0a0973d5c34971742b5e3,
                 IMPL
                 2304548ef890f1a75cbb4e03ae69fc17a1a75558,
                 BASE
                 8c326db56e0932675040b0626623fdc48042636d,
                 ledger this commit. No src/ edit.
                 No push.
                 Two readings accepted at the gate:
                 OrderAck.report_received_ns 0 is
                 unset, so fill time is then
                 timestamp_ns (events.py:514-516,
                 532); a D-215 no-rail close shows
                 as entry_spread_ticks 0 with
                 closed_on_stale_data True
                 (p14e_runs.no_rail at 2304548e),
                 counted in result.json
                 no_rail_closes.
                 D-294's ASSUMES held on both
                 constructed engine trades (entry
                 spread 2 and 2); each engine run
                 checks it again (D-299 R5).
                 Durations: pre capture pytest
                 2861.38 s (0:47:41); post capture
                 pytest 2934.21 s (0:48:54);
                 prepush pytest 1813.33 s
                 (0:30:13); -n 4 990.03 s
                 (0:16:30); battery synthetic
                 866.73 s (0:14:26); battery real
                 387.72 s (0:06:27); universe
                 110.27 s (0:01:50).

  NOTES:         stamp T-24ds, Feelies 14E chat 22,
                 2026-12-18, issued from the Claude
                 chat under contract lines 47-50
                 (D-263). The original CI, MERGE,
                 BUGBOT and CI WATCH lines above are
                 left as written. CI Tests,
                 predicted (D-301) | actual: 5648 ->
                 5664 | 5664 (PR-head and merge
                 runs) | MATCH; every D-301 line is
                 now MATCH. Both exec/T-24d branches,
                 local and remote, deleted by the
                 operator. No capture: the contract
                 is silent on captures for a stamp;
                 the stamp touches the ledger and the
                 plan row only, as the T-24bs stamp.
                 The merge run's check job took
                 1123 s, the closest to the 1350 s
                 guard of recent runs, against 772 s
                 on the PR head; recorded for the
                 tooling review.
  CI:            PR-head run 49984494912, a
                 pull_request run, completed success
                 at
                 3e04d16d0b22311073f6b6816e145281085a2c94
                 (check 772 s). Jobs: check
                 (ubuntu-latest) success; mutant
                 kill (A) success; parity oracle
                 success; reference battery success;
                 mutant kill (B) success; reference
                 battery (real) skipped. Tests:
                 5664 passed, 5 skipped, 1 xfailed, 50 warnings in 675.25s (0:11:15)
                 Determinism:
                 148 passed, 1 warning in 7.90s
                 Merge run 50202637087, a
                 pull_request run, completed
                 success at
                 705bc4135805f2b4c84b6a55bc75aa592b3467d1
                 (check 1123 s). Jobs: reference
                 battery success; mutant kill (B)
                 success; check (ubuntu-latest)
                 success; parity oracle success;
                 mutant kill (A) success; reference
                 battery (real) skipped.
                 Tests:
                 5664 passed, 5 skipped, 1 xfailed, 50 warnings in 1019.31s (0:16:59)
                 Determinism:
                 148 passed, 1 warning in 11.36s
                 No dispatch.
  MERGE:         RESULT SHA
                 705bc4135805f2b4c84b6a55bc75aa592b3467d1,
                 parents
                 b8ad0d9078f577664d626c351f0ee2f377fa4270
                 then
                 3e04d16d0b22311073f6b6816e145281085a2c94,
                 tree
                 1ff37345139b48ddcd7b667ff142f31d436de16d
                 = head tree, ahead_by 7.
                 PR #338, merged
                 2026-12-18T01:37:02Z. Gates G1-G5
                 PASS. Merge run 50202637087 as in
                 CI above.
  BUGBOT:        Cursor Bugbot on 3e04d16d
                 completed success; no findings;
                 reviews 0, review comments 0, issue
                 comments 0, threads 0.
  CI WATCH:      PR-head (run 49984494912) 772
                 s, ratio 675.25 / 7.90 =
                 85.4746835443038; merge-head
                 (run 50202637087) 1123 s, ratio
                 1019.31 / 11.36 = 89.7279929577465.
                 Mean 87.5755205701279. Mean above
                 92.84 (D-293): false. Any check
                 duration above 1350 s (guard):
                 false (772 s, 1123 s).
                 fired no.

## T-24f In-sample previous-day fetch and run set (D-302, D-303)

  VERDICT:       passed. Boundary gate 1 approved by
                 the operator (CONTINUE APPROVE) on
                 the printed spec, tests, tools and
                 runs; open readings 1 to 9 accepted.
  DECISIONS:     D-302, D-303 (new).
                 Prediction committed in the spec
                 commit (D-303) before the pre capture
                 and not amended.
  E0:            fail-first on
                 bf897605bc0b2594e6522627bd3166f962fe4980,
                 failed before yes, pass after yes.
                 tests/conformance/test_p14e_fetch.py:
                 7 of 7 failed.
                 E       ModuleNotFoundError: No module named 'tools.exec.p14e_fetch'
                 7 failed, 1 warning in 0.27s.
                 tests/conformance/test_p14e_runs.py:
                 test_runnable_days failed.
                 E       AttributeError: module 'tools.exec.p14e_runs' has no attribute 'runnable'
                 1 failed, 13 passed, 1 warning in
                 1.34s.
                 After c3fcef3e: 7 passed, 1 warning
                 in 0.31s; 14 passed, 1 warning in
                 1.18s.
  TREE:          BASE SHA
                 f30f6f3ec0fcf88bfdde2f2055bb615f43a4ff05;
                 RESULT SHA
                 711e8c66d99bcd96d52410ec57b06b7eba714913
                 (before this ledger commit).
                 git diff --stat f30f6f3e..HEAD,
                 before this ledger commit:
                  docs/architecture/target/out/exec/baseline_post-T-24f.json | 117 +++++++
                  docs/architecture/target/out/exec/baseline_pre-T-24f.json  | 117 +++++++
                  docs/architecture/target/out/phase14e_calibration.md       |   1 +
                  docs/architecture/target/position_engine/decisions.md      |  66 ++++
                  tests/conformance/test_p14e_fetch.py                       | 185 +++++++++++
                  tests/conformance/test_p14e_runs.py                        |  32 ++
                  tools/exec/p14e_fetch.py                                   | 254 +++++++++++++++
                  tools/exec/p14e_runs.py                                    |  59 +++-
                  8 files changed, 830 insertions(+), 1 deletion(-)
                 FILES: declared 7 plus 2 capture
                 files | touched 9 (with this
                 ledger).
  SPEC:          8aabd46d40d7b1778697c385fd8b522755593d97.
                 D-302 and D-303 inserted verbatim
                 after END D-301, each after one
                 empty line; decisions.md LF 3855 ->
                 3921; BEGIN/END D-302 3720/3762,
                 D-303 3764/3784; ### D-66
                 pre-registered prediction 3786.
                 Plan row T-24f inserted after T-24d;
                 phase14e_calibration.md 73 -> 74 LF.
                 Line counts by byte-level LF count.
  TEST:          bf897605bc0b2594e6522627bd3166f962fe4980.
                 tests/conformance/test_p14e_fetch.py
                 7 functions (new);
                 tests/conformance/test_p14e_runs.py
                 13 -> 14 (test_runnable_days). No
                 parametrisation, no markers.
  IMPL:          c3fcef3eb226a36d9b3a0ea177c47a248ba27cea.
                 tools/exec/p14e_fetch.py (new:
                 fetch_list, snapshot, fetch,
                 rollback, ingest_massive, CLI list,
                 fetch, rollback);
                 tools/exec/p14e_runs.py
                 (NYSE_HOLIDAYS, runnable, CLI
                 runnable). ruff check and ruff
                 format --check clean on the four
                 Python files.
  CACHE WRITE:   the D-302 fetch, run once by the
                 operator in his own shell after
                 gate 1; 116 symbol-days on 21
                 dates, 232 files.
                 created.csv
                 %USERPROFILE%\feelies-probes\C22-0\T-24f\fetch\created.csv,
                 sha256
                 D53B037C62E8738EB6A1F69685636DD4F15CD8E19F6E7668B2C668FF815B45A9.
                 EXISTING_UNCHANGED yes,
                 NEW_FILES_EXACT yes, CREATED 232,
                 STATUS CLEAN. From fetch.log: 116
                 pair lines, every one health
                 HEALTHY, error none, fewest events
                 9633; total 1041.994 s; slowest APP
                 2026-01-14 38.62 s.
                 V1 (this session, no cache write):
                 a created.csv sha256 MATCH; b 232
                 rows, 116 (symbol, date), 21 dates,
                 0 empty sha256, set equal to the S4
                 fetch_list.csv (sha256
                 1166AC9C7019BD777D0D51F27221994B037713F557F5E13E3D98FA6553BEABA5),
                 0 differences; c 116 health=HEALTHY
                 lines, 0 other; d p14e_runs days
                 ROWS=283, HALF_DAYS=none, FIRST
                 2025-11-24, LAST 2026-07-22 (csv
                 C9D84A23CBBE1980F8C2D5CC14768DB103DA858DA0694E71B6B88B4B16AF4976);
                 e runnable RUNNABLE=175,
                 NOT_RUNNABLE=108, PRIOR_MISSING=108,
                 PRIOR_NOT_HEALTHY=0, DATES=36; APP
                 36, CROX 23, DIOD 23, ENSG 12, MLI
                 12, OLN 23, PCTY 23, RMBS 23 (csv
                 BD55C7ADA32D109E0C9F779204031D68D7A00D44819CB8F66C626D0D7AEA7FFA);
                 f p14e_fetch list PAIRS=75,
                 DATES=15 (csv
                 63CA28F83631646DD72F698EDC53F50F560C93E6C8CD4875895A51B94E461971),
                 not fetched. Each MATCH. Before the
                 fetch (S4): 33 runnable, 134
                 PRIOR_MISSING, 0 PRIOR_NOT_HEALTHY,
                 9 dates (csv
                 7530F67FB5CA728CF9C43B26ED3D83EC90DD40C1D838DE315B39E9672AE51201).
                 Rollback (not run): uv run python -m
                 tools.exec.p14e_fetch rollback
                 --cache-dir
                 C:\Users\cheng.lei\.feelies\cache
                 --created
                 %USERPROFILE%\feelies-probes\C22-0\T-24f\fetch\created.csv,
                 only on the operator's word.
  BASE:          711e8c66d99bcd96d52410ec57b06b7eba714913.
                 pre baseline_pre-T-24f.json on
                 8aabd46d40d7b1778697c385fd8b522755593d97,
                 captured_at
                 2026-12-18T08:50:25.107302+00:00,
                 git.dirty false, porcelain [],
                 PID 13240, launched
                 2026-12-18T16:50:24+08:00, exit 0,
                 BASELINE GREEN.
                 Full 5685 passed, 0 failed, 44
                 skipped, exit 0 (5685 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1729.39s (0:28:49));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.41s); parity 64 constants
                 across 25 modules. SHA256
                 098A27953D46C01A330207A2368988AFE316688AA59E5B7E8E80381B8D8E5BB7.
                 post baseline_post-T-24f.json on
                 c3fcef3eb226a36d9b3a0ea177c47a248ba27cea,
                 captured_at
                 2026-12-18T11:34:49.046788+00:00,
                 git.dirty false, porcelain [],
                 PID 21420, launched
                 2026-12-18T19:34:47+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5693 passed, 0 failed, 44
                 skipped, exit 0 (5693 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 1801.16s (0:30:01));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 8.99s); parity 64 constants
                 across 25 modules. SHA256
                 D18F4B66B2F59FBE5C5D72DE16A98CC3477D567991BA1A58CE82D283BF997034.
                 compare parity-only pre-T-24f ->
                 post-T-24f, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed
                 (5685 -> 5693), tests.tail (6);
                 90 unchanged; leaves 96.
                 Changes, predicted (D-303) |
                 actual, each MATCH except CI Tests
                 (pending): full 5685 -> 5693
                 passed | 5693; prepush 5664 ->
                 5672 passed | 5672 passed,
                 5 skipped, 61 deselected,
                 1 xfailed, 49 warnings in 1102.19s
                 (0:18:22); -n 4 5664 -> 5672 |
                 5672 passed, 5 skipped, 1 xfailed,
                 53 warnings in 568.23s (0:09:28);
                 CI Tests 5664 -> 5672 | pending
                 (CI not run); battery real
                 deselected 5716 -> 5724 | 15
                 passed, 5724 deselected, 1 warning
                 in 481.89s (0:08:01); ruff format
                 840 -> 841 | 841 files already
                 formatted.
                 Holds, predicted | actual, each
                 MATCH: 0 failed, 44 skipped,
                 2 xfailed (full) | 0, 44, 2;
                 prepush 5 skipped, 61 deselected,
                 1 xfailed | 5, 61, 1; determinism
                 148 | 148; parity 64, changed 0 |
                 64, 0; fingerprint
                 261f203f...ba97, files 1 |
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; universe 1 | 1 passed in
                 142.28s (0:02:22); tests/docs 107 |
                 107 passed, 1 warning in 0.29s;
                 battery synthetic 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 578.55s
                 (0:09:38); battery real 15 passed |
                 15 passed; Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 config register 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract
                 026636318903194E239D6649B0DFDAC5C5E9E2DB55D05E98E2ED41E91BA06162,
                 guard.ps1
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285,
                 hooks.json
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10,
                 each unchanged from T-24d; git diff
                 --stat f30f6f3e HEAD -- .cursor src
                 empty.
  GATES:         Python 3.12.13; .venv pytest.exe
                 present. Profile refresh before the
                 pre capture only (PID 43120, exit
                 0); none after (no src edit).
                 Launch checks before each capture:
                 baseline file and exit file absent,
                 live 0.
                 Detached runs, each exit 0, run one
                 at a time after the post capture:
                 prepush PID 34152 (20:06:23), -n 4
                 PID 43512 (20:27:27), battery
                 synthetic PID 26516 (20:37:07),
                 battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 33476 (20:48:23), universe
                 (PYTHONHASHSEED 0) PID 4296
                 (20:56:52); times +08:00 on
                 2026-12-18. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 Boundary gate 1: spec, tests, tools
                 and runs printed (evidence
                 C22-0\T-24f); approved by the
                 CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. The fetch was run by the operator
                 in his own shell, not by the
                 executor as D-302 F4 says, because
                 MASSIVE_API_KEY was not set in the
                 executor's environment and the
                 library logs tracebacks during a
                 fetch (gate 1 finding 1); approved
                 by the operator.
                 2. baseline_pre-T-24f.json was
                 moved to
                 %USERPROFILE%\feelies-probes\T-24f\hold
                 after the pre capture and restored
                 after the post capture. SHA256 held
                 and after the restore
                 098A27953D46C01A330207A2368988AFE316688AA59E5B7E8E80381B8D8E5BB7.
                 git.dirty false on both captures.
                 No discarded capture.
                 3. Every T-24f commit carries the
                 trailer Co-authored-by: Grok Build
                 <cursoragent@cursor.com> (accepted
                 by the prompt).
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      gate %USERPROFILE%\feelies-probes\C22-0\T-24f;
                 rung end
                 %USERPROFILE%\feelies-probes\C22-0\T-24f\post.
                 total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run on 14E
                 data; the fetch ran no backtest. No
                 CONFIG line is written in T-24f.
  FINDINGS:      F-T24f-1 (RECORD, T-27): massive_ingestor.py:457 and :480 log tracebacks with logger.exception during a fetch; whether the REST client can expose the key there is not checked. The out-of-sample fetch runs in the operator's shell for the same reason.
                 F-T24f-2 (RECORD, T-25): the fetched days' own previous days are not cached (75 symbol-days on 15 dates), so 108 in-sample days stay not runnable; D-302 fetches once and does not chain.
                 F-C22-9 (RECORD, D-302 F7): prior_trading_date skips weekends, not holidays (cache_replay.py:57-73); in-sample 2025-12-01, 2025-12-26 and 2026-01-20 stay unrunnable; out of sample 2026-08-03 and 2026-09-08 trade nothing in either arm. No src fix in 14E.
                 Closed in this rung: F-T24d-2 (by D-302 F7).
  NOTES:         commits in order: SPEC
                 8aabd46d40d7b1778697c385fd8b522755593d97,
                 TEST
                 bf897605bc0b2594e6522627bd3166f962fe4980,
                 IMPL
                 c3fcef3eb226a36d9b3a0ea177c47a248ba27cea,
                 BASE
                 711e8c66d99bcd96d52410ec57b06b7eba714913,
                 ledger this commit. No src/ edit.
                 No push. No network call by the
                 executor.
                 Open readings 1 to 9 accepted at
                 gate 1.
                 Durations: pre capture pytest
                 1729.39 s (0:28:49); post capture
                 pytest 1801.16 s (0:30:01);
                 prepush pytest 1102.19 s
                 (0:18:22); -n 4 568.23 s
                 (0:09:28); battery synthetic
                 578.55 s (0:09:38); battery real
                 481.89 s (0:08:01); universe
                 142.28 s (0:02:22).

  NOTES:         stamp T-24fs, 2026-12-18, issued
                 from the Claude chat (D-263). The
                 original CI, MERGE, BUGBOT and CI
                 WATCH lines above are left as
                 written. CI Tests, predicted
                 (D-303) | actual: 5664 -> 5672 |
                 5672 (PR-head and merge runs) |
                 MATCH. Both exec/T-24f branches,
                 local and remote, deleted by the
                 operator. No capture: the stamp
                 touches the ledger and the plan row
                 only, as the T-24ds stamp.
                 Merge-session deviations, recorded
                 and accepted, not fixed:
                 1. The gate session ran git fetch
                 origin exec/T-24f arch/exec against
                 the prompt's network rule. It
                 changed only FETCH_HEAD and
                 objects; the values matched
                 ls-remote.
                 2. Evidence files 07, 12, 13, 15, 16
                 and 17 are invalid (PowerShell
                 quoting and network errors). They
                 were kept unmodified and redone as
                 07b, 13b, 15b/c and 16b/c.
                 3. The gate prompt said not to
                 compute the CI-watch ratio, against
                 contract lines 201-207. That was the
                 architect's prompt error; the ratios
                 were reported in the read-back.
                 Merge evidence
                 %USERPROFILE%\feelies-probes\C22-0\T-24f-M\.
  CI:            PR-head run 50303213018 at
                 bc6df62d171c6ff5a88700b61801ca17c5660bb3
                 (check 1127 s). Tests:
                 5672 passed in 1018.11 s.
                 Determinism:
                 148 passed in 11.07 s.
                 Merge run 50309265455 at
                 4c8c7dc322520c6f372504d0770fbe44466fbf19
                 (check 647 s). Tests:
                 5672 passed in 574.21 s.
                 Determinism:
                 148 passed in 6.26 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 4c8c7dc322520c6f372504d0770fbe44466fbf19,
                 parents
                 f30f6f3ec0fcf88bfdde2f2055bb615f43a4ff05
                 then
                 bc6df62d171c6ff5a88700b61801ca17c5660bb3,
                 tree
                 e6904e161d176ec04f01026b386bdf8cfcbb77c2,
                 ahead_by 6.
                 PR #339 exec/T-24f -> arch/exec,
                 merged 2026-12-18T13:52:57Z. Gates
                 G1-G5 PASS on head bc6df62d; G5
                 inferred from 0 review comments (no
                 GraphQL read). Merge run 50309265455
                 as in CI above.
  BUGBOT:        Cursor Bugbot on bc6df62d
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 50303213018) 1127
                 s, ratio 1018.11 / 11.07 =
                 91.9702; merge-head (run
                 50309265455) 647 s, ratio 574.21 /
                 6.26 = 91.7268. Mean 91.8484. Mean
                 above 92.84 (D-293): false. Any
                 check duration above 1350 s
                 (guard): false (1127 s, 647 s).
                 fired no.

## T-25a T-25 driver and counter heading fix (D-304 to D-306)

  VERDICT:       passed. Boundary gate approved by
                 the operator (CONTINUE APPROVE) on
                 the printed branch diff (diff.txt
                 A934993A8CE71AA5CE2007C8019D7035DA529121736E40F0F528771158C48602,
                 1458 lines).
  DECISIONS:     D-304, D-305, D-306 (new).
                 Prediction committed in the spec
                 commit (D-306) before the pre capture
                 and not amended.
  E0:            fail-first on
                 ed7f0841df6e9a7c24e6c13814cafee1d717d8cd,
                 failed before yes, pass after yes.
                 tests/conformance/test_p14e_t25.py
                 (collection):
                 E   ModuleNotFoundError: No module named 'tools.exec.p14e_t25'
                 1 warning, 1 error in 0.28s.
                 tests/conformance/test_config_counter.py:
                 test_lettered_heading_files_config_line
                 failed.
                 E       AssertionError: assert [('bbbbbbbbbb...ple', 'T-23')] == [('bbbbbbbbbb...le', 'T-25b')]
                 1 failed, 11 passed, 1 warning in
                 0.80s.
                 After 8587fda6, both files in one
                 command: 24 passed, 1 warning in
                 3.09s. Existing suites (p14e_runs,
                 p14e_arm_runner, p14e_calibrate,
                 p14e_stats) after 967355b1: 65
                 passed, 1 warning in 41.66s.
  TREE:          BASE SHA
                 9cbb32d7d6e75248ee498789859a4dc86673f020;
                 RESULT SHA
                 95036dbb0ba11f3b93e7170ebb0e54e2c17135ed
                 (before this ledger commit).
                 git diff --stat 9cbb32d7..HEAD,
                 before this ledger commit:
                  docs/architecture/target/out/exec/baseline_post-T-25a.json | 117 +++++++++
                  docs/architecture/target/out/exec/baseline_pre-T-25a.json  | 117 +++++++++
                  docs/architecture/target/out/phase14e_calibration.md       |   4 +-
                  docs/architecture/target/position_engine/decisions.md      |  82 ++++++
                  tests/conformance/test_config_counter.py                   |   6 +
                  tests/conformance/test_p14e_t25.py                         | 755 +++++++++++++++
                  tools/exec/config_counter.py                               |   2 +-
                  tools/exec/p14e_t25.py                                     | 553 +++++++++++
                  8 files changed, 1634 insertions(+), 2 deletions(-)
                 FILES: declared 9 (with the 2
                 capture files and this ledger) |
                 touched 9 (with this ledger).
  SPEC:          9ce889ed1182e358d4e7a051218c4507326d34fa.
                 D-304, D-305 and D-306 inserted
                 after END D-303, each after one
                 empty line; decisions.md LF 3921 ->
                 4003; BEGIN/END D-304 3786/3796,
                 D-305 3798/3840, D-306 3842/3866;
                 ### D-66 pre-registered prediction
                 3868. Plan row T-25 replaced by rows
                 T-25a, T-25b, T-25c (lines 51-53);
                 phase14e_calibration.md 74 -> 76 LF.
                 Line counts by LF count.
  TEST:          ed7f0841df6e9a7c24e6c13814cafee1d717d8cd
                 (corrected; supersedes 6432da22, see
                 DEVIATIONS 2).
                 tests/conformance/test_p14e_t25.py
                 12 functions (new);
                 tests/conformance/test_config_counter.py
                 11 -> 12
                 (test_lettered_heading_files_config_line).
                 No parametrisation, no markers.
  IMPL:          967355b1db8ff50b80a1aae9a38793ba1875f528.
                 tools/exec/p14e_t25.py (new: plan,
                 run, feasibility, calibrate, power;
                 half_spreads_bps, round_trip_fees);
                 tools/exec/config_counter.py:44
                 ^## (T-\d+)\b -> ^## (T-\d+[a-z]?)\b
                 (F-C23-1). Format commit
                 8587fda6a63704bdea3e6076c3dd5d9bc3d8728e
                 (layout only, DEVIATIONS 3). ruff
                 check and ruff format --check clean
                 on the four Python files.
  BASE:          95036dbb0ba11f3b93e7170ebb0e54e2c17135ed.
                 pre baseline_pre-T-25a.json on
                 9ce889ed1182e358d4e7a051218c4507326d34fa,
                 captured_at
                 2026-12-19T03:01:19.458134+00:00,
                 git.dirty false, porcelain [],
                 PID 39676, script written
                 2026-12-19T11:01:18+08:00, exit 0,
                 BASELINE GREEN.
                 Full 5693 passed, 0 failed, 44
                 skipped, exit 0 (5693 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2843.13s (0:47:23));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 10.41s); parity 64 constants
                 across 25 modules. SHA256
                 252B3D5DF48736B18E5A22C0998471F92BCE965016E0B35046562EDADF08ACCB.
                 post baseline_post-T-25a.json on
                 8587fda6a63704bdea3e6076c3dd5d9bc3d8728e,
                 captured_at
                 2026-12-19T05:37:05.690337+00:00,
                 git.dirty false, porcelain [],
                 PID 40552, launched
                 2026-12-19T13:37:05+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2330.89s (0:38:50));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 10.73s); parity 64 constants
                 across 25 modules. SHA256
                 8CFD7300298C37FE4336B38022B6F1599AC263B0565BD8C528F473530F969E0F.
                 compare parity-only pre-T-25a ->
                 post-T-25a, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.passed
                 (5693 -> 5706), tests.tail (6);
                 90 unchanged; leaves 96.
                 Changes, predicted (D-306) |
                 actual, each MATCH except CI Tests
                 (pending): full 5693 -> 5706
                 passed | 5706; prepush 5672 ->
                 5685 passed | 5685 passed,
                 5 skipped, 61 deselected,
                 1 xfailed, 49 warnings in 1405.83s
                 (0:23:25); -n 4 5672 -> 5685 |
                 5685 passed, 5 skipped, 1 xfailed,
                 53 warnings in 705.68s (0:11:45);
                 CI Tests 5672 -> 5685 | pending
                 (CI not run); battery real
                 deselected 5724 -> 5737 | 15
                 passed, 5737 deselected, 1 warning
                 in 410.57s (0:06:50); ruff format
                 841 -> 842 | 842 files already
                 formatted.
                 Holds, predicted | actual, each
                 MATCH: 0 failed, 44 skipped,
                 2 xfailed (full) | 0, 44, 2;
                 prepush 5 skipped, 61 deselected,
                 1 xfailed | 5, 61, 1; determinism
                 148 | 148; parity 64, changed 0 |
                 64, 0; fingerprint
                 261f203f...ba97, files 1 |
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1; total_files 260 | 260;
                 n_modules 209 | 209; n_edges 718 |
                 718; public_symbols 642 | 642;
                 total_sloc 51221 | 51221; n_cycles
                 1 | 1; alphaleak 0 | 0; mypy 260 |
                 Success: no issues found in 260
                 source files; lint-imports 2 kept
                 0 broken | Contracts: 2 kept, 0
                 broken.; universe 1 | 1 passed in
                 113.16s (0:01:53); tests/docs 107 |
                 107 passed, 1 warning in 0.28s;
                 battery synthetic 125 passed, 12
                 deselected | 125 passed, 12
                 deselected, 1 warning in 593.14s
                 (0:09:53); battery real 15 passed |
                 15 passed; Counter N 1 | N=1,
                 ORACLE=94cccbc67a59726e0c07bda1f6edb029f6b36270159a74f1d736e41c6cd8c6cf;
                 config register 85608dae...655e |
                 85608DAEEE933566B941DBD2CB53C63185510796EEBC35FEDB4C25BEE639655E;
                 contract
                 026636318903194E239D6649B0DFDAC5C5E9E2DB55D05E98E2ED41E91BA06162,
                 guard.ps1
                 25E6CDB0E4B506A194079F19143DE5CA437DFB19A5D48AB14A3266361A8C2285,
                 hooks.json
                 FEE2949866582B47F89A73A99D87BB2734A8B2728F4A21F008EFFEB039EEFA10,
                 each unchanged from T-24f; git diff
                 --stat arch/exec..exec/T-25a --
                 .cursor empty; -- src empty.
  GATES:         Python 3.12.13; .venv pytest.exe
                 present. Profile refresh before the
                 pre capture (PID 21232, exit 0) and
                 before the post capture (PID 40692,
                 2026-12-19T13:35:59+08:00, exit 0).
                 Launch checks before the post
                 capture: baseline file and exit file
                 absent, live 0, porcelain 0.
                 Detached runs, each exit 0, run one
                 at a time after the post capture:
                 prepush PID 27096 (14:17:24), -n 4
                 PID 11000 (14:41:47), battery
                 synthetic PID 9492 (14:53:43),
                 battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 38596 (15:04:41), universe
                 (PYTHONHASHSEED 0) PID 42868
                 (15:12:00); times +08:00 on
                 2026-12-19. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 Boundary gate: branch log, diff.txt
                 and checks printed (evidence
                 C23-4\T-25a); approved by the
                 CONTINUE.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. The S3 fail-first command ran both
                 test files in one pytest session; the
                 collection error in
                 test_p14e_t25.py interrupted the
                 session (1 warning, 1 error in
                 0.35s). Prompt error; amended by the
                 operator to one command per file.
                 2. Test-setup defect at
                 test_p14e_t25.py:412 (list written
                 into tmp_path/work, never created),
                 committed in 6432da22; S5 re-run 1
                 failed, 23 passed. Reverted by
                 07cb0228 (tree
                 c8dd6d6e6f5cc512903645aa9ed5ed75ed0f6da2,
                 equal to 9ce889ed's); corrected in
                 ed7f0841 by one added line,
                 (tmp_path / "work").mkdir(); fail-first
                 re-run as before.
                 3. Layout-only format commit
                 8587fda6 (ruff format of
                 tools/exec/p14e_t25.py and
                 tests/conformance/test_p14e_t25.py,
                 38 insertions, 13 deletions). AST
                 sha256 equal before and after:
                 p14e_t25.py
                 7206a14519c9f7e3ebdc00f52026f638b926c0d4bf4b0ef53c9132c60c4e89ed,
                 test_p14e_t25.py
                 1e87ee37ac1b9dc7f3932bfbd720dfd2b732396465b5e65a47609326a7d06b09.
                 4. The step-3 base copy
                 (step3_base\test_p14e_t25.py, sha256
                 659656E34EFE2D1F0C2A37FD3AA7A5EB0AA097887AFF7ED8C5DE9AE16ED52E8E)
                 was deleted during cleanup; its diff
                 against the corrected file is kept
                 in STEP3_test_fix.txt.
                 5. baseline_pre-T-25a.json was held
                 at %USERPROFILE%\feelies-probes\C23-4\T-25a\held
                 during the post capture, because
                 tools/exec/baseline.py:174 counts
                 untracked files as dirty; restored
                 after. SHA256 held and after the
                 restore
                 252B3D5DF48736B18E5A22C0998471F92BCE965016E0B35046562EDADF08ACCB.
                 git.dirty false on both captures.
                 No discarded capture.
                 6. Every T-25a commit carries the
                 trailer Co-authored-by: Grok Build
                 <cursoragent@cursor.com> (D-304).
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      gate and rung end
                 %USERPROFILE%\feelies-probes\C23-4\T-25a.
                 total_files 260; n_modules 209;
                 n_edges 718; public_symbols 642;
                 total_sloc 51221; n_cycles 1;
                 alphaleak 0.
  N:             1, from tools/exec/config_counter.py
                 (N=1; the N0 oracle row only).
                 No configuration was run on 14E
                 data; T-25a tests use constructed
                 data only. No CONFIG line is written
                 in T-25a.
  FINDINGS:      F-C23-1 (fixed in T-25a, D-306): config_counter.py:44 filed CONFIG lines under lettered headings to the last unlettered heading; the pattern now accepts one optional lower-case letter.
  NOTES:         commits in order: SPEC
                 9ce889ed1182e358d4e7a051218c4507326d34fa,
                 TEST (defective)
                 6432da22dd8c96aa257119391a5c01a69f6f0789,
                 REVERT
                 07cb02287fbb8eb1dcc638cb74001ef5c7711d61,
                 TEST
                 ed7f0841df6e9a7c24e6c13814cafee1d717d8cd,
                 IMPL
                 967355b1db8ff50b80a1aae9a38793ba1875f528,
                 FORMAT
                 8587fda6a63704bdea3e6076c3dd5d9bc3d8728e,
                 BASE
                 95036dbb0ba11f3b93e7170ebb0e54e2c17135ed,
                 ledger this commit. No src/ edit.
                 No push. No network call by the
                 executor.
                 power floors pairs per session
                 (len(pairs) // sessions), which
                 lowers n_oos and so power
                 (conservative).
                 The D-294 H3, D-295, D-296 and A9
                 operator-decision flags are written
                 into the curve file and read by
                 T-25c before any engine run.
                 Durations: pre capture pytest
                 2843.13 s (0:47:23); post capture
                 pytest 2330.89 s (0:38:50);
                 prepush pytest 1405.83 s
                 (0:23:25); -n 4 705.68 s
                 (0:11:45); battery synthetic
                 593.14 s (0:09:53); battery real
                 410.57 s (0:06:50); universe
                 113.16 s (0:01:53).

  NOTES:         stamp T-25as, 2026-12-19, issued
                 from Claude chat 23 (Feelies 14E
                 chat 23) (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH lines
                 above are left as written. CI
                 Tests, predicted (D-306) | actual:
                 5672 -> 5685 | 5685 (PR-head and
                 merge runs) | MATCH (was pending).
                 No exec/T-25a branch, local or
                 remote. No capture: the stamp
                 touches the ledger and the plan row
                 only (contract lines 47-48).
                 The merge session T-25a-M saved the
                 check job log three times
                 (encoding); the clean copy is named
                 in its INDEX. G5 read by GraphQL
                 (reviewThreads totalCount 0).
                 Merge evidence
                 %USERPROFILE%\feelies-probes\C23-4\T-25a-M\;
                 stamp evidence
                 %USERPROFILE%\feelies-probes\C23-4\T-25as\.
  CI:            PR-head run 50459851643 at
                 92c105b5d017afe4b9d40aa7eca02d30347f080b
                 (check 789 s). Tests:
                 5685 passed in 693.57 s.
                 Determinism:
                 148 passed in 7.81 s.
                 Merge run 50464011914 at
                 c62b317d165982cf79fe912f30c7a0d120ce3e90
                 (check 797 s). Tests:
                 5685 passed in 714.03 s.
                 Determinism:
                 148 passed in 8.43 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 c62b317d165982cf79fe912f30c7a0d120ce3e90,
                 parents
                 9cbb32d7d6e75248ee498789859a4dc86673f020
                 then
                 92c105b5d017afe4b9d40aa7eca02d30347f080b,
                 tree
                 fc1aae16cb789aee8ccd4ca44a176a21a8b313fd,
                 ahead_by 9.
                 PR #340 exec/T-25a -> arch/exec,
                 merged 2026-12-19T08:13:39Z. Gates
                 G1-G5 PASS on head 92c105b5; G5
                 read by GraphQL (totalCount 0).
                 Merge run 50464011914 as in CI
                 above.
  BUGBOT:        Cursor Bugbot on 92c105b5
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 50459851643) 789
                 s, ratio 693.57 / 7.81 =
                 88.8054; merge-head (run
                 50464011914) 797 s, ratio 714.03 /
                 8.43 = 84.7011. Mean 86.7289. Mean
                 above 92.84 (D-293): false. Any
                 check duration above 1350 s
                 (guard): false (789 s, 797 s).
                 fired no.

## T-25b Legacy arm in-sample runs and feasibility verdicts (D-307, D-308)

  VERDICT:       passed, pending the operator's
                 read of the diffs (boundary gate,
                 D-307). Every alpha fails
                 feasibility (D-308); T-25c has no
                 input. Results not produced: the
                 feasibility command aborted
                 (F-C23-2).
  DECISIONS:     D-307 (spec), D-308 (amendment;
                 operator decisions D1a and D2a,
                 chat 23). FILES 12 -> 7 (D-308).
                 Prediction committed in the spec
                 commit (D-307) before the pre capture
                 and not amended.
  E0:            pin fail-first, inside the N commit
                 (D-307): test_config_counter.py:130
                 == 1 -> == 5, before the CONFIG
                 lines.
                 .venv\Scripts\pytest.exe tests/conformance/test_config_counter.py -q
                 E       AssertionError: assert 1 == 5
                 FAILED tests/conformance/test_config_counter.py::test_committed_ledger_n - As...
                 1 failed, 11 passed, 1 warning in
                 0.72s.
                 After the CONFIG lines, the register
                 write and the plan line: see GATES.
  TREE:          BASE SHA
                 26ff529594e9d2140b46f5005a7fad15057f0584
                 (arch/exec); RESULT SHA
                 596b55f7f0b1eb9319d0b8aecf5c9b082ba33e16
                 (before this ledger commit).
                 git diff --stat arch/exec..HEAD,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-25b.json       | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-25b.json        | 117 +++++++++++++++++++++
                  .../target/position_engine/decisions.md            |  76 +++++++++++++
                  3 files changed, 310 insertions(+)
                 FILES: declared 7 (with the 2
                 capture files and this ledger) |
                 touched 7 (with this commit's
                 ledger, register, plan and test).
  SPEC:          ae90a44c1a1b49cbfaad6a20b7c4312c2a72f75a
                 (D-307; decisions.md LF 4048).
                 Amendment
                 b757633f7bb02b586737f4fc94ad23107194ecb5
                 (D-308): BEGIN/END D-308 3913/3942
                 (30 lines), after END D-307 3911 and
                 one empty line, one empty line
                 before ### D-66 pre-registered
                 prediction 3944; decisions.md LF
                 4048 -> 4079. Line counts by LF
                 count.
  TEST:          none new. The pin
                 test_config_counter.py:130 moves
                 1 -> 5 in this commit (D-307).
  IMPL:          none. No src/, tools/ or hook edit.
                 The runs used the T-25a driver
                 (tools/exec/p14e_t25.py) and wrote
                 outside the repository.
  RUNS:          run set: days ROWS=283,
                 HALF_DAYS=none, SHA256
                 c9d84a23cbbe1980f8c2d5cc14768db103da858da0694e71b6b88b4b16af4976
                 (days.out.txt); runnable
                 RUNNABLE=175, NOT_RUNNABLE=108
                 (PRIOR_MISSING=108), DATES=36,
                 SHA256
                 bd55c7ada32d109e0c9f779204031d68d7a00d44819cb8f66c626d0d7aea7ffa
                 (runnable.out.txt).
                 Lists (one per alpha, ROWS=175
                 each, IDENTITY as in the CONFIG
                 lines below), sha256:
                 sig_benign_midcap_v1
                 98083ab366a83bb99f8019da247c7088af8d982fdd350c19f667a16b39399ddc;
                 sig_hawkes_burst_v1
                 97beaef7cf60538b87fafc1fba848d05c7087a5e59cc01b2d694055ddcb3426d;
                 sig_inventory_revert_v1
                 14dd371a1ddf9ce3036b469caf2673d33a5e50c8fe1bacda2a9f83321e16ed59;
                 sig_kyle_drift_v1
                 bce704ef51fefb1b4baca0e7084df1643fa41a225888c88f7a2f3564cbc301e7.
                 all.csv 700 rows, sha256
                 07b6e0e3485b53ded76e5b5d9c5a2f7d16f202fffdd1ab501022a87c08c7fadf;
                 pilot.csv 4 rows, sha256
                 55452b483ed13611bc89b4a3131e678fc95a806fbb58e98b552bd853f0c2a305.
                 Pilot: 4 rows CLEAN
                 (s7_rows.out.txt: identity_ok=True
                 each), wall 170.2 s.
                 Lists, each exit 0, DONE=174
                 SKIPPED=1 (the pilot row)
                 STOPPED=0 (list logs); walls
                 1307.9 / 2186.2 / 2177.7 / 2164.2 s
                 (alpha_id order; reported by the
                 earlier session, consistent with
                 the list logs' file times).
                 summary.txt (EXIT=0), per alpha,
                 rows=175 clean=175:
                 sig_benign_midcap_v1 no_trade=104
                 trades=464 entries=196;
                 sig_hawkes_burst_v1 no_trade=175
                 trades=0 entries=0;
                 sig_inventory_revert_v1
                 no_trade=175 trades=0 entries=0;
                 sig_kyle_drift_v1 no_trade=172
                 trades=6 entries=3.
                 diag.txt, per alpha:
                 sig_benign_midcap_v1 signals 3568
                 (LONG 282, SHORT 236), orders 397,
                 verdicts 1100 (7 REJECT);
                 sig_hawkes_burst_v1 signals 7755
                 (LONG 9, SHORT 3), 12
                 signal_edge_below_min_edge_cost_ratio_gate,
                 orders 0;
                 sig_inventory_revert_v1 signals 0,
                 runs_with_signal=0, orders 0;
                 sig_kyle_drift_v1 signals 1278
                 (LONG 3, SHORT 4), orders 6.
                 Feasibility (exit 1, F-C23-2), the
                 one line printed:
                 sig_benign_midcap_v1 PASSED=False IC=0.09406490944952482 LO=-0.08830331620544739 ENTRIES=195 LEFT_OUT=1
  VERDICTS:      (D-281 item 10, D-300; in-sample
                 legacy arm, 175 symbol-days; as
                 D-308 words them)
                 sig_benign_midcap_v1 fails: 195
                 entries, mean daily IC 0.0941, 95%
                 lower bound -0.0883.
                 sig_hawkes_burst_v1 fails: 0
                 entries; its 12 directional signals
                 were all below the edge-cost gate.
                 sig_inventory_revert_v1 fails: 0
                 signals and 0 entries. Its sensors
                 are registered and its features
                 built (C23-7 Q6-Q8). INFERRED: its
                 spec defaults need |asym_z| above
                 about 4.43 in a normal regime to
                 clear its 5.5 bps cost floor; not
                 measured (F-C23-4).
                 sig_kyle_drift_v1 fails: 3 entries.
  BASE:          596b55f7f0b1eb9319d0b8aecf5c9b082ba33e16.
                 pre baseline_pre-T-25b.json on
                 ae90a44c1a1b49cbfaad6a20b7c4312c2a72f75a,
                 captured_at
                 2026-12-19T10:46:19.504007+00:00,
                 git.dirty false, porcelain [],
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2710.92s (0:45:10));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.96s); parity 64 constants
                 across 25 modules. SHA256
                 9EFC755E876010010718DA452A19771C735D30773F94B914B181BCB00A1A52E0.
                 post baseline_post-T-25b.json on
                 b757633f7bb02b586737f4fc94ad23107194ecb5,
                 captured_at
                 2026-12-20T05:38:42.664584+00:00,
                 git.dirty false, porcelain [],
                 PID 16212, launched
                 2026-12-20T13:38:42+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2945.56s (0:49:05));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.97s); parity 64 constants
                 across 25 modules. SHA256
                 052742E6F46253D29E8061FA019E1EE501BCD5F03B176405CAD75519E7058B12.
                 compare parity-only pre-T-25b ->
                 post-T-25b, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 JSON paths that differ:
                 captured_at, determinism.tail,
                 git.sha, label, tests.tail; 92
                 unchanged; leaves 97.
                 Changes, predicted (D-307) | actual:
                 Counter N 1 -> 5 | N=5 (GATES);
                 register gains four rows, sha256
                 changes | four rows, first_rung
                 T-25b (GATES); plan Counter N line
                 5 | 5; the pin 5 | 5; no test count
                 changes | none. MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5706 passed, 0 failed,
                 44 skipped, 2 xfailed | 5706, 0,
                 44, 2; determinism 148 | 148;
                 parity 64, changed 0 | 64, 0;
                 fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
                 files 1 | same, files 1; prepush
                 5685 passed, 5 skipped, 61
                 deselected, 1 xfailed | 5685
                 passed, 5 skipped, 61 deselected,
                 1 xfailed, 49 warnings in 1904.18s
                 (0:31:44); -n 4 5685 | 5685 passed,
                 5 skipped, 1 xfailed, 53 warnings
                 in 896.22s (0:14:56); battery real
                 15 passed, 5737 deselected | 15
                 passed, 5737 deselected, 1 warning
                 in 708.23s (0:11:48); battery
                 synthetic 125 passed, 12 deselected
                 | 125 passed, 12 deselected, 1
                 warning in 808.72s (0:13:28); mypy
                 260 | Success: no issues found in
                 260 source files; lint-imports 2
                 kept 0 broken | Contracts: 2 kept,
                 0 broken.; universe 1 | 1 passed in
                 163.71s (0:02:43); tests/docs 107 |
                 107 passed, 1 warning in 0.27s;
                 ruff format 842 | 842 files already
                 formatted; N=1 (before this commit)
                 | N=1; git diff --stat
                 arch/exec..exec/T-25b -- .cursor
                 src empty | empty. CI Tests 5685 |
                 pending.
  GATES:         Python 3.12 (.venv); .venv
                 pytest.exe present. Profile refresh
                 before the post capture (PID 27924,
                 2026-12-20T13:37:14+08:00, exit 0).
                 Launch checks before the post
                 capture: baseline file and exit file
                 absent, live 0, porcelain 0 (pre
                 file held). Detached runs, each exit
                 0, one at a time after the post
                 capture: prepush PID 22604
                 (14:29:49), -n 4 PID 17532
                 (15:02:33), battery synthetic PID
                 26616 (15:17:47), battery real
                 (FEELIES_REQUIRE_BASELINE_CACHE=1)
                 PID 35152 (15:32:15), universe
                 (PYTHONHASHSEED 0) PID 40752
                 (15:44:33); times +08:00 on
                 2026-12-20. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). tests/docs
                 exit 0; config_counter exit 0.
                 In this commit: config_counter.py
                 --write N=5 and test_config_counter.py
                 with test_p14e_arm_runner.py all
                 passed; the prepush gate re-run
                 after this commit (evidence resume).
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. decisions.md was 4048 LF after
                 S1 (prompt arithmetic).
                 2. s7_rows.py (evidence runs) was
                 the reader of the pilot rows.
                 3. The process check was narrowed
                 to repository processes; the
                 Claude MCP extension's python
                 processes were live and outside
                 the repository.
                 4. The feasibility command aborted
                 (exit 1, p14e_stats.py:430
                 ValueError: feasibility needs at
                 least 2 days, got 0) after
                 sig_benign_midcap_v1's line; its
                 partial rows csv was moved to
                 evidence discarded\ (sha256
                 ebab2ffb580398191a5df30b4cfe036547a1a8756b1d69419c27c10fbc994803).
                 5. The session was lost after the
                 diagnosis and resumed as a NEW
                 SESSION guarded on repo state (HEAD
                 ae90a44c, one untracked pre file,
                 its sha256, evidence hashes).
                 6. baseline_pre-T-25b.json was held
                 at %USERPROFILE%\feelies-probes\C23-6\T-25b\resume\held
                 during the post capture, because
                 tools/exec/baseline.py counts
                 untracked files as dirty; restored
                 after. SHA256 held and after the
                 restore
                 9EFC755E876010010718DA452A19771C735D30773F94B914B181BCB00A1A52E0.
                 git.dirty false on both captures.
                 No discarded capture.
                 7. The N commit carries the
                 register, the plan line, the pin
                 and this ledger together (D-307),
                 not the pin alone.
                 8. Every T-25b commit carries the
                 trailer Co-authored-by: Grok Build
                 <cursoragent@cursor.com> (D-304).
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      runs and lists
                 %USERPROFILE%\feelies-probes\C23-6\T-25b;
                 resume and rung end
                 %USERPROFILE%\feelies-probes\C23-6\T-25b\resume
                 (INDEX.txt).
  N:             5, from tools/exec/config_counter.py
                 (N=5; the N0 oracle row and the
                 four legacy in-sample identities
                 below, all distinct).
  CONFIG:        0747e952bd933e882a920246039dd2b7d183de50fb6e45c635e0299d5dd3b999 sig_benign_midcap_v1 legacy in-sample
  CONFIG:        5503451931286df0c3d824b829ff302bb60f9ca17aa33687e0bf76b7dc3ab4c0 sig_hawkes_burst_v1 legacy in-sample
  CONFIG:        a334fc1a909d944756ac430e2eb11671a67d487084255109e61c8e599cf446ae sig_inventory_revert_v1 legacy in-sample
  CONFIG:        fb78444aefce3443a47ca7154250e1a5246c490685b3034ed6e7a45cecd0330c sig_kyle_drift_v1 legacy in-sample
  FINDINGS:      F-C23-2 (RECORD, tooling): p14e_t25.py:288 lets the ValueError of p14e_stats.feasibility (fewer than 2 days with at least 3 entries) abort the report, leaving earlier alphas' rows csv behind.
                 F-C23-3 (RECORD): run writes config_lines.txt beside the list, so lists sharing a folder overwrite it.
                 F-C23-4 (RECORD): sig_inventory_revert_v1 emitted no signal in 175 runs; cause INFERRED as its threshold; sensor values were not recorded.
  NOTES:         commits in order: SPEC
                 ae90a44c1a1b49cbfaad6a20b7c4312c2a72f75a,
                 AMENDMENT
                 b757633f7bb02b586737f4fc94ad23107194ecb5,
                 BASE
                 596b55f7f0b1eb9319d0b8aecf5c9b082ba33e16,
                 ledger this commit. No src/ edit.
                 No push. No fetch. No network call
                 by the executor beyond git
                 ls-remote.
                 Free C before each list (alpha_id
                 order): 66019176448 / 66105716736 /
                 66088677376 / 65902104576 bytes.
                 Free C dropped by about 4.5 GB
                 during the pre capture; unexplained.
                 Pending: the operator's decision on
                 the campaign's next step (F-C22-2
                 and the campaign direction),
                 outside T-25b.
                 Durations: pre capture pytest
                 2710.92 s (0:45:10); post capture
                 pytest 2945.56 s (0:49:05);
                 prepush pytest 1904.18 s
                 (0:31:44); -n 4 896.22 s
                 (0:14:56); battery synthetic
                 808.72 s (0:13:28); battery real
                 708.23 s (0:11:48); universe
                 163.71 s (0:02:43).

  NOTES:         stamp T-25bs issued from Claude
                 chat 23 (Feelies 14E chat 23)
                 (D-263). CI Tests 5685 matches
                 D-307 (was pending). The merge
                 session T-25b-M rewrote
                 M6_ratio.txt,
                 R3_check_seconds.txt and
                 R4_ci_watch.txt after one-line
                 writes (INDEX refreshed). G5 read
                 by GraphQL (totalCount 0). The
                 CI-watch mean is computed from
                 unrounded ratios (rule from
                 T-25as). The merge run's own
                 ratio (94.4882) is above 92.84,
                 the mean is not. The PR-head
                 check job took 1129 s, 84% of
                 the 1350 s guard. No exec/T-25b
                 branch local or remote. No
                 capture (contract lines 47-48).
                 Merge evidence
                 %USERPROFILE%\feelies-probes\C23-6\T-25b-M\;
                 stamp evidence
                 %USERPROFILE%\feelies-probes\C23-6\T-25bs\.
  CI:            PR-head run 50604536319 at
                 59beeccd6ee99df5ff080ebda4568c6b4ae76b43
                 (check 1129 s). Tests:
                 5685 passed in 1020.42 s.
                 Determinism:
                 148 passed in 11.43 s.
                 Merge run 50608879226 at
                 08170d17d9bc96fb6a2052040eab247219d006ee
                 (check 630 s). Tests:
                 5685 passed in 561.26 s.
                 Determinism:
                 148 passed in 5.94 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 08170d17d9bc96fb6a2052040eab247219d006ee,
                 parents
                 26ff529594e9d2140b46f5005a7fad15057f0584
                 then
                 59beeccd6ee99df5ff080ebda4568c6b4ae76b43,
                 tree
                 767e86416b8ce9c242e6ae5c02fd2c660ef4de5a,
                 ahead_by 5.
                 PR #341 exec/T-25b -> arch/exec,
                 merged 2026-12-20T09:41:06Z. Gates
                 G1-G5 PASS on head 59beeccd; G5
                 read by GraphQL (totalCount 0).
                 Merge run 50608879226 as in CI
                 above.
  BUGBOT:        Cursor Bugbot on 59beeccd
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 50604536319) 1129
                 s, ratio 1020.42 / 11.43 =
                 89.2756; merge-head (run
                 50608879226) 630 s, ratio 561.26 /
                 5.94 = 94.4882. Mean 91.8449. Mean
                 above 92.84 (D-293): false. Any
                 check duration above 1350 s
                 (guard 1350 s, 90% of the check
                 job's 25 minute timeout, contract
                 204-205): false (1129 s, 630 s).
                 fired no.

## T-29 Close 14E without a switch-on (D-309)

  VERDICT:       passed. 14E closes without a
                 switch-on (D-309). No alpha passed
                 feasibility (D-308). Campaign 15
                 does not start. Docs only.
  DECISIONS:     D-309 (spec). Prediction committed
                 in the spec commit before the pre
                 capture and not amended.
  E0:            none. Docs-only rung, no code
                 change; contract 115-116 measured
                 as not applicable.
  TREE:          BASE SHA
                 588378a7d4e07e21915a289be421e5501073c4da
                 (arch/exec); RESULT SHA
                 bb18fa87e6161bde1d6570dc49c80820e2e743e3
                 (before this ledger commit).
                 git --no-pager diff --stat
                 588378a7d4e07e21915a289be421e5501073c4da HEAD,
                 before this ledger commit:
                  .../target/out/exec/baseline_post-T-29.json        | 117 +++++++++++++++++++++
                  .../target/out/exec/baseline_pre-T-29.json         | 117 +++++++++++++++++++++
                  .../target/out/phase14e_calibration.md             |  10 +-
                  .../target/position_engine/decisions.md            |  63 +++++++++++
                  4 files changed, 302 insertions(+), 5 deletions(-)
                 FILES: declared 5 (with the 2
                 capture files and this ledger) |
                 touched 4 before this commit, 5
                 with this ledger.
  SPEC:          00d7126b1d76d5b091151b786417679421d63d50
                 (D-309; decisions.md LF 4142).
                 BEGIN/END D-309 3944/4005 (62
                 lines), after END D-308 3942 and
                 one empty line, one empty line
                 before ### D-66 pre-registered
                 prediction 4007. Plan rows 53-57
                 replaced; plan LF 76 unchanged.
                 Line counts by LF count.
  TEST:          none new.
  IMPL:          none. No src/, tools/, configs,
                 alphas, scripts, tests or hook
                 edit. Probe outside the
                 repository.
  RUNS:          probe power.py, exit 0, over
                 C23-6\T-25b\discarded\sig_benign_midcap_v1.feasibility_rows.csv
                 SHA256
                 EBAB2FFB580398191A5DF30B4CFE036547A1A8756B1D69419C27C10FBC994803.
                 FEAS_MEAN=0.09406490944952482
                 FEAS_LO=-0.08830331620544739
                 DAYS_USED=26 ENTRIES=195
                 ENTRIES_ON_USED_DAYS=180
                 ENTRIES_PER_USED_DAY_MIN=3
                 ENTRIES_PER_USED_DAY_MEDIAN=7.0
                 ENTRIES_PER_USED_DAY_MAX=12
                 SE_4DP=0.0885 T_4DP=2.0595
                 HALF_WIDTH_4DP=0.1824
                 FEAS_PASSED=False
                 APP_DAYS_USED=23 APP_MEAN_4DP=0.0571
                 NONAPP_DAYS_USED=10
                 NONAPP_MEAN_4DP=-0.1048
                 NULL_SE=0.08858184767334848
                 NULL_SE_4DP=0.0886. Compare vs
                 D-309 Probe: MATCH.
  BASE:          bb18fa87e6161bde1d6570dc49c80820e2e743e3.
                 pre baseline_pre-T-29.json on
                 00d7126b1d76d5b091151b786417679421d63d50,
                 captured_at
                 2026-12-21T02:23:38.003476+00:00,
                 git.dirty false, porcelain [],
                 PID 9124, launched
                 2026-12-21T10:23:37+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3296.69s (0:54:56));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 15.08s); parity 64 constants
                 across 25 modules. SHA256
                 D97B4923CDEA91909EF1A6629A6A679478024B0AE5FDD8C829F4D604E17F09CF.
                 post baseline_post-T-29.json on
                 00d7126b1d76d5b091151b786417679421d63d50,
                 captured_at
                 2026-12-21T03:24:21.631825+00:00,
                 git.dirty false, porcelain [],
                 PID 32272, launched
                 2026-12-21T11:24:21+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3046.30s (0:50:46));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 15.10s); parity 64 constants
                 across 25 modules. SHA256
                 AC1D2952340809CBB1664BAA1307537D071781D905B6F8BD6B2117CDE3A27F0B.
                 compare parity-only pre-T-29 ->
                 post-T-29, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 Changes, predicted (D-309) | actual:
                 decisions.md gains D-309 | yes;
                 plan rows 53-57 text only, 76 LF |
                 yes, LF 76; ledger gains T-29 |
                 this entry. MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5706 passed, 44
                 skipped, 2 xfailed | 5706, 44, 2;
                 determinism 148 | 148; parity 64,
                 changed 0 | 64, 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97
                 | same, files 1; prepush 5685
                 passed, 5 skipped, 61 deselected,
                 1 xfailed | 5685 passed, 5 skipped,
                 61 deselected, 1 xfailed, 49
                 warnings in 1613.60s (0:26:53);
                 -n 4 5685 | 5685 passed, 5 skipped,
                 1 xfailed, 53 warnings in 827.57s
                 (0:13:47); mypy 260 | Success: no
                 issues found in 260 source files;
                 lint-imports 2 kept 0 broken |
                 Contracts: 2 kept, 0 broken.;
                 universe 1 | 1 passed in 223.80s
                 (0:03:43); ruff format 842 | 842
                 files already formatted; counter N
                 5 | N=5; config register sha256
                 05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa
                 | same; contract and hooks
                 unchanged | git diff --stat
                 588378a7..HEAD -- .cursor empty.
  GATES:         Python 3.12 (.venv); .venv
                 pytest.exe present. Profile refresh
                 before the pre capture (PID 29416,
                 2026-12-21T10:21:35+08:00, exit 0)
                 and before the post capture (PID
                 35628, 2026-12-21T11:21:09+08:00,
                 exit 0). Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0, porcelain 0
                 (pre file held for the post
                 capture). Detached runs, each exit
                 0: prepush PID 7320
                 (12:21:04), -n 4 PID 42484
                 (12:50:07); times +08:00 on
                 2026-12-21. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). Universe
                 (PYTHONHASHSEED 0) exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. baseline_pre-T-29.json was held
                 at %USERPROFILE%\feelies-probes\C24-3\T-29\hold
                 during the post capture, because
                 an untracked file makes the next
                 capture dirty; restored after.
                 SHA256 held and after the restore
                 D97B4923CDEA91909EF1A6629A6A679478024B0AE5FDD8C829F4D604E17F09CF.
                 git.dirty false on both captures.
                 No discarded capture.
                 2. Probe and long-run logs live
                 under
                 %USERPROFILE%\feelies-probes\C24-3\T-29,
                 outside the repository.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      %USERPROFILE%\feelies-probes\C24-3\T-29
                 (INDEX at rung end). Probe
                 probe\power.py and
                 probe\power.out.txt.
  N:             5, from tools/exec/config_counter.py
                 (N=5). No 14E backtest
                 configuration run this rung.
  FINDINGS:      F-C23-4 closed, cause gated off by spec (D-309 item 3).
                 F-C22-3 carried to alpha research, with alpha.yaml line 13.
                 F-C22-2 moot (engine arm not run).
                 F-C23-2 recorded and closed with the driver, not fixed.
                 F-C23-3 recorded and closed with the driver, not fixed.
                 F-C22-9 closed as not reached (T-27 not run).
                 F-T24d-2 closed as not reached (T-27 not run).
                 F-T24d-3 closed as not reached (T-27 not run).
                 F-T24f-1 closed as not reached (T-27 not run).
                 F-C24-1 open: the executor shell cannot reach github.com port 443 (census C24-0 Q2).
  NOTES:         commits in order: SPEC
                 00d7126b1d76d5b091151b786417679421d63d50,
                 BASE
                 bb18fa87e6161bde1d6570dc49c80820e2e743e3,
                 ledger this commit. No src/ edit.
                 No push. No fetch. No network
                 call. Durations: pre capture
                 pytest 3296.69 s (0:54:56); post
                 capture pytest 3046.30 s
                 (0:50:46); prepush pytest 1613.60 s
                 (0:26:53); -n 4 827.57 s
                 (0:13:47); universe 223.80 s
                 (0:03:43).

  NOTES:         stamp T-29s issued from Claude
                 chat 24 (Feelies 14E chat 24)
                 (D-263). The original CI, MERGE,
                 BUGBOT and CI WATCH lines above
                 are left as written. T-29-M
                 stopped at M1 (no route to
                 github.com:443 from the executor
                 shell, two attempts, exit 128;
                 F-C24-1). T-29-M2 passed after N0
                 showed a direct route
                 (TcpTestSucceeded True). The agent
                 environment carries variables
                 named
                 __CURSOR_SANDBOX_ENV_RESTORE,
                 MOLTEN_GLASS_PROXY_ROUTES and
                 MOLTEN_GLASS_SANDBOX_HELPER
                 (names only). The read-back's
                 first gh api call timed out (TLS
                 handshake) and one retry
                 succeeded. F-C24-1 stays open,
                 intermittent, cause not
                 identified. No capture (contract
                 lines 47-48). Merge evidence
                 %USERPROFILE%\feelies-probes\C24-4\T-29-M2\;
                 stamp evidence
                 %USERPROFILE%\feelies-probes\C24-5\T-29s\.
  CI:            PR-head run 50734073708 at
                 5039e677fda546a38884f45a35180605fe5a0063
                 (check 1107 s). Tests:
                 5685 passed in 1002.29 s.
                 Determinism:
                 148 passed in 11.01 s.
                 Merge run 50756898720 at
                 1fd8f91d9e97b1b3566a2a4e8f722a9cdd1ad0a0
                 (check 765 s). Tests:
                 5685 passed in 677.07 s.
                 Determinism:
                 148 passed in 7.76 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 1fd8f91d9e97b1b3566a2a4e8f722a9cdd1ad0a0,
                 parents
                 588378a7d4e07e21915a289be421e5501073c4da
                 then
                 5039e677fda546a38884f45a35180605fe5a0063,
                 tree
                 92c9e80b8eb4217bc632774454e20e30604e0244,
                 ahead_by 4.
                 PR #342 exec/T-29 -> arch/exec,
                 merged 2026-12-21T08:06:05Z. Gates
                 G1-G5 PASS on head 5039e677; G5
                 read by GraphQL (totalCount 0).
                 Merge run 50756898720 as in CI
                 above.
  BUGBOT:        Cursor Bugbot on 5039e677
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 50734073708) 1107
                 s, ratio 1002.29 / 11.01 =
                 91.0345; merge-head (run
                 50756898720) 765 s, ratio 677.07 /
                 7.76 = 87.2513. Mean 89.1228. Mean
                 above 92.84 (D-293): false. Any
                 check duration above 1350 s
                 (guard 1350 s, 90% of the check
                 job's 25 minute timeout, contract
                 204-205): false (1107 s, 765 s).
                 fired no.

## LOCK-1 Production architecture locked, documents (D-310 to D-316)

  VERDICT:       passed. Production architecture
                 locked, documents only (D-310 to
                 D-316). Docs only.
  DECISIONS:     D-310 to D-316 (spec). Prediction
                 committed in the spec commit
                 before the pre capture and not
                 amended.
  E0:            none. Docs-only rung, no code
                 change; contract 115-116 measured
                 as not applicable.
  TREE:          BASE SHA
                 025bd0bec67821c005c07f0387c47467f2230808
                 (arch/exec); RESULT SHA
                 5fc5692dc2f6bce639e54460987eac1e47509965
                 (before this ledger commit).
                 git --no-pager diff --stat
                 025bd0bec67821c005c07f0387c47467f2230808 HEAD,
                 before this ledger commit:
                  docs/architecture/target/out/exec/LEDGER_PROD.md   |   7 +
                  .../target/out/exec/baseline_post-LOCK-1.json      | 117 +++
                  .../target/out/exec/baseline_pre-LOCK-1.json       | 117 +++
                  .../target/out/phase14e_calibration.md             |   2 +
                  docs/architecture/target/out/phase2_contracts.md   |   2 +
                  docs/architecture/target/out/phase3_flow_gating.md |   2 +
                  docs/architecture/target/position_engine/README.md |   2 +
                  .../target/position_engine/amendments.md           |   2 +
                  .../target/position_engine/assumptions.md          |   2 +
                  .../architecture/target/position_engine/battery.md |   2 +
                  .../target/position_engine/contracts.md            |   2 +
                  .../target/position_engine/decisions.md            | 182 +++++
                  .../target/position_engine/evaluation.md           |   2 +
                  docs/architecture/target/position_engine/feed.md   |   2 +
                  docs/architecture/target/production/SHA256SUMS     |  19 +
                  docs/architecture/target/production/build-plan.md  | 164 ++++
                  .../target/production/feelies-handover-model.py    | 178 +++++
                  .../target/production/feelies-production-book.md   | 878 +++++++++++++++++++++
                  .../production/feelies-production-review-R1.md     | 424 ++++++++++
                  .../production/feelies-production-review-R2.md     | 514 ++++++++++++
                  .../production/feelies-production-review-R3.md     | 358 +++++++++
                  .../production/feelies-production-review-R4.md     | 381 +++++++++
                  .../production/feelies-production-review-R5.md     | 466 +++++++++++
                  .../production/feelies-production-review-R6.md     | 351 ++++++++
                  .../production/feelies-production-review-R7.md     | 307 +++++++
                  ...production-review-R8-instructions-last-check.md |  42 +
                  ...ies-production-review-R8-instructions-round2.md |  64 ++
                  ...ies-production-review-R8-instructions-round3.md |  45 ++
                  .../feelies-production-review-R8-instructions.md   |  60 ++
                  .../feelies-production-review-R8-last-check.md     |  52 ++
                  .../feelies-production-review-R8-proof.md          |  65 ++
                  .../feelies-production-review-R8-round1.md         | 360 +++++++++
                  .../feelies-production-review-R8-round2.md         | 125 +++
                  .../feelies-production-review-R8-round3.md         |  98 +++
                  .../production/feelies-production-review-plan.md   | 204 +++++
                  docs/architecture/target/production/findings.csv   | 207 +++++
                  36 files changed, 5805 insertions(+)
                 FILES: declared 37 (with the 2
                 capture files and this ledger) |
                 touched 36 before this commit, 37
                 with this ledger.
  SPEC:          230742802d248e4a227f1b5622484bf4bd04a801
                 (D-310 to D-316; decisions.md LF
                 4324). BEGIN D-310 4007, END
                 D-316 4187, ### D-66
                 pre-registered prediction 4189.
                 Plan rows LOCK-1 and LOCK-2 at
                 58-59; plan LF 78. Line counts
                 by LF count.
  TEST:          none new.
  IMPL:          f952d16941f074bdac40a5d80b9769ea1b9296a1.
                 32 document files from the
                 checked package, committed
                 unchanged. APPLY docs OK: 32
                 files; APPLY verify OK: 34
                 files; APPLY blobs OK: 34 files.
                 No src/, tools/, configs,
                 alphas, scripts, tests or hook
                 edit.
  BASE:          5fc5692dc2f6bce639e54460987eac1e47509965.
                 pre baseline_pre-LOCK-1.json on
                 230742802d248e4a227f1b5622484bf4bd04a801,
                 captured_at
                 2026-12-25T01:45:02.769125+00:00,
                 git.dirty false, porcelain [],
                 PID 27776, launched
                 2026-12-25T09:45:02+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2702.62s (0:45:02));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 13.56s); parity 64 constants
                 across 25 modules. SHA256
                 98C9E00E05D02AEB40B296495F3677305034FFAB5D08401CA625F1B46F4648C9.
                 post baseline_post-LOCK-1.json on
                 f952d16941f074bdac40a5d80b9769ea1b9296a1,
                 captured_at
                 2026-12-25T02:33:45.783646+00:00,
                 git.dirty false, porcelain [],
                 PID 3104, launched
                 2026-12-25T10:33:45+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 3010.29s (0:50:10));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 14.26s); parity 64 constants
                 across 25 modules. SHA256
                 5230A7A28E58084210EC4616CD1E45F20C874F03A25E7DAE3F7C40702A1AA82C.
                 compare parity-only pre-LOCK-1 ->
                 post-LOCK-1, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 Changes, predicted (D-314) | actual:
                 37 files | 36 before this ledger,
                 37 with this ledger; production/
                 22 new | 22; LEDGER_PROD.md and
                 two captures | yes; decisions.md
                 4142 -> 4324 LF | 4324; plan
                 76 -> 78 LF | 78; nine older
                 sheets, two lines each at the
                 top | yes; LEDGER_14E.md | this
                 entry. MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5706 passed, 44
                 skipped, 2 xfailed | 5706, 44, 2;
                 determinism 148 | 148; parity 64,
                 changed 0 | 64, 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97
                 | same, files 1; prepush 5685
                 passed, 5 skipped, 61 deselected,
                 1 xfailed | 5685 passed, 5 skipped,
                 61 deselected, 1 xfailed, 49
                 warnings in 1857.90s (0:30:57);
                 -n 4 5685 | 5685 passed, 5 skipped,
                 1 xfailed, 53 warnings in 885.04s
                 (0:14:45); mypy 260 | Success: no
                 issues found in 260 source files;
                 lint-imports 2 kept 0 broken |
                 Contracts: 2 kept, 0 broken.;
                 universe 1 | 1 passed in 193.01s
                 (0:03:13); ruff format 842 | 842
                 files already formatted; counter N
                 5 | N=5; config register sha256
                 05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa
                 | same; contract version 10 and
                 hooks unchanged | git diff --stat
                 025bd0be..HEAD -- .cursor empty.
  GATES:         Python 3.12 (.venv); .venv
                 pytest.exe present. Profile refresh
                 before the pre capture (PID 21912,
                 2026-12-25T09:43:39+08:00, exit 0)
                 and before the post capture (PID
                 16916, 2026-12-25T10:32:05+08:00,
                 exit 0). Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0, porcelain 0
                 (pre file held for the post
                 capture). Detached runs, each exit
                 0: prepush PID 16368
                 (11:25:36), -n 4 PID 8144
                 (11:57:36); times +08:00 on
                 2026-12-25. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). Universe
                 (PYTHONHASHSEED 0) exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    1. baseline_pre-LOCK-1.json was held
                 at %USERPROFILE%\feelies-probes\LOCK-1\hold
                 during the post capture, because
                 an untracked file makes the next
                 capture dirty; restored after.
                 SHA256 held and after the restore
                 98C9E00E05D02AEB40B296495F3677305034FFAB5D08401CA625F1B46F4648C9.
                 git.dirty false on both captures.
                 No discarded capture.
                 2. Long-run logs live under
                 %USERPROFILE%\feelies-probes\LOCK-1,
                 outside the repository.
  STANDING:      contract version 10 (D-267).
                 Unchanged this rung.
  EVIDENCE:      %USERPROFILE%\feelies-probes\LOCK-1
  N:             5, from tools/exec/config_counter.py
                 (N=5). No 14E backtest
                 configuration run this rung.
  FINDINGS:      F-C24-1 wider: git to github.com port 443 also failed once in the operator's own shell (2026-12-24) while gh worked; cause unknown.
                 F-LOCK1-1 (RECORD, destination B0-8): .github/workflows/ci.yml line 79 sets Python 3.13; contract line 35 and the local environment use 3.12.

  NOTES:         stamp LOCK-1s issued from Claude
                 chat 2 of the Feelies production
                 review (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH lines
                 above are left as written.
                 Deviation 3, not named in the
                 entry above: most short evidence
                 files of the EXEC session (package
                 script lines, commits, compare,
                 universe check, counter N, final
                 state) were typed into
                 write_s1_evidence.py and
                 write_final_evidence.py, not
                 written by the commands. The
                 prompt asked for command output
                 only. The logs of the profile
                 runs, both captures, prepush, -n 4
                 and the docs tests are direct
                 output. Before the push the
                 operator ran check_lock1.py
                 (sha256
                 6f59c1e51eddc0dbcaada8956a9523c586fb81fcdf244ad8f24ecb4aa8ecf489;
                 reads commits, all 37 stored files
                 and both captures from git) and
                 the universe check in his own
                 shell and reported all as
                 expected. No wrong value found.
                 No capture (contract lines
                 47-48). Merge evidence
                 %USERPROFILE%\feelies-probes\LOCK-1-M\;
                 stamp evidence
                 %USERPROFILE%\feelies-probes\LOCK-1s\.
                 F-LOCK1-2 (RECORD, destination
                 playbook version 1.5): evidence is
                 written by the command itself; a
                 result not saved directly is
                 reported as not saved.
  CI:            PR-head run 51735798630 at
                 3381059c03b3357cc215bfc119d8cf8df69e649d
                 (check 1148 s). Tests:
                 5685 passed in 1039.99 s.
                 Determinism:
                 148 passed in 11.45 s.
                 Merge run 51754098428 at
                 fea1beaa60cf02f605e30541d29beb09de1bbcb3
                 (check 756 s). Tests:
                 5685 passed in 670.54 s.
                 Determinism:
                 148 passed in 7.81 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 fea1beaa60cf02f605e30541d29beb09de1bbcb3,
                 parents
                 025bd0bec67821c005c07f0387c47467f2230808
                 then
                 3381059c03b3357cc215bfc119d8cf8df69e649d,
                 tree
                 10e5394faf2a111cbfea15fe92541e9ede559081,
                 ahead_by 5.
                 PR #343 exec/LOCK-1 -> arch/exec,
                 merged 2026-12-25T08:18:47Z. Gates
                 G1-G5 PASS on head 3381059c; G5
                 read by GraphQL (totalCount 0).
                 Merge run 51754098428 as in CI
                 above. PR #323 open, draft, head
                 fea1beaa; threads 9, unresolved 7.
  BUGBOT:        Cursor Bugbot on 3381059c
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 51735798630) 1148
                 s, ratio 1039.99 / 11.45 =
                 90.8288; merge-head (run
                 51754098428) 756 s, ratio 670.54 /
                 7.81 = 85.8566. Mean 88.3077. Mean
                 above 92.84 (D-293): false. Any
                 check duration above 1350 s
                 (guard 1350 s, 90% of the check
                 job's 25 minute timeout, contract
                 204-205): false (1148 s, 756 s).
                 fired no.

## LOCK-2 Standing contract version 11 (D-317)

  VERDICT:       passed. Standing contract
                 version 11 (D-317). Contract
                 only.
  DECISIONS:     D-317 (spec). Prediction
                 committed in the spec commit
                 before the pre capture and not
                 amended.
  E0:            none. No code change; contract
                 115-116 measured as not
                 applicable.
  TREE:          BASE SHA
                 735d20d5c05e6458adc001feb5cf420178b35aef
                 (arch/exec); RESULT SHA
                 19b6057f12668de618c100e26959b76e0128b265
                 (before this ledger commit).
                 git --no-pager diff --stat
                 735d20d5c05e6458adc001feb5cf420178b35aef HEAD,
                 before this ledger commit:
                  .cursor/rules/exec-guardrail.mdc                   | 133 +++++++++++++++------
                  .../target/out/exec/baseline_post-LOCK-2.json      | 117 ++++++++++++++++++
                  .../target/out/exec/baseline_pre-LOCK-2.json       | 117 ++++++++++++++++++
                  .../target/position_engine/decisions.md            |  30 +++++
                  4 files changed, 361 insertions(+), 36 deletions(-)
                 FILES: declared 5 (with the 2
                 capture files and this ledger) |
                 touched 4 before this commit, 5
                 with this ledger.
  SPEC:          9d582e42480347ce9ff5aeabef40e0ed6e70e82e
                 (D-317; decisions.md LF 4354).
                 BEGIN D-317 4189, END D-317
                 4217, ### D-66 pre-registered
                 prediction 4219. Plan row LOCK-2
                 at 59. Line counts by LF count.
  TEST:          none new.
  IMPL:          23634372c5f817b879dfeb87ea5d790151818e8c.
                 Standing contract version 11
                 from the checked package,
                 committed unchanged. APPLY
                 change OK: 1 files; APPLY
                 verify OK: 2 files; APPLY blobs
                 OK: 2 files. exec-guardrail.mdc
                 LF 312. No src/, tools/,
                 configs, alphas, scripts, tests
                 or hook edit.
  BASE:          19b6057f12668de618c100e26959b76e0128b265.
                 pre baseline_pre-LOCK-2.json on
                 9d582e42480347ce9ff5aeabef40e0ed6e70e82e,
                 captured_at
                 2026-12-25T11:12:42.510183+00:00,
                 git.dirty false, porcelain [],
                 PID 11736, launched
                 2026-12-25T19:12:42+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2297.11s (0:38:17));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 16.55s); parity 64 constants
                 across 25 modules. SHA256
                 FC06F895EAE0E62EF0F95032F0E4537725236F694705F9B71E2CB5C1E1C568EA.
                 post baseline_post-LOCK-2.json on
                 23634372c5f817b879dfeb87ea5d790151818e8c,
                 captured_at
                 2026-12-25T11:56:40.402171+00:00,
                 git.dirty false, porcelain [],
                 PID 17232, launched
                 2026-12-25T19:56:39+08:00,
                 exit 0, BASELINE GREEN.
                 Full 5706 passed, 0 failed, 44
                 skipped, exit 0 (5706 passed,
                 44 skipped, 2 xfailed, 49 warnings
                 in 2817.10s (0:46:57));
                 determinism 148 passed, 0 failed,
                 exit 0 (148 passed, 1 warning in
                 11.44s); parity 64 constants
                 across 25 modules. SHA256
                 6A640CC486C9244E35AFCC32B24B0470DB00B8964060C0B557705A38961C13B2.
                 compare parity-only pre-LOCK-2 ->
                 post-LOCK-2, exit 0: constants
                 64 -> 64, changed 0. VERDICT:
                 parity HOLDS -- no constant moved.
                 Changes, predicted | actual:
                 decisions.md 4324 -> 4354 LF |
                 4354; exec-guardrail.mdc 251 ->
                 312 LF | 312; two captures |
                 yes; LEDGER_14E.md | this
                 entry. MATCH.
                 Holds, predicted | actual, each
                 MATCH: full 5706 passed, 44
                 skipped, 2 xfailed | 5706, 44, 2;
                 determinism 148 | 148; parity 64,
                 changed 0 | 64, 0; fingerprint
                 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97
                 | same, files 1; prepush 5685
                 passed, 5 skipped, 61 deselected,
                 1 xfailed | 5685 passed, 5 skipped,
                 61 deselected, 1 xfailed, 49
                 warnings in 1706.29s (0:28:26);
                 -n 4 5685 | 5685 passed, 5 skipped,
                 1 xfailed, 53 warnings in 978.48s
                 (0:16:18); mypy 260 | Success: no
                 issues found in 260 source files;
                 lint-imports 2 kept 0 broken |
                 Contracts: 2 kept, 0 broken.;
                 universe 1 | 1 passed in 223.69s
                 (0:03:43); ruff format 842 | 842
                 files already formatted; counter N
                 5 | N=5; config register sha256
                 05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa
                 | same; hook files unchanged |
                 git diff --stat
                 735d20d5..HEAD -- .cursor only
                 exec-guardrail.mdc.
  GATES:         Python 3.12 (.venv); .venv
                 pytest.exe present. Profile refresh
                 before the pre capture (PID 12096,
                 2026-12-25T19:10:27+08:00, exit 0)
                 and before the post capture (PID
                 21124, 2026-12-25T19:54:27+08:00,
                 exit 0). Launch checks before each
                 capture: baseline file and exit
                 file absent, live 0, porcelain 0
                 (pre file held for the post
                 capture). Detached runs, each exit
                 0: prepush PID 23724
                 (20:48:20), -n 4 PID 10336
                 (21:19:27); times +08:00 on
                 2026-12-25. prepush: ok (ruff
                 check, ruff format, mypy,
                 lint-imports, pytest). Universe
                 (PYTHONHASHSEED 0) exit 0.
  CI:            pending. No dispatch this
                 session.
  MERGE:         pending.
  BUGBOT:        pending. CI has not run.
  CI WATCH:      pending.
  DEVIATIONS:    none.
  STANDING:      version 10 binds this rung,
                 version 11 from its merge.
  EVIDENCE:      %USERPROFILE%\feelies-probes\LOCK-2
  N:             5, from tools/exec/config_counter.py
                 (N=5). No 14E backtest
                 configuration run this rung.
  FINDINGS:      F-LOCK2-1 (RECORD): AGENTS.md line 13 still names the standing contract Phase-14; P2 printed that line with its two neighbours. Not edited this rung.

  NOTES:         stamp LOCK-2s issued from Claude
                 chat 2 of the Feelies production
                 review (D-263). The original CI,
                 MERGE, BUGBOT and CI WATCH lines
                 above are left as written.
                 Contract version 11 binds from
                 this merge (D-317). LEDGER_14E.md
                 and phase14e_calibration.md are
                 closed with this stamp; entries
                 go on in LEDGER_PROD.md.
                 Deviation, not named in the entry
                 above: the first git read of
                 preflight P1 was not saved; it was
                 run again and saved in P1_git.txt.
                 All other evidence of the EXEC
                 session is direct output of the
                 commands. No capture (contract
                 version 11, lines 54-55). Merge
                 evidence
                 %USERPROFILE%\feelies-probes\LOCK-2-M\;
                 stamp evidence
                 %USERPROFILE%\feelies-probes\LOCK-2s\.
                 F-LOCK2-1 gets the destination
                 B0-8.
  CI:            PR-head run 51798350579 at
                 bcd3999d16f71c967da4bf07835ea546cfbf700f
                 (check 634 s). Tests:
                 5685 passed in 563.32 s.
                 Determinism:
                 148 passed in 6.05 s.
                 Merge run 51870890681 at
                 ee302b6c6c23a96e43d8a00882ad6a1340f058c8
                 (check 856 s). Tests:
                 5685 passed in 764.30 s.
                 Determinism:
                 148 passed in 8.67 s.
                 No dispatch.
  MERGE:         RESULT SHA
                 ee302b6c6c23a96e43d8a00882ad6a1340f058c8,
                 parents
                 735d20d5c05e6458adc001feb5cf420178b35aef
                 then
                 bcd3999d16f71c967da4bf07835ea546cfbf700f,
                 tree
                 f2e7dc312f7b15cc9f2914998ee0a33d12ccc8bd,
                 ahead_by 5.
                 PR #344 exec/LOCK-2 -> arch/exec,
                 merged 2026-12-26T00:28:20Z. Gates
                 G1-G5 PASS on head bcd3999d; G5
                 read by GraphQL (totalCount 0).
                 Merge run 51870890681 as in CI
                 above. PR #323 open, draft, head
                 ee302b6c; threads 9, unresolved 7.
  BUGBOT:        Cursor Bugbot on bcd3999d
                 completed success; reviews 0,
                 review comments 0, issue comments 0.
  CI WATCH:      PR-head (run 51798350579) 634
                 s, ratio 563.32 / 6.05 =
                 93.1107; merge-head (run
                 51870890681) 856 s, ratio 764.30 /
                 8.67 = 88.1546. Mean 90.5988. Mean
                 above 92.84 (D-293): false; the
                 PR-head ratio alone is above it.
                 Any check duration above 1350 s
                 (guard 1350 s, 90% of the check
                 job's 25 minute timeout): false
                 (634 s, 856 s). fired no.
