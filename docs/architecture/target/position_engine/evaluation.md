> Where docs/architecture/target/production/ differs from this sheet, production/ wins (D-310, REL-3).

# Evaluation — how this campaign's results are judged

Operator decisions D-14..D-17, 2026-09-24. This file fixes the bar before any engine-on
result exists. Changing it follows the amendment rule in `battery.md`.

## 1. Questions and evidence

| Question | Evidence | Gate |
|---|---|---|
| Legacy unchanged? | Legacy oracle frozen: frozen again after the one-time D-66 exemption, 64 parity constants, APP 2026-03-26 = 10 fills, net 24.61, trade hash 18f6bb4e…45bfb. D-66 re-pinned fills 20→10, net 103.93→24.61, and the trade hash, from a fit on 2026-03-25 RTH (50636 quotes) instead of the replayed session. | every rung; hold unless a declared break passes §2 |
| Engine correct? | The battery: eleven members, synthetic known answers, broken engines B1–B11 | stage gates A–E |
| Engine-on unchanged after pinning? | Position oracle: APP 2026-03-26 through `configs/bt_position_arbitrary_not_calibrated.yaml`, pinned at P-99 | every rung after P-99; §2 applies |
| Engine-on differences explained? | P-95 attribution diff (§3) | P-99 report; campaign 15 review |
| Engine better? | Campaign 14E (§4) | gate for campaign 15 |

No real-session result from this campaign is evidence that the engine is better. The APP day
is a regression oracle, never a fitness function. No parameter is changed in response to an
APP result.

Why "better" is not "higher PnL": on a driftless price, every exit rule has zero expected
gross result (optional stopping; battery member 3 tests exactly this). Exit management adds
value only by (a) matching holding time to the signal's measured decay, (b) exiting when the
entry premise is invalidated, (c) cutting the loss tail, which raises risk-adjusted return at
fixed capital, (d) taking profit at a reversion target where the archetype justifies one
(`liquidity_provision`, load check L5). Honest-accounting changes — executable-side
valuation, worst-price booking — move marks and booked results weakly down, never up.

## 2. Declared-break protocol (pre-registration)

A rung that may move a pinned constant of either oracle states, in its prompt, before the
pre-capture:

- PREDICTED MOVES: each constant expected to move, with direction (up / down / changed), or "none".
- FILLS: whether fills are predicted to change (yes / no) and through which mechanism.
- MECHANISM: why, citing contracts or amendments, with no reference to results.

After the post-capture:

- a constant moved that was not predicted: blocked;
- a predicted direction is contradicted: blocked;
- a predicted move did not occur: reported; the operator decides;
- an honest-accounting change that improves a result: treated as a defect signal, blocked
  until explained.

An improved result is never a reason to accept a break. The operator declares the break only
after this check passes. The ledger records the prediction and the outcome side by side.

### Exemption log

Append-only. Exemptions under D-66 (§2).

1. D-66 (P-13, 2026-09-26). The one-time re-pin recorded in decisions.md and in the D-66 prediction block.
2. D-167 (P-23d, 2026-10-01). The second exemption, verbatim:

```
OPERATOR DECLARATION — P-23d
I, Lei (operator), declare the legacy-oracle break under evaluation.md §2, the second exemption under D-66.
Oracle (bt_app.yaml, APP 2026-03-26): 10 fills / net 24.61 / trade hash 18f6bb4e…5bfb  ->  10 fills / net 26.61 / trade hash c95f4e5c… (the full 64-hex as recorded in E0 cd1742e92174c8919c247a1dffc0aed2872d8561).
Mechanism: the passive-drain draw is keyed on market content only. order_id and the per-order ticks_at_level are removed from the seed, so orders at the same side, level and event share one draw (comonotone). Order ids are unchanged.
Pre-registration: E0 at cd1742e92174c8919c247a1dffc0aed2872d8561, committed before the pre-capture and before the production change. Exact-match check passed at 6560d2ca486b54ce86bc2118b71ce35a8fd88a48 (CI run 36861229919 success; Bugbot success).
Interpretation: the 32-draw ensemble has essentially the same expected net under both models (old about 26.65, C about 26.63). This break replaces one realization with another. It is not an economic improvement and must not be cited as one.
Backlog note: raise the rewritten off_level property test to 64 salts (old-seed precondition-met count was 8, exactly the floor).
```

3. D-181 (P-23f, 2026-10-04). The third exemption, verbatim:

```
OPERATOR DECLARATION — P-23f
I, Lei (operator), declare the legacy-oracle break under evaluation.md §2, the third exemption under D-66.
Oracle (bt_app.yaml, APP 2026-03-26): 10 fills / net 26.61 / trade hash c95f4e5c…  ->  10 fills / net 26.61 / trade hash ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e.
Mechanism: an unset backtest session_open now resolves to the exchange regular-session open (09:30 America/New_York), so every symbol's horizon grid is anchored on the session clock and no longer on the first event in the merged stream.
Scope of the change: side, quantity, price, time, type, pnl, fees and cost are identical on all 10 fills. Only order_id differs, on fills 1–9. The 32-draw ensemble is unchanged: {26.61: 20, 27.19: 11, 24.03: 1}, mean 26.72875.
Reference move, declared: R-FIX 95 / -1258.93 / 657d248e -> 98 / -1317.04 / 0ec66a9a. R-SYN is unchanged.
Pre-registration: E0 at f86f791ed417da340cfe8e32b46df3395a121665, committed before the pre-capture and before the production change. Amendment A at 809f17031aee9af637cd87f5f556fcc0ea683cc1 is append-only and corrects the F-P23f-8 boundary counts to the measured values. Exact-match check passed at 809f17031aee9af637cd87f5f556fcc0ea683cc1 (CI run 37180055014 success; Bugbot success).
Interpretation: this break relabels order ids. It is not an economic change and must not be cited as one. Separately, the grid-phase table (F-P23f-9) shows the single-day net moving between -74.99 and +106.13 under shifts of one to ten seconds, so no single-day net on this oracle is evidence of edge.
Known residual, not fixed here: joint-versus-solo fills still differ (APP 8, CROX 2) because boundary state comes from the crossing event (F-P23f-7), and thin symbols skip boundaries when run alone (F-P23f-8). Both go to P-23g.
```

### Locked-hash breaks (D-143)

Not exemptions under D-66. The legacy oracle stays fixed. P-23a recorded the precedent in the ledger: a timestamp-bearing determinism constant moves only through a pre-registered break whose payload diff equals the predicted field changes.

P-23g (D-184, 2026-10-05). `EXPECTED_LEVEL3_SNAPSHOT_HASH` `251cc109c25a4c1124c3dab32b7168c09b6a9126f4092d977df08a740c59d04b` → `f8824e5a288d64a3922c333a51416ce4b2db1251e6b2d8c815102fd81e6840ce`, count 14 → 14. Step D: differing field `ofi_ewma_zscore` only; 10 values; max abs 2.4424906541753444e-15; max rel 6.294543275969185e-14; every difference is a windowed-feature value inside the operator tolerance. Attribution: 10 from the single reduction path, 0 from the capture fix. The field add alone leaves the hash at `251cc109…`. The legacy oracle stays 10 / 26.61 / `ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e`.

The manifest fingerprint with the new field tuples and the level-3 constant still at `251cc109…` is `4d3586adc75ce29e0d5c37cbcc44ea1ddd0d6401ddb390a944bb5a4b7a995ee2`. Re-pinning the level-3 constant composes it to `3584bbafa3655ee336b1db04099b5a3c417dd8a0febfc967c69e3dc85a52ec32`. The field-addition procedure (`test_parity_manifest.py:377-381`) pins the composed value.

## 3. P-95 attribution diff

Report-only tool, src/feelies/forensics/exit_attribution.py (D-249). It
compares one tape run through two configurations that share the alpha's
entry logic: legacy exits, and engine-on (the same alpha with its
exit_policy). The engine never decides an entry; entries in both arms come
from the legacy path, so the arms diverge only through position state.

- Inputs per arm: Signals, OrderRequests, OrderAcks, RiskVerdicts and
  quotes; the engine arm also supplies its PositionClosed records.
- Episodes are rebuilt the same way in both arms: flat to flat per
  (symbol, strategy_id) from OrderAck fills joined to OrderRequests on
  order_id; a fill that crosses zero is split. The entry Signal is linked
  through the arm's signal-order trace (D-252); an arm without trace rows
  uses the order's correlation_id, then the RiskVerdict at the order's
  timestamp.
- Episodes are matched by (symbol, strategy_id, entry Signal). Classes:
  - SAME: identical entry and exit fills;
  - EXIT_CHANGED: identical entry fills, different exit; carries the engine
    reason (ADVERSE / HORIZON / INVALIDATION / FAVORABLE / EXTERNAL:<cause>
    / END_OF_TAPE) and the legacy reason;
  - ENTRY_CHANGED: both arms entered on the signal, entry fills differ;
  - LEGACY_ONLY: entered in the legacy arm only;
  - ENGINE_ONLY: entered in the engine arm only;
  - UNEXPLAINED: a one-arm entry with no explanation. Must be empty;
    non-empty is a defect.
  A one-arm entry is explained by ENGINE_IN_POSITION / LEGACY_IN_POSITION
  (the other arm held a position on that key at the entry signal) or
  RISK:<reason> (a rejecting RiskVerdict with the same correlation_id and
  symbol in the other arm), or NO_ORDER:<reason> (the other arm's NO_ORDER
  trace row for that signal, its first reason; D-252).
- Legacy exit reason: the exit order's non-empty reason; else the Signal
  linked to the exit order (FLAT -> SIGNAL_FLAT, opposite ->
  SIGNAL_REVERSE; D-252); else UNATTRIBUTED; no exit fill -> END_OF_TAPE.
- Per episode, both arms: entry and exit fills, net result after fees,
  holding time, maximum adverse excursion from the shared quotes (per share,
  against the running average entry price of the shares held at each quote:
  average entry price minus bid for a long, ask minus average entry price
  for a short; the largest value over the episode, floored at zero; D-249
  G3), computed the same way for both arms. The engine arm's
  PositionClosed.worst is reported beside it, not asserted equal.
- An episode is closed only when its running quantity returns to zero. An
  episode still open at the arm's last quote for the symbol, with or without
  partial exits: legacy reason END_OF_TAPE; holding time and maximum adverse
  excursion run to that last quote; net result is exit proceeds minus the
  average entry price times the exited quantity, minus all fees; the
  remaining quantity carries no mark (D-249 G2).
- Per class: count and per-arm totals.
- The tool refuses to report (raises) when: the two arms' de-duplicated
  Signal streams are not field-equal (excluding metadata manifest_hash, D-249 G1); an opening order has zero or more than
  one correlated Signal; or the engine arm's rebuilt episodes disagree with
  its PositionClosed records (count, entry fills, exit fills).
- No p-values and no "better" statement. Every report is labelled
  descriptive, with its day count.
- Tested first on hand-built event streams (every class and every refusal)
  and on one constructed synthetic tape whose classes are written in
  advance.

## 4. Campaign 14E — calibration and evaluation (gate for campaign 15)

Not built in this campaign. Registered here so that its bar is fixed before any engine-on
result exists.

- Data: a census of cached days comes first. The in-sample / out-of-sample split is fixed by
  date before any run.
- Calibration, in-sample only, from measurement:
  - T from the alpha's measured forward-return decay;
  - adverse band from the in-sample maximum-adverse-excursion distribution of the alpha's own entries;
  - favorable target from the measured reversion distance, for liquidity-provision alphas only.
  - `curve_ref` replaces ARBITRARY_NOT_CALIBRATED.
- Evaluation, out-of-sample:
  - paired and episode-matched: same entries in both arms, P-95 matching;
  - CPCV with purge and embargo;
  - strata at minimum volatility × tick-constraint;
  - deflated Sharpe with N = every configuration tried, counted in the ledger;
  - full cost stack;
  - exits MARKET in both arms until the passive fill-eligibility audit passes.
- Switch-on bar, all required:
  1. Mean: the paired net difference per episode (engine − legacy) has a 95% CI lower
     bound above −δ. δ is fixed in the 14E plan before any out-of-sample data is read.
  2. Tail: the 5% CVaR of episode net result is strictly better in the engine arm, with a
     bootstrap CI excluding zero.
  3. Risk-adjusted: the deflated Sharpe probability that the engine arm's Sharpe exceeds
     the legacy arm's is at least 0.95.
  4. No stratum has a paired mean difference significantly negative at 5% after Holm correction.
  5. The battery is green on the calibrated configuration.
- On failure: campaign 15 does not start. Fix the engine or the calibration, never the bar.

## 5. Where real-session battery members run

The `check` job restores the APP cache but does not require it, so a missing cache would skip
silently. Battery members that use the real session therefore carry the pytest marker
`battery_real` and run in exactly one place: the `parity oracle` job, with
`FEELIES_REQUIRE_BASELINE_CACHE=1`, so a missing cache fails. The `check` job and the local
merge gate deselect them. The CI change lands with the first `battery_real` member (P-21b),
because a marker step that selects no tests exits with pytest's code 5. (D-20, D-30)
