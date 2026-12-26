# Decisions

Append-only. Decisions the spec did not cover, taken during the build. Each entry: id, date,
rung, the question, the decision, the reason (no reference to results), and whether the
spec was amended upstream. A decision that should have been in the spec gets a matching
edit to the spec file in a later docs rung, citing the entry.

| Id | Date | Rung | Question | Decision | Reason | Spec amended |
|---|---|---|---|---|---|---|
| D-01 | 2026-09-23 | P-10 | How are position moves carried? | moves carried as exact integer cents over the whole position (entry is an exact rational of partial fills; per-share ticks are not exact; thresholds compare total >= X*size*tick) | | pending docs rung |
| D-02 | 2026-09-23 | P-10 | What is the cell's fill source? | SlicePositionUpdate is the cell's fill source, own stream slice_position (PositionUpdate is symbol-net without strategy or fill detail; own stream keeps orchestrator numbering intact) | | pending docs rung |
| D-03 | 2026-09-23 | P-10 | How is the position engine enabled? | enable via build_platform(enable_position_engine=) until P-15 exit_policy; non-BACKTEST raises (no config field, so the config hash cannot move) | | pending docs rung |
| D-04 | 2026-09-24 | P-10 | Do the architecture gates apply to the new engine? | new engine's forbidden-reads rows, subscriber-engine pin 7->8, audit owner, and the mode guard placed in the mode seam | the architecture's own gates apply to a new engine; the guard moved rather than widening the seam test | pending docs rung |
| D-05 | 2026-09-24 | P-10 | What checks the position SUBSCRIPTIONS rows when the engine is off? | S15 builds with the engine off, so the position SUBSCRIPTIONS rows were verified by nothing | T7 runs the runtime-subset check on an enabled build | pending docs rung |
| D-06 | 2026-09-24 | P-10 | S14's dynamic probe builds the default platform, so a dark engine is never observed | the S14 replay builds with enable_position_engine=True; a negative probe proves it catches an engine-13 forbidden read | | pending docs rung |
| D-07 | 2026-09-24 | P-11a | D-01..D-06 recorded "pending docs rung" | spec amended: contracts.md (wiring, SlicePositionUpdate, cents moves and comparisons, enabling, mode seam, structural checks), battery.md (member 4 in cents, structural checks, stage B), amendments.md A-16/A-17, phase14 plan (P-10 done, P-11a, P-30 rescoped, parity facts, capture rule) | an append-only log is closed by a new row, not by rewriting old ones | yes |
| D-08 | 2026-09-24 | P-15 | schema version bump for exit_policy? | no bump; opt-in block by presence (P15-a) | a bump rewrites 11 alpha files, moving the config snapshot and _BASELINE_CONFIG_HASH for no semantic change; precedent hazard_exit, safety_exit_policy | yes (SCHEMA.md) |
| D-09 | 2026-09-24 | P-15 | loader ignored unknown top-level keys | closed set = SCHEMA tables + universe, factor_neutralization, safety_exit_policy, notes + exit_policy; table rewritten to list all (amended P15-b) | a mistyped exit_policy silently leaves positions unmanaged; the measured key union showed the tables incomplete, not the alphas wrong | yes (SCHEMA.md) |
| D-10 | 2026-09-24 | P-15 | L6 vs session flatten on by default | stop/trail thresholds must be 0; session flatten allowed only with buffer < every exit_policy cutoff (P15-c) | the engine's deadline exits first, so two authors cannot both flatten an owned slice | pending docs rung (battery.md L6) |
| D-11 | 2026-09-24 | P-15 | gate alias name for the exit_policy checks | "EXIT_POLICY" -> GOV.LAYER_VALIDATE, no GATE_REGISTRY row | G-numbers are gap ids (G41–G46 exist); no test pins alias keys or size | pending docs rung |
| D-12 | 2026-09-24 | P-15 | test helper _platform() lacked the fixture alpha's sensors, so E11/E12 could not reach their checks | amendment A-P15-1: _platform() reuses configs/bt_netting_contest.yaml:32 (PlatformConfig.from_yaml); fail-first re-run shows E11/E12 failing for the intended reason | a test that cannot reach what it names is wrong; fixing it needs no reference to results | n/a |
| D-13 | 2026-09-24 | P-15 | six top-level keys outside the amended set (author, regimes, construct, data_sources, fill_model, story_permission) were needed by existing load tests; the key-union census scanned YAML files only and missed inline test specs | kept in the closed set, each with a SCHEMA.md row; rule stated precisely: a top-level key is in the closed set if production code reads it or it is documented as an annotation with no runtime meaning. Five are read in production (loader.py:412, loader.py:563, layer_validator.py:358 G14, :387 G15, :1322 G17); author is an annotation, same class as notes | a census inherits the blind spots of what it scans; dropping a production-read key would silently break real alphas | yes (SCHEMA.md) |
| D-14 | 2026-09-24 | P-16 | What does parity protect once the engine can change results? | Three sources of evidence: the legacy oracle (frozen), the battery (correctness), and a position oracle pinned at P-99 (engine-on regression). | Legacy parity proves the control is unchanged; it cannot guard the engine-on path, and the battery does not run on real data. | evaluation.md §1 |
| D-15 | 2026-09-24 | P-16 | What makes a declared break acceptable? | Pre-registration: predicted constants, direction, fills and mechanism are stated before the pre-capture; unpredicted or contradicted moves block. | Without a written prediction the only remaining test is whether numbers improved, which turns the oracle into a fitting target. | evaluation.md §2 |
| D-16 | 2026-09-24 | P-16 | How are engine-on differences on real data reviewed? | P-95 attribution diff: episode-matched, classed, descriptive only. | Campaign 15 must explain every changed trade before it can be reviewed. | evaluation.md §3; plan ladder |
| D-17 | 2026-09-24 | P-16 | Where is "better" established? | Campaign 14E (calibration, out-of-sample paired evaluation, pre-registered bar) gates campaign 15. | Exit rules cannot create edge on a driftless price; improvement is a risk-adjusted, out-of-sample, cost-netted claim that a single day cannot carry. | evaluation.md §4; plan |
| D-18 | 2026-09-24 | P-16 | How do blocking members land red with CI green, without build rungs editing tests? | A stage letter in stage.txt; members declare GREEN_FROM and RED_REASON; a conftest hook enforces them. | xfail would require editing the test when the member turns green. | battery.md |
| D-19 | 2026-09-24 | P-16 | The fixture alpha is data-gated and stamps sig_contra_fixture_v1. | P-21 makes entry deterministic by schedule and stamps sig_position_fixture_v1. | The members need known entries; a wrong strategy_id assigns slice ownership to the wrong alpha. | battery.md |
| D-20 | 2026-09-24 | P-16 | Where do real-session members run? | Marker battery_real, collected by the parity oracle job with the cache required. | The check job excludes the APP cache, so those members would otherwise be skipped silently. | battery.md; evaluation.md §5 |
| D-21 | 2026-09-24 | P-11 | How does the book get the rail's valuation rule while the rail is dark? | One pure classifier in core/quote_quality.py, used by the book now and the rail at P-40. | The book always runs; the rail runs only when the engine is on. | contracts.md book mark; A-18 |
| D-22 | 2026-09-24 | P-11 | What happens to the stored mid? | Retired as a valuation input; kept as reference_mid (last VALID quote) for sizing and exposure notional; latest_mark is an alias. | Valuation must be executable-side; sizing and exposure measure scale, not P&L. | contracts.md book mark |
| D-23 | 2026-09-24 | P-11 | post_exit_position_view.py:28 and orchestrator.py ~1725 value a hypothetical position at the mid. | Open. Rung P-12 moves them to the executable side, with its own census and pre-registered prediction. P-11 gives the views delegation-only methods. | It changes numbers on VALID quotes too; whether they feed a verdict is unmeasured. | phase14 plan P-12 row |
| D-24 | 2026-09-24 | P-11 | Should the position store re-apply the quote-quality rule? | No. The orchestrator's mark path, the only production writer of marks (static test T7), applies the full rule. The store rejects only a non-positive side, retaining the last valid bid/ask. | The store never sees quote sizes, so it cannot apply the rule fully; a partial copy would be a second, disagreeing source of truth for D-21's single rule. Provenance: surfaced at P-11 Stage 0 (a determinism fixture writes a locked pair directly to the store). | contracts.md book mark |
| D-25 | 2026-09-24 | P-11 | Does a mid-only update_mark still create unrealized P&L? | No. Mid is retired as a valuation input everywhere; a mid-only update sets reference_mid only. Tests that used a mid-only update to stage a valuation now pass the executable side at the same price (setup lines only, assertions byte-identical); the two tests whose subject was mid-versus-side valuation assert the contract instead. | No production caller passes mid-only (static test T7: the orchestrator is the only writer and always passes bid/ask). Keeping a reachable mid fallback would let a future caller value at mid silently, contrary to the contract. | contracts.md book mark | Sweep at P-11 applied the setup rule to: tests/conformance/test_reduction_permitted.py. |
| D-26 | 2026-09-24 | P-12 | How do the post-exit views value a hypothetical position? (closes D-23) | Unrealized at PositionStore.valuation_mark(symbol, new_quantity): bid for a long, ask for a short, by the hypothetical direction; no side → 0 (entry). Exposure notional stays reference_mid. The static guard also allowlists two notional readers found at P-12 Stage 0: bootstrap._position_lookup, Orchestrator._record_portfolio_net_shadow. | Valuation is executable-side (D-22). Exposure is computed as total − old + new contribution; the total uses reference_mid, so one price must be used throughout or notional is created or lost. | contracts.md book mark |
| D-27 | 2026-09-24 | P-12 | risk/post_exit_position_view.PostExitPositionView has no production caller and duplicates orchestrator._PostExitPositionView. | Open. Consolidate in a later hygiene rung; P-12 changes both identically and tests both. | Consolidation touches import boundaries (kernel ↔ risk) and is not a correctness change. | — |
| D-28 | 2026-09-24 | P-20 | How are "held quotes" and the feed-gap injection realised in the tape fixture? | hold() repeats the held quote's prices on the following quotes, keeping their timestamps and sequences (count preserved, so injected and clean tapes pair event by event). The feed-gap injector is deferred to P-21: the flag lives on the rail's output, not on NBBOQuote. | Pairing clean and injected tapes by sequence is what member 6 compares; the feed-gap flag has no carrier until the rail surface is exercised. | battery.md fixtures |
| D-29 | 2026-09-24 | P-20 | Battery member 3 states "share exiting favorable first = a / (a + b)" without defining a and b. | Open. P-21 defines them explicitly in battery.md before any member depends on them. For a symmetric walk, P(reach +u before −d) = d / (u + d); the stated formula is correct only if a is the adverse distance. The generator test (G3) verifies the walk property itself. | A known-answer member is only as good as its stated answer; the convention must be fixed in words before code relies on it. | battery.md member 3 (at P-21) |
| D-30 | 2026-09-25 | P-21a | Where do battery_real members run? (corrects evaluation.md §5) | Only in the parity oracle job, cache required; check and the local merge gate deselect them. The CI edit lands with the first battery_real member. | The check job restores but does not require the cache, so a miss would skip silently; an empty marker selection exits 5. | evaluation.md §5 |
| D-31 | 2026-09-25 | P-21a | How does member 1 reverse gate order, detach sinks, run a fresh process and inject a feed gap? | PositionEngine.gate_order (default ADVERSE, FAVORABLE); sink attachment optional; fresh process, canonical serialisation and feed-gap injection (wrapping MarkRail.on_quote) are test-side. | The battery named the perturbations but the contract named no way to perform them; tests cannot land before a seam they depend on exists in the spec. | contracts.md §8; battery.md fixtures |
| D-32 | 2026-09-25 | P-21a | Define a and b in member 3 (closes D-29). | u, d = favorable and adverse trigger distances in ticks from the valuation mark at birth; share favorable-first = d / (u + d); thresholds from entry cost translate as u = X + s, d = A − s. | The first reading is −s (A-15), so distances from entry cost and from valuation differ by one spread; the known answer must name its reference point. P-20 G3 verified P(+u before −d) = d/(u + d) on the oracle. | battery.md member 3 |
| D-33 | 2026-09-25 | P-21a | A reads_no_sensor alpha receives no horizon boundaries unless some sensor is configured (bootstrap builds the scheduler only with a sensor consumer). | Open (hygiene). The fixture schedule test configures the P-15 sensor set solely to obtain boundaries. A later rung decides whether the scheduler should be built for any horizon-bound alpha. | Changing bootstrap is outside this campaign's stage A and would need its own census and prediction; the test-side workaround reads no sensor value. | — |
| D-34 | 2026-09-25 | P-21b | Which synthetic tapes do members use, and how is member 4's touch clause covered? | Member tapes start at 2026-03-26 14:00 UTC with size 1000 (orders fit the touch); a size-100 tape exercises partial fills. The touch clause is conditional on every entry fill printing at the birth paying mark; its coverage count is reported. | The market filler adds a within-L1 premium (market_fill.py ~209-225), so no fill prints at the raw touch today; asserting the clause unconditionally would test the fill model, not the engine. | battery.md member 4 |
| D-35 | 2026-09-25 | P-21b | Split P-21b. | P-21b: harness, APP config, CI, members 1, 2, 4. P-21c: members 3, 5, 6 after a census of the gate definitions (Q, D, band draw, precedence). Both before P-30. | Members 3, 5, 6 freeze gate semantics; they are written from quoted contract text, not recalled. | phase14 plan |
| D-36 | 2026-09-25 | P-21b | Where and how does member 1's multi-name perturbation run? | Synthetic tapes only; the second name ("ZZZ") is quoted but never traded, because per-alpha Top1SelectionPolicy keeps one same-tick signal and ZZZ sorts after SYN. The test asserts ZZZ has zero orders as a precondition, then compares SYN's records after dropping sequence-type fields and cell_id. | The cache holds one real name. With single-slot selection a name's fills legitimately depend on the universe, so only independence from another name's quote flow is a property of engine 13; sequence numbers interleave legitimately. | battery.md member 1 |
| D-37 | 2026-09-25 | P-21b | Member 4's rail half: red until C? | Green from A. | The P-10 rail stub already computes executable-side orientation (paying ask / valuation bid for a long; worst and forced = min(bid, ask)), which is what the half asserts (census P-21 D2). | battery.md stage gates |
| D-38 | 2026-09-25 | P-21b | Is cross-name independence of two simultaneously open positions tested? | No — recorded limitation. Under per-alpha top-1 selection this fixture cannot hold positions in two names at once. Revisit if a multi-slot selection policy or a per-symbol alpha scope is introduced. | Claiming coverage the setup cannot produce would be a false guarantee. | battery.md member 1 |
| D-39 | 2026-09-25 | P-21b | How is a record attributed to the tape event that caused it? | A cursor moves on MarkRailUpdate (to its quote_sequence) and on NBBOQuote (to its sequence); every record takes the cursor at publication. Implemented as a pure function with its own test. | The kernel publishes the rail update before the quote (P-10), so engine outputs for event k precede quote k on the bus; a last-quote cursor would attribute them to k−1 and make member 2's prefix comparison fail for a correct engine. | scenarios.py; battery.md member 2 |
| D-40 | 2026-09-25 | P-21c | Where do S and D live, and what are their defaults? | Platform config `position_rail_slippage_ticks: int = 0` (S, ticks) and `position_rail_dwell_ns: int = 0` (D, ns); omitted from the config snapshot when at default. Load check (L8 platform half): S ≥ 0, D ≥ 0. Implemented at P-40. (contracts.md §9) | A-07 names S and D as run config but not the platform fields; a non-default zero would move the config snapshot for no semantic change. | contracts.md §9 |
| D-41 | 2026-09-25 | P-21c | What does the dwell window hold, including when D is 0? | Holds every quote with `exchange_timestamp_ns` in `(t − D, t]` and always the current quote. With D = 0 it holds only the current quote: `dwelled_exit_mark` equals `valuation_mark` and `warmed_up` is true from the first quote. (contracts.md §9) | The open interval `(t − D, t]` excludes the quote at t, so D = 0 would hold nothing and the favorable mark would be undefined. | contracts.md §9; battery.md member 2 |
| D-42 | 2026-09-25 | P-21c | What is A, and when does the adverse gate fire BLIND? | `A = adverse.blind_limit_seconds` (ns on the manifest). The adverse gate fires `BLIND` when, for the cell's orientation, `paying_absent_for_ns > A`, `valuation_absent_for_ns > A`, or `symbol_quiet_ns > A`. (contracts.md §9) | D-32 used A as the adverse distance; the contract uses A as the blind limit. The two must not share a letter. | contracts.md §9; battery.md member 3 |
| D-43 | 2026-09-25 | P-21c | What are the favorable suppression reasons, and in what order? | Checked in this order, the first failing one reported, all six recorded in the flag state: `VALUATION_SIDE_ABSENT`, `CROSSED`, `FEED_GAP`, `DWELL_NOT_CLEAN`, `NOT_WARMED_UP`, `SYMBOL_QUIET`. (contracts.md §9) | The contract lists the hard blocks but not the reason tokens or which one is reported when several apply. | contracts.md §9 |
| D-44 | 2026-09-25 | P-21c | How is the adverse band level drawn? | `cell_id` is `symbol`, `strategy_id`, `birth_fill_sequence`, `side` joined by a bar (contracts §2, verbatim in §9). `L = (centre − B/2) + (int.from_bytes(sha256(cell_id.encode("utf-8")).digest()[:8], "big") mod (B + 1))`. Recomputed each event from `cell_id` and frozen config; never stored. (contracts.md §9) | The contract seeds the draw with SHA-256 of `cell_id` over the whole-tick band but does not give the integer a test can recompute. | contracts.md §9 |
| D-45 | 2026-09-25 | P-21c | What is the horizon deadline when no session close resolves? | When no session close resolves, `horizon_deadline_ns = birth_fill_ts + T`. (contracts.md §9) | The frozen-at-birth formula takes a session close; a tape with no session fact would otherwise have no deadline. | contracts.md §9 |
| D-46 | 2026-09-25 | P-21c | How are battery result, displacement and cost computed? | Per closed cell, from raw prices, no fee: `result = sign × (Σ exit fill price × qty − Σ entry fill price × qty)`; `displacement = sign × size × (valuation mark at the quote of the exit fill − valuation mark at the quote of the entry fill)`, taken from the tape; `cost = displacement − result`. Fees never enter engine figures; `fee_round_trip_ticks` enters only `round_trip_ticks`. (contracts.md §9) | Member 3's conservation identity names a cost the engine is forbidden to emit; the battery computes it from the fills and the tape. | contracts.md §9; battery.md member 3 |
| D-47 | 2026-09-25 | P-21c | What is the closed set of exit reasons, and how are the closing-record flags set? | Exit reasons: `ADVERSE`, `HORIZON`, `INVALIDATION`, `FAVORABLE`, `END_OF_TAPE`, `EXTERNAL:SIGN_FLIP`, `EXTERNAL:SAFETY` (engine 8), `EXTERNAL:OTHER`. Requirement reasons map ADVERSE to ADVERSE_EXCURSION, HORIZON to HORIZON, INVALIDATION to INVALIDATION, FAVORABLE to FAVORABLE_EXCURSION. Flags at the deciding rail event unless stated: `closed_on_stale_data` (valuation side absent, or `symbol_quiet_ns > Q`); `exited_on_unusable_data` (trigger `BLIND`); `lived_through_feed_gap` (any rail event in the cell's life had `feed_gap_before`); `first_event_exit` (the deciding event is the cell's first rail event after birth); `stop_inside_round_trip` (drawn `L ≤ round_trip_ticks`); `target_inside_round_trip` (the fixed form was disarmed at birth, L1 runtime clause). (contracts.md §9) | Exit reasons and flag predicates are named in prose across the contract but not as a closed set a member can assert. | contracts.md §9 |
| D-48 | 2026-09-25 | P-21c | Split P-21c. | Split: P-21c spec closure (docs); P-21d members 3, 5 (+ tape injectors set_quote, excise); P-21e member 6 after a design note. | members freeze semantics; member 6's v2 text conflicts with contract §3 on held quotes and with fail-passive gating on the result clause. | phase14 plan |
| D-49 | 2026-09-25 | P-21d | Why do V3a fills drop in hours 5 and 6 of a 6h tape? | Per-alpha drawdown. The fixture `risk_budget.max_drawdown_pct` is 5.0. `AlphaRiskEngine.check_signal` rejects with `per-alpha drawdown {pct}% >= limit 5.0% — alpha should be quarantined` (`src/feelies/risk/risk_wrapper.py`, the drawdown return at the `drawdown_pct >= budget.max_drawdown_pct` branch). First affected signal: timestamp 1774549050000000000 (2026-03-26 14:17:30 ET). Session bounds on the synthetic run are None; the clock is not the cause. Tapes for members 3 and 5 stay at or under 4h, before this reject. Headroom at stage A, every synthetic m3/m5 run, limit 5%, rejects by reason none, first reject none: m3_barriers seed 11 quotes 120000 entries 200 closed 0 peak 3.4021%; m3_swapped seed 17 quotes 120000 entries 200 closed 0 peak 2.3465%; m3_deadline seed 19 quotes 120000 entries 200 closed 0 peak 4.1001%; m3_band seed 23 quotes 120000 entries 200 closed 0 peak 4.3478%; m5_invalidation seed 29 quotes 4000 entries 7 closed 0 peak 0.0595%; m5_deadline seed 29 quotes 4000 entries 7 closed 0 peak 0.0595%; m5_gap seed 29 quotes 3700 entries 7 closed 0 peak 0.0595%. Tightest use of the limit is 4.3478/5 = 86.96%. | A logged risk reason is a named mechanism. The battery tapes stop before it so the drop is not mistaken for an engine defect. | — |
| D-50 | 2026-09-25 | P-21d | Census V3a uses T_seconds 7200, which is shorter than a tape long enough for 200 cells. | Member 3 clauses (a) and (c) use T_seconds 16000. The tape is 120_000 quotes (12_000s). 16000s is longer than that span. Load: AlphaLoader.load_from_dict accepts the edited fixture (same path as V3a, T_ns 16000000000000). | Battery.md says T longer than the tape wherever there is no deadline. 200 odd 30s boundaries need 12_000s. | battery.md member 3 |
| D-51 | 2026-09-25 | P-21d | Where does the deadline-and-stop collision put the barrier? | On the deadline quote itself (birth fill index + T/interval), valuation exactly d ticks adverse of the birth valuation. C2's q_b+1 placement is for an exit decided by a Signal on q_b. A deadline is the rail event of that quote, so the stop and the deadline are the same event only if the price is on that quote. | Member 5's "deadline landing on an event beyond the stop" is one rail event, not a signal-versus-mark ordering. | battery.md member 5 |
| D-52 | 2026-09-25 | P-21d | How is a gap through both a trail and a stop built? | excise 300 quotes after the entry fill (sequences kept; the time gap is 300 × 0.1s), then set_quote the first quote after the excision so the long valuation is 20 ticks past the adverse barrier. One print below both the stop and a trail that sits above it. | Member 5's gap collision. C3 keeps the original sequences; C2 supplies the price. | battery.md member 5 |
| D-53 | 2026-09-25 | P-21d | May a risk-layer reject silently thin a battery sample? | Risk-layer rejects must not silently thin a battery sample. Synthetic members assert zero risk rejects after nonvacuity (`assert_no_risk_rejects`). If the guard fires at a later stage, the fix is a recorded change to the synthetic config (e.g. the drawdown limit), never a weaker assertion or a shorter tape chosen after the fact. | A sample that lost its losing paths to a risk reject would make conservation and precedence look cleaner than the tape is. | scenarios.py |
| D-54 | 2026-09-26 | P-21e | What does member 6 mean by a held quote? | Excision. A held quote is a quiet name: the quotes are removed and the timestamps are not repeated. `hold` repeats prices and is dwell-only; it is not the member 6 injection. | D-48: held quotes must mean a quiet name (quotes excised), not repeated quotes. | battery.md member 6 |
| D-55 | 2026-09-26 | P-21e | How is a gap through the adverse barrier built, and where does BLIND fire? | (a) Prices are real tape prices. (b) The gap-through is excise plus shift_from. The exit fills on q_g+1. A gap shorter than A is ADVERSE and strictly worse than the barrier. set_quote on q_g alone reverts on q_g+1 and is not enough (F2). Seed 11, V3a: excise 20 quotes from sequence 303, then shift_from −15 cents from sequence 323, gives q_g 99.76/99.77 and q_g+1 99.75/99.76. (c) The same strict greater-than A rule covers symbol_quiet_ns, valuation_absent_for_ns and paying_absent_for_ns, and exactly A must not fire. At a 100 ms interval, excise 298 is 29.9e9, 299 is 30.0e9 (exactly A), 300 is 30.1e9 (fires). | F1: an order decided on q fills on q+1 at the executable side. F3: BLIND is strict greater than A. | battery.md member 6 |
| D-56 | 2026-09-26 | P-21e | Where do member 6 injections sit? | On the test side. A feed-gap seam is a test-side wrapper of MarkRail.on_quote that sets feed_gap_before on exactly one update. Nothing in BACKTEST overwrites that flag (F4). Crossed, locked and removed-side quotes are tape injectors. | Fresh-process runs, canonical serialisation and feed-gap injection need no production hook (contracts.md §8). | battery.md member 6 |
| D-57 | 2026-09-26 | P-21e | May member 6 assert session-level favorable and adverse counts? | No. Local path-wise assertions replace session counts. An injection shifts one cell's exit, which shifts later births; session-level favorable and adverse counts can move either way for a correct engine. A6 is enforceable by the rail side-usability rule (D-62). | A count that can move either way for a correct engine does not catch a hole. | battery.md member 6 |
| D-58 | 2026-09-26 | P-21e | How are the real and synthetic injections split, and where do they sit? | (R) one clean real session and three injected copies. (S) synthetic constructions on the C_SYN harness. Placement rule P: an injection sits at event e inside a live cell's life where the clean run makes no exit decision at e or e+1. Eligible cells are ranked by sha256(cell_id); up to 5 injections per copy. Deterministic. | An injection on a quote the clean run already exits on is not a comparison of the hole. | battery.md member 6 |
| D-59 | 2026-09-26 | P-21e | Where does the synthetic per-alpha drawdown of 100 live? | In the harness, not the fixture. Every run_synthetic sets risk_budget.max_drawdown_pct to 100.0 on the in-memory spec unless the caller's variant sets that key to a value other than the on-disk 5.0. run_real is unchanged. The fixture file stays 5.0 and is shared with configs/bt_position_arbitrary_not_calibrated.yaml. S0-4 hashes match the census. The D-53 guard stays. | F5: synthetic record hashes are byte-identical at 5, 20 and 100. Raising the fixture would change the real session. | scenarios.py |
| D-60 | 2026-09-26 | P-21e | Are post-merge baseline captures tracked? | No. Post-merge captures are untracked and ignored (baseline_post-merge-*.json). The ledger records the compare line. Files are kept in ..\feelies-captures\<rung>\. | A merge capture is an operator artifact, not a rung input. | .gitignore |
| D-61 | 2026-09-26 | P-21e | What keeps the registries and the ledger from silent duplicates? | Registries count exactly once: a repeated id fails. The ledger has no byte-identical blocks. Re-entries with the same id and distinct text are legal. | A copied block reads as a second decision and is not an attempt history. | tools/exec/doc_integrity.py |
| D-62 | 2026-09-26 | P-21e | When is a rail side usable? | Rail side usability follows the store's enforcement. For every quote the rail publishes an update; a side the orchestrator mark path refuses for the store is marked absent on the rail, and its absence clock runs from the last usable value. symbol_quiet_ns measures feed silence only and resets on any quote. Crossed and locked books are absent on both sides. Rationale: a crossed book inflates the bid and depresses the ask, so it flatters both orientations' valuation side and can conceal a stop breach. §9 BLIND fires only on absence or quiet, so without this rule a persistent crossed book is never BLIND. Implementation (P-40): quote classification is computed once in the orchestrator mark path and passed to both store and rail; there is no second classify call site. Found by P-21e S0-1 (the P-10 stub publishes crossed/locked with both sides present). | The P-10 stub publishes crossed and locked quotes with both sides present, so absence clocks stay at 0 and BLIND cannot see them. | contracts.md §9; battery.md member 4 |
| D-63 | 2026-09-26 | P-13 | Where do backtest regime-calibration quotes come from? | Rule A, unconditional, no config switch. Calibration quotes are the RTH quotes, all universe symbols, of the prior session. The prior session is the previous date from iter_trading_dates (weekday walker; for 2026-03-26 it is 2026-03-25), capped at regime_calibration_max_quotes, in the same order prep uses today. The replayed session contributes none. Backtest uses this now. Live and paper get the same shared function in the paper/live campaign; those entry points are not wired here. Shared function: feelies.harness.regime_calibration.prior_session_calibration_quotes(*, symbols, session_date, max_quotes, loader) -> (quotes, provenance). Pure given its loader. provenance = (source_date or None, n). | A fit on the session being replayed uses quotes that had not arrived yet at the earlier quotes of that session. The prior session is already over. | harness/regime_calibration.py |
| D-64 | 2026-09-26 | P-13 | What do BudgetBasedSizer._get_regime_factor and BasicRiskEngine._regime_scaling return when RegimeState.calibrated is False? | min(scales). Gates stay fail-closed. Real paths: src/feelies/core/position_sizer.py and src/feelies/risk/basic_risk.py. | An uncalibrated posterior carries no more information than a missing one, whose convention is already min(scales). Sizing at 1.0 would maximise size under an unknown regime. | core/position_sizer.py; risk/basic_risk.py |
| D-65 | 2026-09-26 | P-13 | What does widened member 2 compare, and where is the prefix cut? | All bus types except MetricEvent and StateTransition. MetricEvent is telemetry and can embed wall-clock durations (tick_to_decision_latency_ns), so two replays of one prefix are not bit-identical. StateTransition includes session-boundary transitions (BACKTEST_COMPLETE, SESSION_FEED_COMPLETE, CMD_SHUTDOWN) that fire because the run ended, so a truncated run emits them at the cutoff and the full run emits them only at the true end. The boundary is the replay event index. Each kept event is a streaming per-event sha256 digest; the first divergent type and cursor are the failure. | A snapshot-only prefix cannot see a regime posterior fit on quotes after the cutoff. | scenarios.py; pending docs rung (battery.md member 2) |
| D-66 | 2026-09-26 | P-13 | May the legacy oracle be re-pinned for causal regime calibration? | Yes, once. A one-time pre-registered re-pin of exactly the three constants in the prediction block under this entry. Evidence: P-13 census B. The oracle is frozen again after this rung. | A declared break is written before the pre-capture. After this rung the freeze holds. | evaluation.md §1 |
| D-67 | 2026-09-26 | P-13 | What happens when the prior weekday has no tape? | Fallback C. calibrated=False, and the miss is logged. The weekday walker has no exchange holiday calendar, so a prior weekday that was a holiday has no data and takes fallback C. An exchange holiday calendar is a platform gap. | A holiday is not a session. Inventing quotes for it would be a second source of data. | — |
| D-68 | 2026-09-26 | P-13 | Does the calendar_spans ex-date guard have to become causal in this rung? | No. Reviewed and accepted: it is a non-causal boot validity guard with no decision use. | It does not choose a trade. | — |
| D-69 | 2026-09-26 | P-13 | D-65 cut rule superseded: where does widened member 2 cut the prefix, and what wall budget does that comparison have? | Cuts sit at decision points. From the full run, for each target position, the prefix ends at the replay index of the triggering event of the first OrderRequest at or after that position, including that event and nothing after it. Synthetic (seed 11, n 36000): 4 cuts, targets 20 / 45 / 70 / 90 percent of the tape. Real APP (fixture config): 3 cuts, targets 15 / 30 / 45 percent of the RTH replay. The full-run digest sequence is computed once per session (module-scoped cache) and reused for every cut. The test asserts the chosen cut indices are strictly increasing and that each is a decision trigger. Budgets: synthetic member 2 total wall ≤ 20 s (local); CI step "Battery members (real session)" ≤ 60 s. | A peek of any distance is caught by construction: the prefix ends on the event that triggered the decision. Fixed fractions catch a local peek only by chance, when a fraction happens to land after the affected decision and before the peeked quote. | scenarios.py; pending docs rung (battery.md member 2) |
| D-70 | 2026-09-26 | P-13 | PROCESS: what must a fail-first re-proof show before the detector's verdict is read? | The injected defect must be shown to have taken effect — for example the calibration provenance (source date and n) on each run — before that verdict counts. A green or red result on a run that is still on the committed calibration path does not re-prove the detector. | A re-proof that never leaves the path under test cannot go red, and a green result then condemns a detector that was not exercised. | — |
| D-71 | 2026-09-26 | P-13 | Widened member 2 CI budget criterion: what must the parity oracle job satisfy? | The parity oracle job must not extend the CI critical path (its total wall ≤ the check job's). This replaces the ≤60 s step target in D-69, which was set without reference to that purpose. Measured on run 36238122317 at b291d4d2: check (ubuntu-latest) 11:12:55Z–11:21:34Z, 519 s; parity oracle 11:12:55Z–11:15:37Z, 162 s; step "Battery members (real session)" 11:13:39Z–11:15:02Z, 83 s. The parity job is the shorter one. | The check job is what the critical path waits on. A step cap that the parity job can miss while still finishing first does not protect that path. | — |
| D-72 | 2026-09-26 | P-21f | How does a test force a quote into a class that `set_quote` and `cross` cannot express? | `force_class(tape, index, cls)` is a pure test injector. `cls` is one of NONPOS_BID, NONPOS_ASK, CROSSED, LOCKED, ZERO_SZ_BID, ZERO_SZ_ASK, and the quote at that index is replaced with the canonical example for the class (NONPOS bid 0/100.02, NONPOS ask 100.01/0, CROSSED 100.50/100.00, LOCKED 100.00/100.00, ZERO_SZ sizes 0/1000 and 1000/0). Timestamp and sequence stay. The input list is not mutated. `ValueError` if `classify` does not return the class the name claims. | `set_quote` requires 0 < bid < ask, and `cross` requires bid > ask, so NONPOS and LOCKED have no existing injector. ZERO_SZ keeps a valid spread and only the size changes. | tests/position_engine/tapes.py |
| D-73 | 2026-09-26 | P-21f | Where does a real-session quote transform sit, and how is it cached? | `run_real(..., fraction=None, quote_transform=None, rail_wrapper=None)`. The fraction slice is applied after `end_index` and before `append_batch`. `quote_transform` runs on that slice, still before `append_batch`. `rail_wrapper` is the existing feed-gap seam. A set transform or rail is keyed by `repr` and does not share the plain-run cache entry. An unset transform keeps the plain cache. | The injection has to see the same events the engine replays, and a transformed run must not be served as a clean one. | tests/position_engine/scenarios.py |
| D-74 | 2026-09-26 | P-21f | How is placement rule P computed from a clean run? | A cell life is the inclusive replay-index span from the birth quote to the deciding quote. The midpoint is `birth + (exit − birth) // 2`. The chosen event is the first index at or after that midpoint that is inside the span and is not itself an exit decision, and whose next index is not an exit decision. Cells with no such index are dropped. Eligible cells are ranked by `sha256(cell_id)` and at most five are kept. If the chosen replay index is not a quote, the injector snaps forward to the next quote that is still eligible. | The rule is pure in the clean run's cells, so two sessions with the same closes place the same injections. | tests/position_engine/scenarios.py |
| D-75 | 2026-09-26 | P-21f | Why does A2 also require the RiskVerdict streams to be equal? | A2(b): the clean and injected `RiskVerdict` streams are equal, as `(sequence, symbol, action, reason, scaling_factor)`. Under P-13 rule A the real fixture has risk rejects. An ignorable injection cannot legitimately change exposure, so a verdict that appears, disappears, or moves is a failed injection, not a passed A2. | A comparison of exit tuples alone would accept a run whose risk engine changed size because of the injected quote. | tests/position_engine/scenarios.py |
| D-76 | 2026-09-27 | P-22s | How does an EXITING cell account for exit fills? | Each exit fill reduces the cell's open quantity and is appended as a PositionFillLeg. The next rail event's snapshot uses the remaining quantity. No second requirement (section 2 unchanged). The cell closes when open quantity reaches 0. The closing record lists every exit leg. Economics are computed from the legs in integer cents. | A partial exit is a fill, not a second requirement; the remaining quantity is what the next snapshot carries, and the close is recomputable from the legs. | contracts.md §2, §9 |
| D-77 | 2026-09-27 | P-22s | Which later fills extend a cell, and which are scale-ins? | Later fills of the same entry order extend the cell (size and entry_cost accumulate). A fill of a different same-direction order while a cell is open is a scale-in and is refused. | Partial fills of one order are one episode. A second same-direction order is the increase admission already names NO_SCALE_IN. | contracts.md §2 |
| D-78 | 2026-09-27 | P-22s | What happens to a price that is not a whole cent? | Prices are whole cents; a non-whole-cent price raises (fail loudly). Reg NMS Rule 612 bars sub-penny quotes at or above $1, and the universe is midcaps above $1; a sub-cent price is corrupt data. | A fractional cent can only be averaged, interpolated or damaged, and the decision path has no float. | contracts.md §9 |
| D-79 | 2026-09-27 | P-22s | When are running extremes seeded? | All extremes, including the trailing peak best_clean, are seeded at the first CLEAN rail reading after birth (valuation side present, not crossed, no feed_gap_before on that event). Until then they are unset and the trailing form cannot fire. Never seeded at zero. | A dirty first reading is not a peak the trail may anchor on, and zero is not a price the position ever had. | contracts.md §2 |
| D-80 | 2026-09-27 | P-22s | What does a favorable GateDecision record when more than one block fails? | GateDecision carries suppressions: the ordered tuple of every failing favorable token (D-43 order); reason is its first element. The schema field lands in P-22a. | Reporting only the first token hides the rest. The order is already fixed by D-43, and the flag state still records all six. | contracts.md §3 |
| D-81 | 2026-09-27 | P-22s | How many cells may be open on one slice, and what does an opposite fill do? | At most one open cell per (strategy_id, symbol). An opposite-direction fill while a cell is open closes it with EXTERNAL:SIGN_FLIP for the overlapping quantity; any excess births a new cell on that same fill. | Two open cells on one slice would both exit the same shares. The overlap is the old episode; the excess is the new one. | contracts.md §2 |
| D-82 | 2026-09-27 | P-22s | What price and absence clock does an absent side publish? | An absent side republishes its last present price. Before any usable value, that side's price is None and its absence clock runs from the symbol's first quote. | A held price is the last real price. Inventing one before any usable value, or starting the clock later than the first quote, hides the absence. | contracts.md §9 |
| D-83 | 2026-09-27 | P-22s | How are R and the band draw computed without a float? | `R = max(1, floor(k × entry_spread_ticks))`, with `k` parsed as an exact fraction from its configured string (no float on the decision path). Band: `L = (centre − B//2) + (h mod (B + 1))`, where `h` is the D-44 SHA-256 residue and `B//2` is integer floor division. | A float on the decision path can split a whole-tick comparison, and a give-back below one tick would trail with no room. The load-time interval stays `[centre − B/2, centre + B/2]` (L2). | contracts.md §3, §9 |
| D-84 | 2026-09-27 | P-22s | How does a cell open at end of replay close? | END_OF_TAPE: when replay ends, every open cell closes with reason END_OF_TAPE. The proposed price is the executable exit side of the last usable rail update. No DeRiskRequirement, order or fill. Flags are evaluated at that update. These closes are published after the last replay event (outside any replay-index prefix). Production needs an end-of-replay hook (P-50); test harnesses finalize engines explicitly. | An end-of-tape close is not an order. Publishing it inside a replay-index prefix would make a truncated run and a full run disagree at the cutoff. | contracts.md §2, §9 |
| D-85 | 2026-09-27 | P-22s | When is member 11 in scope? | Member 11 is in scope for P-22a (built in tests). Its ASSERTS are unchanged. The pull-forward closes B3, B5 and B6. | Those three defects are about the closing record, which member 11 rebuilds. | battery.md member 11; B-table |
| D-86 | 2026-09-27 | P-22s | How does member 1 catch a resolve phase that rewrites a published move (B10)? | Published records are immutable: each record's digest at publish time equals its digest at end of run; at most one PositionSnapshot per (cell_id, rail event). green_from as member 1. | A rewritten snapshot is a different record from the one the gates saw. Byte-identity across perturbations does not compare a record to itself. | battery.md member 1 |
| D-87 | 2026-09-27 | P-22s | How does member 2 catch a dwell window trimmed on read rather than in the step (B11)? | The dwell window is trimmed in the step: with D > 0, a dirty (crossed) quote older than t minus D never blocks a favorable decision at t. Construction: D = 2 s; a crossed quote at t minus D minus 100 ms; the favorable condition met at t. green_from is C, the stage at which P-40 lands. | A lazy trim still holds the stale crossed quote at decision time, so the favorable gate stays blocked after the quote has left (t minus D, t]. D > 0 is the rail at P-40 (stage C). | battery.md member 2 |
| D-88 | 2026-09-27 | P-22s | How does a battery run select the engine and the rail when no engine_factory is passed? | scenarios.py reads FEELIES_ENGINE / FEELIES_RAIL dotted paths when no engine_factory is passed. The variables are inherited by fresh-process children. m1_gates resolves its engine class there. No sitecustomize. | A process-global import hook would change every test in the process. An explicit path read at the seam does not, and a fresh process must see the same engine the parent selected. | harness at P-22a |
| D-89 | 2026-09-27 | P-22s | How is the stage letter overridden in a test? | Via the existing FEELIES_STAGE_FILE. | conftest.py already reads that variable. A second override would be a second stage source. | tests/position_engine/conftest.py (existing) |
| D-90 | 2026-09-27 | P-22s | How does CI run the reference battery? | A new parallel job "reference battery": members 1-6 and 11 synthetic on the reference, plus each mutant's named-member synthetic tests. The real-session reference run is on schedule/manual. D-71 applies: the job must not extend the CI critical path. | The reference and the mutants are not the production engine. Putting them on the parity oracle's real-session step would lengthen the job D-71 caps. | phase14 P-22b |
| D-91 | 2026-09-27 | P-22s | In what order do the reference-engine rungs land, and which members wait? | P-22s, then P-62a, then P-22a, then P-22b. Members 7-10 are deferred. Each deferred member's B is still covered by another catcher: B7 by member 6 (member 8 deferred), B9 by member 5 (member 10 deferred). Members 7 and 9 have no B row. | The reference cannot emit a POSITION requirement the execution path drops, so P-62a precedes P-22a. Members 7-10 need production behaviour this reference rung does not close, and their defects stay caught. | phase14 ladder |
| D-92 | 2026-09-27 | P-22s | Which contract text is the reference engine built from? | The reference is built from contracts sections 0-9, not from section 9 alone, with a spec-trace table. It imports only event types, protocols, core/quote_quality.classify, core/exit_policy, core/identifiers and bus/event_bus. src/ never imports it (AST guard). | Section 9 closes definitions. The lifecycle, gates and rail rules the engine executes are in sections 0-8. An import either way between src/ and the reference would make the oracle depend on the code it judges. | battery.md reference note; contracts.md sections 0-9 |
| D-93 | 2026-09-27 | P-62a | How does engine 9 execute a POSITION DeRiskRequirement, and what escalation record does the contract name? | Admit source_layer POSITION beside RISK at orchestrator.py:5657, then the existing copy at _order_request_from_derisk (5633-5646) sets MARKET and copies strategy_id, symbol, side, quantity and reason. check_order is the same call (5665). ADVERSE_EXCURSION joins STOP_EXIT_REASONS (_fill_helpers.py:17). A second requirement while that exit is in flight submits no further order, because a POSITION order counts as a forced MARKET exit (_is_forced_market_exit, 2730). S0-1: the four DeRiskRequirement constructors (exit_composer, deferral_cap, hazard_exit, stop_exit) all set source_layer RISK; src/ has no ADVERSE_EXCURSION producer. Dynamic counts on APP/2026-03-26: bt_app.yaml DeRiskRequirement {} and POSITION 0, OrderRequest reason empty x10 and ADVERSE_EXCURSION 0; bt_position_arbitrary_not_calibrated.yaml DeRiskRequirement {} and POSITION 0, OrderRequest reason empty x67 and ADVERSE_EXCURSION 0. S0-4: escalation record unspecified. Contract trace: contracts.md:365-366 to the admit and the copy; contracts.md:370-371 to the stop-slippage set; contracts.md:271-273 is the emitted shape that copy consumes; contracts.md:157-160 is the recorded no-op and names no event or field. | The copy path already carries the slice identity (strategy_id, symbol, quantity). A POSITION order the pending-exit guard does not recognise would cancel the working exit and submit another. The contract says the no-op is recorded and does not name the carrier. | contracts.md §2 and §5 |
| D-94 | 2026-09-27 | P-62a | Do docs-only rungs still take pre/post captures? | Docs-only rungs still take pre/post captures (cheap; the ledger rule test_capture_misses_equal_keep requires them). P-22s's missing captures were reproduced deterministically at their commits. | A rung heading without both baseline files is a miss. RECORD was the heading that hid the miss; restoring ## P-22s requires the files. | LEDGER.md P-22s; test_exec_ledger_captures.py |
| D-95 | 2026-09-27 | P-22a1 | What record does an EXITING escalation write when the live exit is MARKET? | In EXITING, a gate that triggers a path ranked above the live requirement's reason publishes its GateDecision with outcome ESCALATION_NOOP; no order. PositionClosed.triggered_paths lists every triggered path. | The no-op was required and unnamed. A second order would cancel the working MARKET exit. The close must still list every path that fired. | contracts.md §2 |
| D-96 | 2026-09-27 | P-22a1 | How does a record published inside the rail handler keep the causing quote? | The recorder advances its attribution cursor from a MarkRailUpdate type handler registered before the engine attaches. A record carrying rail_sequence must be attributed to that sequence; the recorder raises on mismatch. | The bus delivers nested events before the outer rail update reaches a global subscriber, so a post-hoc walk stamps the previous quote. | contracts.md §8; battery.md harness note |
| D-97 | 2026-09-27 | P-22a1 | What replay index and cursor do end-of-replay records carry? | The harness calls engine.finalize() (if defined) after replay. Records published then carry replay index N = len(replay) and attribution cursor EOT. They are never attributed to a quote and never fall inside a replay-index prefix. | An end-of-tape close stamped with the last quote sits inside a prefix that a truncated run does not contain. | contracts.md §8 |
| D-98 | 2026-09-27 | P-22a1 | What order id and side does a POSITION DeRiskRequirement carry? | DeRiskRequirement.order_id = cell_id + "\|EXIT". Side is the side that reduces the cell (LONG to SELL, SHORT to BUY). | The copy path needs an order id and a reducing side. The cell id already names the episode. | contracts.md §2 |
| D-99 | 2026-09-27 | P-22a1 | What is a move when the mark it needs is None? | A move field is None exactly when the mark it needs is None. The favorable gate treats a None valuation as VALUATION_SIDE_ABSENT; adverse treats it as absent. | A number standing in for a missing mark is a price the position never had. | contracts.md §2 |
| D-100 | 2026-09-27 | P-22a1 | What is the wire value of an unset extreme? | An unset extreme is None, on PositionSnapshot and on PositionClosed. | The schema required a PositionExtreme, so an unset peak could not be distinguished from a real one. Zero is not that value. | contracts.md §2 |
| D-101 | 2026-09-27 | P-22a1 | How is k obtained from giveback_spread_multiple without a float on the decision path? | k = Fraction(repr(giveback_spread_multiple)) (shortest round-trip decimal; exact; no float on the decision path). | The configured value is a float. repr is the shortest decimal that round-trips, and Fraction of that decimal is exact. | contracts.md §9 |
| D-102 | 2026-09-27 | P-22a1 | What proposed price does END_OF_TAPE use when the cell never had a usable exit side? | proposed_price_cents = None and closed_on_stale_data = True. Economics skip such cells and report their count. | Inventing an exit price would book a trade the tape never offered. The count keeps the skip visible. | contracts.md §2 |
| D-103 | 2026-09-27 | P-22a1 | What remains of member 1's immutability clause? | Drop the digest-at-end half. Engine events are frozen, slotted and tuple-only, so an in-place rewrite is impossible. Keep at most one PositionSnapshot per (cell_id, rail_sequence). A conformance test keeps those types frozen with no list, dict or set fields. | A digest cannot observe a mutation the type system already forbids. A second snapshot for the same rail event is still a different record. | battery.md member 1 |
| D-104 | 2026-09-27 | P-22a1 | Where does member 11 read gross? | Gross is checked as member 11's rebuild from the tape and the legs versus scenarios.cell_economics. The two computations must agree. No recorded gross field exists. | Section 2 forbids a net figure on the close. Two independent rebuilds are the check. | battery.md member 11; contracts.md §2 |
| D-105 | 2026-09-27 | P-22a1 | How does P-22a split? | P-22a splits into P-22a1 (this rung: G10/N1-N7 spec, additive schema, resolution, attribution, reference rail, import guard, members 1/2/11) and P-22a2 (reference engine, trace-table engine rows, all members green on the reference, reference-battery CI job). | The rail and the seams do not need the cell. The engine, the full trace and the CI job are the next rung. | phase14 ladder |
| D-106 | 2026-09-28 | P-22a2f | What happens when the live exit order is acknowledged REJECTED? | G11. The engine re-emits the requirement at the next usable rail event. order_id = cell_id + "\|EXIT\|" + attempt, attempt counting from 1, so N3's first form is cell_id\|EXIT\|1. Reason and deciding event are unchanged. Each attempt is recorded. At most one live requirement at a time. Member 5: one live requirement at a time; a re-emission only after a REJECTED ack for the previous attempt. G10 (ESCALATION_NOOP) is unchanged. | BLIND fires on unusable data, exactly when an exit order is most likely to be rejected. Without re-emission the cell stays EXITING indefinitely. | contracts.md §2; battery.md member 5 |
| D-107 | 2026-09-28 | P-22a2f | Where does PRECONDITION sit, and does the stage gate accept it? | Assertion order is baseline, then PRECONDITION, then NONVACUOUS, then the property. PRECONDITION asserts engine-independent facts (the run contains at least one entry fill; the tape reaches a boundary the fixture enters on). The stage gate never treats a PRECONDITION failure as expected. It is red at every stage. | A gated PRECONDITION would hide a fixture that never enters, and the property would stay untested. | battery.md stage gate; tests/position_engine/conftest.py |
| D-108 | 2026-09-28 | P-22a2f | What does a rung that adds a D-id audit? | Every rung that adds a D-id audits the member helpers for affected assertions, as in P-22a2f S0. An inconsistency is fixed only when the fix is mechanical and cites the D-id. Otherwise the rung stops. | A new rule that contradicts a helper leaves the next engine rung red for the wrong reason. | battery.md; tests/position_engine |
| D-109 | 2026-09-28 | P-22a2f | What does A3 check on an END_OF_TAPE close? | For an END_OF_TAPE close, A3 checks proposed_price_cents equals the executable exit side of the last usable rail update, or None with closed_on_stale_data (N7, D-102). For every other close, the fill rule stands. | G9 closes have no order and no fill. Requiring an exit fill rejects a close the contract defines. | battery.md member 6; scenarios.py check_a3 |
| D-110 | 2026-09-28 | tooling | Are broker-touching tests collected by a default local run? | Broker-touching tests are collected by default local runs and place orders on the connected session; they must be opt-in (default-off marker + env flag + paper-port assertion). Owner: the tooling rung, scheduled after P-22a2 and before P-22b. | A reachable but broken gateway is not a skip. The capture tool runs pytest with no marker filter, so a functional test still submits. | phase14 tooling rung |
| D-111 | 2026-09-28 | P-22a2 | Where does the reference engine live? | tests/position_engine/reference/: engine.py is the cell and both gates (contracts §§0–9), rail.py is the reference rail (§1 and §9), trace.md is one row per behaviour naming the function and the test. src never imports the package. | The reference is a second implementation of the contracts, kept out of the production import graph so a battery failure cannot be patched by editing src. | battery.md Reference engine |
| D-112 | 2026-09-28 | P-22a2 | Where does the reference battery run? | Job "reference battery" on push and pull_request, stage file E, FEELIES_ENGINE and FEELIES_RAIL set to the reference classes, -m "not battery_real" on members 1–6 and 11 plus the engine and trace unit tests. Job "reference battery (real)" on the nightly schedule and workflow_dispatch only, with the APP cache required and -m battery_real. D-71: the synthetic job finishes no slower than check. | The check job excludes battery_real, and stage.txt stays A, so nothing else runs the reference at E. | .github/workflows/ci.yml |
| D-113 | 2026-09-28 | P-22a2 | What stops the rung, and what may change the reference? | A member or spec dispute stops the rung. A reference change cites a contract line and adds a trace row. The fill-timing failures were member-wrong, so the reference engine was not changed for them. | Changing the reference to make a member pass, without a contract line, teaches the oracle the member's mistake. | battery.md amendment rule |
| D-114 | 2026-09-28 | P-22a2 | Where is G11 implemented? | The reference engine implements D-106. A REJECTED ack for the live exit clears that requirement, and the next usable rail event re-emits it. Attempt numbers start at 1. The behaviour is traced to §2:157–161. | The spec row alone does not put the re-emit on the reference the battery runs. | trace.md; D-106 |
| D-115 | 2026-09-28 | P-22a2 | Which snapshot is member 11's deciding event? | The deciding event is the gate fire that closes the cell, per §2, not a later EXITING snapshot. A helper self-test that rebuilds a real cell uses a golden stream (fixtures/m11_cell_302_long.json). | A later snapshot is a different event. Treating it as the decision audits the wrong quote. | battery.md member 11 |
| D-116 | 2026-09-28 | P-22a2 | Is a fill early when its stamp is 20 ms before a later quote? | No. Fill timing is a convention in the clock domain. Causality is stamp minus the simulated clock at publication: 0, or +1 ns on a depth-walk excess leg. The census figure of 20,000,000 ns mixed domains. Rail updates, gate decisions and requirements carry exchange time. Orders, acks and fills carry clock time. | Subtracting an exchange timestamp from a clock timestamp reports the market-data latency as if it were early visibility. | not this rung; P-23 |
| D-117 | 2026-09-28 | P-22a2 | How is a window across event types ordered? | By bus publication order. timestamp_ns is not compared across domains. Same-type, same-domain arithmetic (rail dwell, quote gaps) is unchanged. The reference deadline check, event_timestamp_ns against fill time plus T, is a duration, not a window, and stays until P-23. | A requirement stamped with exchange time can fall 20 ms before the entry fill's clock stamp and still be published after that fill. | scenarios.py exit_reason_at_collision |
| D-118 | 2026-09-28 | P-22a2 | How do members 1, 5 and 6 read a real session? | X1: the fresh child writes its canonical record lines to the file the parent names; the parent does not parse runner stdout. X2: a requirement is in the cell when its bus ordinal is after the first entry fill ack and at or before the first exit fill ack, and that set agrees with the order-id join cell\|EXIT\|n. Re-emission uses those ordinals. X3: A3a, each exit-leg price equals that leg's fill ack, whole cents (§2:294–295, §9:487–489). A3b, the leg is published after the deciding gate and is no better than the executable side of the quote being processed when the fill is published. A4 is no better than the executable side of q_g+1 and still strictly past the barrier. END_OF_TAPE stays D-109. | The previous checks compared a clock stamp to an exchange stamp, or a fill price to a quote the fill was not priced on. | battery.md member 1, 5, 6 |
| D-119 | 2026-09-28 | P-22a2 | Does "decided on q, fills on q+1" hold on a real tape? | No. C1 is a synthetic corollary. It holds when quote spacing is at least market_data_latency plus fill_latency (70 ms). In general, a decision on quote q fills on the first quote whose exchange time is at least exchange(q) plus that sum. After A3a, A3b and the softened A4, no real-tape path requires the fill to be the next quote. | Synthetic tapes space quotes 100 ms apart and set the two timestamps equal, so the next quote and the latency sum land on the same event. A real tape does not. | battery.md member 6 |
| D-120 | 2026-09-28 | P-22a2 | When do platform events carry one clock? | Adopted, implemented in P-23. Every platform-emitted event's timestamp_ns is the simulated clock at emission. A market-derived record also carries the source quote's exchange time in a named field. Invariant: timestamp_ns is at or before the clock at publication. R1 closed by P-23b2 (PR #278, merge a2f1fa323b0660c23d4bcc51cb1b43164b990c47): fill-report latency is the parameter fill_report_latency_ms, and None is today's immediate poll. Still open, not fixed on the P-22a2 rung: R2, an aggressive fill is priced on the first quote at or after arrival, not the quote prevailing at arrival. R3, ACKNOWLEDGED is published at clock C and stamped C plus the fill latency. | Two clocks in one field make every cross-event comparison look like a causality bug. The simulator findings are real and are not member bugs. | P-23; S-1 |
| D-121 | 2026-09-29 | T-1 | How does a default local pytest run avoid broker and live-data tests? | Markers `broker` and `network` are registered. The root conftest skips a broker item unless `FEELIES_BROKER_TESTS=1`, and a network item unless `FEELIES_NETWORK_TESTS=1`, with reason `opt-in: set FEELIES_BROKER_TESTS=1` or the network flag. This resolves D-110. The D-110 deselect is retired; after the hook, captures use no deselect. | A default run was collecting tests that connect to a broker session and can place orders. The capture tool runs pytest with no marker filter. | conftest.py; pyproject.toml |
| D-122 | 2026-09-29 | T-1 | What happens when a broker test would use a live port or a live account? | `assert_paper_target` calls `pytest.fail` for any port other than 4002 or 7497, and, when an account list is passed, for an empty list or any account that does not start with `DU`. The IB functional fixture checks the port immediately after connect, then the accounts from the `managedAccounts` callback, before the test body. `paper_session` checks the `ib_port` in `configs/paper_smoke_rth.yaml` before launching `run_paper.py`. | A reachable gateway on a live port is not a skip. The guard only tightens. | tests/broker/ib/_paper_guard.py |
| D-123 | 2026-09-29 | T-1 | How does a hot-path profile stay tied to the source it measured? | `perfmeasure --mode profile` stores `source_fingerprint`, the sha256 of the sorted pairs `(relative path, content sha256)` of `src/feelies/**/*.py` plus the config closure `configs/bt_app.yaml`, `configs/bt_sig_benign_midcap.yaml`, and `platform.yaml`. `hotpath._load_executed` recomputes it and raises `stale hot-path profile — run perfmeasure --mode profile` when the value is missing or different. The `FEELIES_HOTPATH_FORK_SKIP` path is unchanged. | A profile from an older tree would certify a hot path the current source does not have. | tools/arch/hotpath.py; tools/arch/perfmeasure.py |
| D-124 | 2026-09-29 | T-1 | Where does the check-job marker expression live? | `scripts/ci_gate_expr.txt` holds one line: `not functional and not paper_rth and not battery_real`. `scripts/prepush.py` runs ruff check, ruff format, mypy, and lint-imports via the running interpreter, then pytest with that expression unless `--fast`. The check job's static steps are one step, `uv run python scripts/prepush.py --fast`. The Tests step reads the file. Every future prompt runs `python scripts/prepush.py` before pushing. | Four copies of the same expression drift. One file is the expression. | scripts/ci_gate_expr.txt; scripts/prepush.py; .github/workflows/ci.yml |
| D-125 | 2026-09-29 | T-1 | How does `arch/exec` get a nightly CI run? | The `schedule` trigger is removed from `arch/exec`'s `ci.yml`. The real reference-battery job runs on `workflow_dispatch` only. `main` carries `.github/workflows/nightly-arch-exec.yml` (cron `17 8 * * *` and `workflow_dispatch`) which dispatches `ci.yml` on `arch/exec` and watches that run. This resolves F-P22a2h once that pull request merges. GitHub disables scheduled workflows after 60 days of repository inactivity. | A schedule on a non-default branch does not run. The dispatcher has to live on `main`. | .github/workflows/ci.yml; .github/workflows/nightly-arch-exec.yml |
| D-126 | 2026-09-29 | T-1 | What must a pre-registered prediction enumerate? | Predictions enumerate the rung's own added tests by node id (E0 amendment rule); a post-observation amendment is accounting-only and must decompose the delta exactly. | E0 counted the moved broker and network tests and left out the tests the rung added, so the passed total looked like a behavior change. | T-1_prediction.md |
| D-127 | 2026-09-29 | P-22b | When does a precedence collision exist? | J1. A member 5 collision is a tape fact, computed from the tape and the policy parameters, not from engine output. On one rail event the FAVORABLE condition and a higher path's condition both hold. The higher path is INVALIDATION, HORIZON, or ADVERSE, one per synthetic test. Precedence is contracts §2:265-274: ADVERSE, then HORIZON, then INVALIDATION, then FAVORABLE. The property asserts that the close's exit_reason is that highest path and that triggered_paths holds both. | A recorded close lists one path. Preferring FAVORABLE among a one-element list does not change the record, so the construction was vacuous. | battery.md member 5 |
| D-128 | 2026-09-29 | P-22b | Which member 11 test catches a level-priced adverse exit? | J2. `test_m11_gap_through` reuses the A4 V3a gap builder and asserts `check_m11_proposed`. The tape precondition is that the barrier level differs from the executable side of q_g+1. NONVACUOUS requires at least one ADVERSE close. | The proposed-price identity is the property a level price breaks. The other member 11 checks can stay green while that price is wrong. | battery.md member 11 |
| D-129 | 2026-09-29 | P-22b | What is broken engine B8? | J3. B8 is restated: the cell's clean peak reads the raw NBBOQuote instead of the rail on an unusable event. The catcher is member 6, A2 on the V5 construction. Under D-62 a rail-only form that drops `not rail.crossed` is equivalent to the reference, because a crossed quote is already absent. | The rail withholds a crossed price. Reading that rail cannot absorb it. | battery.md B8 |
| D-130 | 2026-09-29 | P-22b | What is broken engine B10? | J4. B10 is restated: the resolve phase publishes a second PositionSnapshot for the same (cell_id, rail_sequence) (D-103). The catcher is member 1's immutability clause. | A published snapshot is frozen. The expressible form of a rewrite is a second snapshot for the same key. | battery.md B10 |
| D-131 | 2026-09-29 | P-22b | What does the D>0 dwell test assert at quote 401? | J5. `test_m2_dwell_favorable_ignores_stale_cross` asserts outcome `fire` and no reason `DWELL_NOT_CLEAN` at quote sequence 401. | A FAVORABLE gate row at that sequence is also produced when the decision is suppressed. The outcome is the property. | battery.md member 2 |
| D-132 | 2026-09-29 | P-22b | How is member 3's sample-size guard classified? | J6. The grouped-cells guard (`N < 200`) raises an AssertionError whose message begins `NONVACUOUS:`. | A sample-size miss is not a property failure. The kill classifier must not count it as a kill. | test_battery_m3_known_answer_conservation.py |
| D-133 | 2026-09-29 | P-22b | What is a kill? | J7. A kill is at least one PROPERTY failure in a named catcher's test ids. CRASH, TIMEOUT, PRECONDITION and NONVACUOUS never count. Each mutant runs in its own pytest process. When the battery row names a clause, only that clause's tests run. | A shared process leaks stage-gate state and process-lifetime patches across mutants. A precondition or a thin sample is not evidence the defect was caught. | tests/position_engine/kill.py |
| D-134 | 2026-09-29 | P-22b | Which broken engines did the pre-P-22b battery leave alive, and why? | Four of the eleven mutants survived that battery: B2, B3, B8 and B11. B2's collisions never co-triggered, so every close recorded one path. B3's level price was not asserted on a gap whose barrier differs from the landing quote. B8's rail-reading form matches the reference under D-62. B11's dwell test accepted a suppressed FAVORABLE row. | A catcher that cannot change its verdict when the defect is present is not a catcher. D-127, D-128, D-129 and D-131 close those four holes. | battery.md |
| D-135 | 2026-09-29 | P-22b | How can a crossed price enter the clean peak? | Under D-62 only a bypass of the rail can absorb a crossed price, because the rail marks a crossed quote absent and holds the last valid price. P-30 must add a conformance test that the production engine's subscriptions are exactly the contracts §0 list: MarkRailUpdate, SlicePositionUpdate, and Signal. | A subscription the contract does not name can feed a raw quote into the cell. The reference engine's OrderAck subscription is the G11 path (D-106) and is not part of that §0 list. | P-30 |
| D-136 | 2026-09-30 | P-23a | What time does timestamp_ns carry? | Two classes, stored as a bare class attribute TIME_CLASS, not a dataclass field. market is the exchange time: NBBOQuote, Trade, SensorReading, HorizonTick, HorizonFeatureSnapshot, Signal, SafetyStateChange, MarkRailUpdate, and the unlisted SymbolHalted, CrossSectionalContext, SizedPositionIntent. action is the simulated clock at publication: OrderRequest, RiskVerdict, OrderAck, PositionUpdate, SlicePositionUpdate, PositionClosed, GateDecision, DeRiskRequirement, PositionSnapshot, RegimeState, StateTransition, MetricEvent, Alert, and the unlisted KillSwitchActivation, LatencyBreach, RegimeHazardSpike. This revises D-120. Horizon bucket alignment keys on market time, and a market-time stamp is not a causal violation. | An annotated ClassVar under from __future__ import annotations becomes a real dataclass field and moves the event schema. | events.py |
| D-137 | 2026-09-30 | P-23a | What are the publication invariants? | I1: timestamp_ns is at or before the clock at publication. I2: an action stamp equals that clock. I3: a market stamp equals the triggering event's exchange time. PENDING is strict and shrinks only in P-23c: GateDecision, DeRiskRequirement, and PositionSnapshot violate I2 on reference-engine runs, and each must still violate. | A list that only shrinks cannot hide a new violation inside an old exemption. | test_causality_invariant.py |
| D-138 | 2026-09-30 | P-23a | How does cross-class time arithmetic run? | It goes through market_data_visible_at_ns or clock.now_ns() at the call site. The eight router latency-model sites and the MOC close gate are physical-time arithmetic and are commented as such. massive_normalizer.py's wall-clock check returns immediately when the clock is below 2e17, so it is inert under the simulated clock and was not edited. | Risk cannot import ingestion. The helper is cited at the inlined addition. | routers; moc_fill.py; hazard_exit.py; deferral_cap.py |
| D-139 | 2026-09-30 | P-23a | Which stamps move to the publication clock? | The published ACKNOWLEDGED ack, both depth-walk legs, the exit-path OrderRequest, RiskVerdict, and the MOC fill. Eligibility, deadlines, and prices stay. The six risk_wrapper constructors use the same clock. The clock is one keyword argument, set at the single bootstrap construction. | Those copies were market time or clock-plus-latency on an action event. | risk_wrapper.py; basic_risk.py; market_fill.py; orchestrator.py; moc_fill.py |
| D-140 | 2026-09-30 | P-23a | How are the two depth-walk legs distinguished? | By bus order and ack sequence, not by a 1 ns stamp offset. PR 90 (a4dab082), F-M-27: "Partial-fill ack timestamps are now 1 ns earlier than the final-fill ack timestamps so forensic timelines can distinguish the two events. Determinism preserved (monotonic offset)." Bugbot: "Partial fills get distinct timestamps (+1 ns on final leg)." No src consumer of the offset remains. | A 1 ns offset is a second clock inside one publication. | market_fill.py |
| D-141 | 2026-09-30 | P-23a | What is "now" for a hazard age and a deferral deadline? | The trade's visible time: its exchange stamp plus market_data_latency. The emitted requirement keeps the trade timestamp, so a zero latency leaves the determinism hashes unchanged. | The old compare mixed the exchange stamp with a clock-stamped open, a 20 ms class mix. | hazard_exit.py; deferral_cap.py |
| D-142 | 2026-09-30 | P-23a | What happens to a test that pins a behaviour this rung changes? | It is enumerated in E0 and rewritten to keep its protective intent (the eligibility-time assertions). Any other red is a stop. | Editing an unlisted red test to green hides a prediction failure. | P-23a_prediction.md |
| D-143 | 2026-09-30 | P-23a | How may a label-only timestamp correction move a determinism constant? | Label-only timestamp corrections that move timestamp-bearing determinism constants go through a pre-registered break verified by payload diff (the diff must equal the predicted field changes exactly); the legacy oracle (timestamp-free) must stay fixed. | A hash equality alone does not show that price, quantity, side, or order id stayed put. | test_market_fill_replay.py; test_risk_verdict_replay.py |
| D-144 | 2026-09-30 | P-23a | How are action-time producers checked? | Statically, by a constructor scan, not only by run-time invariants, because invariants only see exercised paths. D-1 found 67 producers: 42 OK and 25 FIX. E-1 fixed the six risk_wrapper constructors (the exercised one is the per-alpha drawdown reject, 45 times on R-FIX). The other 19 stay on the ratchet, 14 keys because one function can hold several constructors. The IB router's fill.timestamp_ns copies are deferred to the paper campaign (D-63) as a live-clock design question. | A path the three sessions never enter can still publish a market stamp on an action event. | test_action_time_producers.py |
| D-145 | 2026-09-30 | P-23a | Where is PositionClosed constructed? | Nowhere in src. The reference engine builds it. P-30 owns the production constructor. | A type with no src constructor cannot be stamped by this rung, and the ratchet cannot see a producer that does not exist yet. | P-30 |
| D-146 | 2026-09-30 | P-23a | What may an intern table use as its key? | Canonical encodings and intern tables key on exact representation (type + as_tuple/repr), never on value equality; value-keyed interning made the harness digest depend on process history (P-23a G). | Value equality drops the exponent, the sign of zero, and the type, so a later equal value reuses the first rendering. | scenarios.py |
| D-147 | 2026-09-30 | P-23a | How does the CI real job select battery_real? | The CI real job selects battery_real by marker from the root; a guard forbids a file list (tests outside a hard-coded list silently never ran — P-23a merge M3). | A file list collects only the paths it names, so a marked test outside those eight files never ran. | .github/workflows/ci.yml |
| D-148 | 2026-09-30 | P-23a | What may an instrumented run do with the run cache? | Instrumented runs (taps, hooks, observers, transforms) never read or write run caches; the battery must pass in forward and reversed order (P-23a I). Tooling backlog: a permanent CI order check (pytest-randomly or a reversed pass). | A hook that is not part of the cache key reuses another test's platform, so the tap never runs and the result depends on order. | scenarios.py |
| D-149 | 2026-09-30 | P-23b | Which quote prices a deferred aggressive fill? | R2-1. In both routers' deferred aggressive flush, q_p is the flush quote when its exchange timestamp equals arrival, otherwise the previous same-symbol quote saved before on_quote overwrites it. Touch, depth walk, crossed or locked reject, zero-depth reject, and the marketable-limit mid check use q_p. Eligibility, the fill stamp, publication, and the RTH check stay on the flush quote. market_fill.py and moc_fill.py are unchanged. | The flush quote is the first quote at or after arrival, so pricing on it uses a later book. | backtest_router.py; passive_limit_router.py |
| D-150 | 2026-09-30 | P-23b | What do A3b and A4 compare an exit to? | R2-2. Each exit leg is no better than the executable side of the quote prevailing at arrival: the last same-symbol quote in bus order whose exchange time is at or before arrival. Arrival is the max of the clock and the exchange time at OrderRequest publication, plus backtest_fill_latency_ns from the resolved config. A4 requires the exit to equal that side and to stay strictly worse than the barrier. When the record has no exit OrderRequest, the helpers keep the publication-quote and q_g+1 bounds. | A check against the quote being processed at publication grades the old model. | scenarios.py; battery.md member 6 |
| D-151 | 2026-09-30 | P-23b | Which pins move under R2? | R2-3. Nine census R2-PINs are rewritten to their Q5 values. Each docstring states the original intent and R2-1. The through-fill pin stays at 99.98, FILLED_BY_THROUGH (Amendment A): a resting limit that is not marketable when it goes live is outside the deferred aggressive flush. | Rewriting a pin whose scenario is not the approved flush changes a different mechanism. | P-23b_prediction.md |
| D-152 | 2026-09-30 | P-23b | When does a kill count? | R2-4. A kill counts only when the reference passes the same assertion. The control run has 0 failures under R2. | A mutant killed by an assertion the reference also fails is not evidence the defect was caught. | tests/position_engine/kill.py |
| D-153 | 2026-09-30 | P-23b | Where does a synthetic decision fill, and on which book? | Updates D-119. On the synthetic tape a decision on q fills on q+1 and is priced on q's book, because arrival at +70 ms precedes q+1 at +100 ms. | The tape spaces quotes 100 ms apart and the market-data latency plus the fill latency is 70 ms, so the prevailing book is q and the eligible quote is q+1. | battery.md member 6; D-119 |
| D-154 | 2026-10-01 | P-23b | What must a path-dependence analysis include? | Path-dependence analyses include continuous consumers, identity derivations, and every RNG keyed on identities, not only discrete flips. | A census that checks only discrete flips misses a sequence counter and a fill draw seeded with an order id. | P-23b_prediction.md Amendment C |
| D-155 | 2026-10-01 | P-23b | Where does the live R-FIX run leave the first-order reprice? | The live run matches the predicted repriced exits through the 110926 split. A sequence shift of +2 then renames later orders. The first behavioural divergence is that renamed limit's drain fill on quote 113844. Nothing after that point is predicted. The census statement that 45 drawdown rejects flip is not this boundary. | The extra fill leg advances the orchestrator sequence, and the passive drain seed includes the resulting order id. | orchestrator.py; passive_limit_router.py |
| D-156 | 2026-10-01 | P-23b | Did the pre-restatement A3b contaminate the kill census? | Under the old A3b the reference itself failed, so B7 and B8 died on A3b before the named A5 and A2 clauses. R2-4 requires the reference to pass; those named clauses are the catchers. | A kill line that names an assertion the reference fails does not show the mutant was caught. | kill.py; battery.md member 6 |
| D-157 | 2026-10-01 | P-23b | Does restated A3b only catch pessimistic fills? | No. It also rejects an exit better than the arrival executable. On the 15 changed R-SYN fills the old-versus-arrival price deltas are −1 and +1 cent. | The publication-quote check cannot see an optimistic fill that is still no better than the flush quote. | scenarios.py |
| D-158 | 2026-10-01 | P-23b | What does a kill-matrix run include? | Every kill-matrix run includes --control in the same configuration; a kill does not count where the reference fails the same assertion (P-23b census B2/B7/B8 contamination). | A kill line that names an assertion the reference fails does not show the mutant was caught. | kill.py |
| D-159 | 2026-10-01 | P-23b | Where does a battery construction get its expected fill price? | Battery constructions derive expected fill prices from the simulator's pricing rule helper, never from a hard-coded quote offset. | A hard-coded offset certifies a tie against the fill quote, which on a 100 ms tape is the quote after the decision. | scenarios.py |
| D-160 | 2026-10-01 | P-23b | How is a constant-impact scan verified? | Constant-impact scans are verified by running each constant's test under the scratch patch, never by reading alone (P-23b Q3 missed EXPECTED_STOP_EXIT_STREAMS). | A reader of the 64 scanned pins cannot see a host-exempt dict whose replay prices a deferred aggressive stop. | test_orchestrator_replay.py; test_parity_manifest.py |
| D-161 | 2026-10-01 | P-23d | Which identity change does P-23d land? | P-23d is option C only. The drain seed is market content: symbol, vendor sequence number, exchange timestamp, side, and level. `order_id` and `ticks_at_level` are not inputs. Order-id minting is unchanged. | The operator narrowed the rung to the drain draw. Decision-scoped order ids stay on the identity-model track. | passive_limit_router.py |
| D-162 | 2026-10-01 | P-23d | Do orders at one level share a drain draw? | Yes. Orders at the same side, level and event share one draw (comonotone). A later order at that level cannot drain ahead of an earlier one on that event. | The draw is a property of the market event and the level, not of the order. | passive_limit_router.py |
| D-163 | 2026-10-01 | P-23d | Which legacy-oracle values does the operator accept? | Exemption, verbatim: exactly 10 fills / net 26.61 / trade hash c95f4e5ca7942fed550411bacb5785ff2e5923bb40c7a55d01c6565302284ecf, replacing 24.61 / 18f6bb4ecd7b1b1aad5158077cd6ebbc3e6db27fdab2e2effaf5a74e98545bfb. Any other value stops the rung. Ensemble recorded with the pin: old {24.03:2, 24.61:1, 25.70:1, 26.61:12, 27.19:16}; C {24.03:1, 24.61:3, 26.61:12, 27.19:16}. The operator declares the break at merge, after the exact-match check. | The pin is the unsalted realization. The ensemble is the distribution that realization sits in. | test_backtest_app_baseline.py |
| D-164 | 2026-10-01 | P-23d | What standing rules did amendment 2 leave? | Census per-fill tables are emitted by one run and compared to that run, never to a remembered table. Invariance tests carry a negative control at every numbering layer. A field is called content-keyed only after its provenance is traced to the vendor payload. | A counter that survives an orchestrator-only perturbation is still a counter. A named field that the probe did not actually hash is not a key. | decisions.md |
| D-165 | 2026-10-01 | P-23d | What follows a change to a seed? | A PRECONDITION/PROPERTY classification over a salt sweep. Properties are tested across salts, and the precondition must hold on at least 8 salts. | A single draw that happens to fill is a realization pin. A property that never meets its precondition is vacuous. | test_passive_limit_router.py |
| D-166 | 2026-10-01 | P-23d | What does an evaluation that uses passive fills report? | The salt-ensemble distribution (mean and range) next to the pinned realization. | One unsalted draw is a point in that distribution, not the distribution. | P-23d_prediction.md |
| D-167 | 2026-10-01 | P-23d | What does the operator declare for the legacy-oracle break? | The declaration is recorded verbatim in the block under this entry. It is the second exemption under D-66. | evaluation.md §2: the operator declares the break only after the exact-match check. An improved result is never a reason to accept a break. | evaluation.md §2 |
| D-168 | 2026-10-02 | P-23c1 | What time do GateDecision, DeRiskRequirement, and PositionSnapshot carry? | The publication clock (action class). The policy-deadline compare operand is unchanged. PENDING I2 is empty and stays empty. | Those three records were stamped with the rail's exchange time, so I2 failed on the reference run. | test_causality_invariant.py; reference engine; hazard_exit.py; deferral_cap.py; exit_composer.py; stop_exit.py |
| D-169 | 2026-10-02 | P-23c1 | When is the census full gate run? | The census full-gate run is repeated on the final patch and records that patch's sha. | A gate on an earlier prototype does not see the site the exported patch actually adds. | F-P23c-j |
| D-170 | 2026-10-02 | P-23c1 | What does a patch that touches the composition root include? | A patch that touches the composition root includes the wiring manifest in the FILES cap. | Bootstrap's post-construction stamp is an S17 site. The pin lives in wiring_manifest.py, which the patch file did not contain. | wiring_manifest.py; test_composition_root.py |
| D-171 | 2026-10-02 | P-23c1 | What does the EXEC docs step include? | The EXEC docs step includes the LEDGER capture blocks. | A `## <rung-id>` heading demands committed baseline_pre and baseline_post files. The narrative alone does not satisfy the test. | test_exec_ledger_captures.py |
| D-172 | 2026-10-03 | P-23c2 | When is a held single-alpha signal released? | Quoted from commit 1ead1a99: "Prior policy (unconditional clear) silently dropped trade-path Signals whose triggering horizon boundary was first crossed by a Trade event rather than a quote. Those Signals are valid and must reach M4 on the next quote tick, provided the alpha's horizon_seconds window has not yet elapsed." The rule is now "released by the next quote of the signal's OWN symbol". The signal is priced and sized from that quote. Member 1 multi-name (D-36): both names trade, each sized from its own quote, and each name's result is reproducible. | A trade-triggered horizon signal is valid and must reach M4 while its horizon window has not elapsed, and the releasing quote is that signal's own book. | orchestrator.py; battery.md member 1 |
| D-173 | 2026-10-03 | P-23c2 | Does own-symbol release also close horizons per symbol? | Global horizon closure is KEPT. The measured wait for an eight-name cross-section is p50 75 ms under global closure against 7572 ms under own-symbol closure. | Cross-section synchronisation. | horizon_scheduler.py |
| D-174 | 2026-10-03 | P-23c2 | Are timer closure and immediate actuation in scope? | Timer closure and immediate actuation are DEFERRED and research-gated. They require multi-day cross-validated evidence that the edge decays over the measured delay, and a live boundary timer. Probe variant (i) is recorded as non-evidence: oracle +8.11 on n=10 fills on one day; R-FIX 85 / -1260.95, the opposite sign. | One day, and a reference run of the opposite sign, is not evidence that the edge decays over the measured delay. | pending research |
| D-175 | 2026-10-03 | P-23e | How is regime calibration fitted when the universe has more than one symbol? | One calibration per symbol, fitted on that symbol's own prior-session RTH quotes, with the cap applied per symbol as a prefix. Prior-session median spread in ticks and one-tick share, 2026-03-25: APP 60 / 0.003161; CROX 12 / 0.037435; DIOD 27 / 0.006086; ENSG 51 / 0.003660; MLI 26 / 0.003714; OLN 3 / 0.258158; PCTY 40 / 0.008928; RMBS 27 / 0.025767. | The fitted quantity is scale-free in price but not in tick structure. | platform.yaml; platform_config.py |
| D-176 | 2026-10-03 | P-23e | Does per-symbol calibration change D-63's lookahead rule? | No. Calibration quotes remain the prior session only. The cap is a per-symbol prefix of that prior session. The replayed session contributes none. | A fit on the session being replayed uses quotes that had not arrived yet. | harness/regime_calibration.py |
| D-177 | 2026-10-03 | P-23e | When is the pooled fit still used? | Only as the fallback for a symbol with no own prior-session quotes. It is not the multi-symbol default. | A name with no prior tape of its own has no tick structure to fit. | regime_engine.py |
| D-178 | 2026-10-04 | P-23f | Where does an unset backtest horizon grid anchor? | At the exchange regular-session open (`rth_open_ns`, 09:30 America/New_York) when `session_open` is unset. Boundary k at horizon h is open + k·h for every symbol. Cross-section alignment is 100% against 0% for the alternative that anchors each symbol on its own first event. The third legacy-oracle exemption under D-66 is reserved for exactly 10 fills / net 26.61 / trade hash ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e, replacing c95f4e5ca7942fed550411bacb5785ff2e5923bb40c7a55d01c6565302284ecf. Any other value stops the rung. The operator declares the break at merge, after the exact-match check. Live and paper are not changed (F-P23f-2). | `session_clock.py:5-6` already names this anchor: anchor to 09:30 America/New_York instead of the first event, avoiding a truncated first bucket. | backtest_runner.py; evaluation.md §2 |
| D-179 | 2026-10-04 | P-23f | What does an evaluation that uses horizon signals report? | A grid-phase ensemble of 8 phases, uniform over one period of the alpha's decision horizon, alongside the salt ensemble and the pinned realization. | One phase of the horizon grid is one point in that distribution, as one unsalted drain draw is one point (D-166). | decisions.md |
| D-180 | 2026-10-04 | P-23f | What did this oracle break move? | Only order ids. Backlog for the identity-model track: an economic trade hash that excludes `order_id`. | Side, quantity, price, time, type, pnl, fees and cost are the fill economics. `order_id` is minted at `orchestrator.py:2196` and included in the trade hash at `backtest_report.py:822`. | backtest_report.py |
| D-181 | 2026-10-04 | P-23f | What does the operator declare for the legacy-oracle break? | The declaration is recorded verbatim in the block under this entry. It is the third exemption under D-66. | evaluation.md §2: the operator declares the break only after the exact-match check. An improved result is never a reason to accept a break. | evaluation.md §2 |
| D-182 | 2026-10-05 | P-23g | When is a horizon boundary emitted, and with what content? | Emitted once, in order, with content as of the boundary time. On a symbol's first own event after a boundary, its regime, point and window state is captured before that event is applied. Every boundary skipped by a real market event is emitted in the normal horizon-check step. No flush occurs without a market event. Held-signal expiry reads the boundary-time field. Pipeline order, micro-state sequence and all existing timestamps are unchanged. | A boundary stamped from the event that happens to cross it carries another symbol's earlier state, and a sparse tape skips the indices that event jumped. | horizon_scheduler.py; events.py; orchestrator.py |
| D-183 | 2026-10-05 | P-23g | How are window statistics reduced? | One reduction. Finalize always uses the filtered two-pass moments on samples with timestamp at or before the boundary. The Welford branch is removed. | Two reductions of the same samples disagreed at the bit level, so a boundary emitted late could not match one emitted on time. | horizon_windowed.py |
| D-184 | 2026-10-05 | P-23g | May the locked level-3 snapshot hash change? | Operator decision, verbatim, 2026-10-05: land census variant (g7). The locked level-3 snapshot-stream hash may change, 251cc109c25a4c1124c3dab32b7168c09b6a9126f4092d977df08a740c59d04b to f8824e5a288d64a3922c333a51416ce4b2db1251e6b2d8c815102fd81e6840ce, on condition that the stream diff shows 14 snapshots on both sides, every differing field is a windowed-feature value, and every difference is under 1e-9 relative (1e-9 absolute where the reference value is exactly zero). If the condition fails, do not update any locked hash. The legacy oracle is not exempted and stays 10 fills / net 26.61 / ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e. Step D: 14 and 14 snapshots; differing field `ofi_ewma_zscore`; 10 values; max abs 2.4424906541753444e-15; max rel 6.294543275969185e-14; condition holds; attribution 10 reduction, 0 capture. Precedent D-143. The manifest fingerprint that hashes the still-old level-3 constant plus the new field tuples is 4d3586adc75ce29e0d5c37cbcc44ea1ddd0d6401ddb390a944bb5a4b7a995ee2. Re-pinning the level-3 constant composes that fingerprint to 3584bbafa3655ee336b1db04099b5a3c417dd8a0febfc967c69e3dc85a52ec32, which is the value the field-addition procedure pins. | A hash equality alone does not show which fields moved. The payload diff is the check D-143 requires. | test_horizon_feature_snapshot_replay.py; test_parity_manifest.py |
| D-185 | 2026-10-05 | P-23g | How is platform universe-independence tested? | With risk limits non-binding. A difference under the configured limits is attributed to the limit that binds. | A shared per-alpha exposure check rejects a second symbol's entry after the first symbol has used the cap, which is the limit, not a boundary-content defect. | risk_wrapper.py; test_boundary_emission.py |
| D-186 | 2026-10-05 | P-23g | How are catch-up ticks ordered when one event crosses several boundaries? | By boundary time ascending, then the standing order inside that time: horizon ascending, SYMBOL before UNIVERSE, symbol ascending. Horizons whose boundaries fall on the same time use that same order. | A universe context for boundary k is built from snapshots of boundary k. Emitting a symbol's later indexes before the earlier universe tick attaches a later snapshot to an earlier context. | horizon_scheduler.py |
| D-187 | 2026-10-05 | P-23g | When is a Bugbot review treated as a pass? | The Bugbot status is read only after its check has completed. The review body is read. Every high-severity finding gets a disposition (fixed, or refuted with evidence) before merge. A neutral or skipped check with an unresolved high-severity finding is not a pass. | A check that has not finished, and a neutral or skipped conclusion that still carries an unresolved high-severity finding, are not evidence the review is clear. | review process |
| D-188 | 2026-10-07 | P-23b2 | May the locked manifest fingerprint change? | Operator decision, verbatim, 2026-10-07: locked manifest fingerprint break APPROVED, CONDITIONAL on exact reproduction of fdf270da3b4384f5af5c29bd2fb3bb3b6f38690944104709384b085d0bbe8e05 with no other mover. Precedent D-143. Not an oracle exemption. The computed fingerprint on the landing patch is that value. The field add that produces it is E0.7: PINNED_PAYLOAD["OrderAck"] gains report_received_ns, and the schema-drift hash moves 14e9e3913d3a73e0d8026ee62b277eef722d0b2d4dbdb299f9c5a233473f25e2 to b8f2c819b344da5db7de08169530a1fc33cf41541fce8c31ec4e03b2f25c316f. No third mover. The legacy oracle is not exempted and stays 10 fills / net 26.61 / ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e. P-23g recorded its locked break as D-184. Exact reproduction held on merge a2f1fa323b0660c23d4bcc51cb1b43164b990c47. | A hash equality alone does not show that the field set is the only change. The payload pin is the check D-143 requires. | test_parity_manifest.py; test_schema_drift.py |
| D-189 | 2026-10-11 | P-29 | What is decided for the P-23 close, the battery green_from correction, and the pre-registered hold rows? | Operator decision, 2026-10-11. D2: P-23 is DONE. R1 by P-23b2 (merged a2f1fa32, PR #278). R2 by P-23b (merged 3eae11bd, PR #270). R3 by P-23a (merged 02d4719f, PR #269; f643416b): ACKNOWLEDGED stamps the publication clock (backtest_router.py:240). P-23c is DONE by P-23c1 (merged e1e636a4, PR #272) and P-23c2 (merged 1c6d9263, PR #273). Remainder deferred, not done: timer closure and immediate actuation (D-174), global closure kept (D-173; horizon_scheduler.py:289), session-close flush (F-P23g-2). Re-open when research evidence shows actuation delay matters. D3: member 2 green_from B at member level; the dwell clause stays C per D-87. Members 7 and 8 state green_from as the P-60 and P-61 rows: 8 adverse half at P-60, favorable half and 7 at P-61. Members 7-10 stay deferred (D-91) and are authored in P-59, P-59, P-39, and P-49. D4: P-24, P-39, P-49, and P-59 are hold rows. D-91 does not author members 7-10 inside P-40, P-50, or P-60. The off-ladder table is not a stage gate. | A plan row that still says pending merge after the ledger records the merge is not a status. Member 2's green_from C contradicted the stage table and the P-30 gate. | phase14_position_engine.md; battery.md |
| D-190 | 2026-10-12 | P-24 | Where does the economic trade hash live, and when do content-keyed order ids land? | The economic trade hash is on the exempt route. It drops order_id and leaves the parity hash as the identity pin. The four constants are scanner exemptions, so the manifest fingerprint and the parity-constant count stay. Content-keyed order ids are deferred. The design is Q2 (ii): five rungs, the salt mover set as the expected movers, and a legacy-oracle exemption required. Triggers: before P-60's band draw hashes cell_id; before any PORTFOLIO alpha; before a second hazard-enabled alpha on one symbol (F-P24-10). The sized-intent minters share a seed (F-P24-11). The cap-neutral universe check is committed and stays outside the check gate. | An id rewrite moves the parity hash while the fills stay put (D-180). The check job does not restore the eight-name cache. | phase14_position_engine.md |

D-191 — Cell identity key (closes contracts.md:197, the P-24 note and
F-P30-11).
- birth_fill_sequence := fill_timestamp_ns of the slice fill that
  births the cell: report_received_ns when nonzero, else the fill's
  publication clock (orchestrator.py:439-444, :475). It derives from
  the symbol's own tape and the latency model, not from event
  numbering or the symbol universe.
- birth_ordinal := the number of cells of the same (symbol,
  strategy_id) already born at the same birth_fill_sequence in this
  run. It is 0 unless fills for one (symbol, strategy_id) that share
  one report stamp close a cell and birth another. A rebirth must
  follow the close it depends on, so the ordinal adds no ordering
  dependence beyond the position path itself.
- cell_id := symbol|strategy_id|birth_fill_sequence|side, with
  |birth_ordinal appended only when birth_ordinal >= 1. Unique within
  a run by construction.
- cell_id is opaque: no consumer parses it; derived ids compose it
  (DeRiskRequirement order_id = cell_id|EXIT|attempt).
- Rejected: vendor sequence_number (2 colliding keys over 15 R-SYN
  births); quote.sequence and fill_ack_sequence (change with universe
  width on 9/9 and 8/9 births); any global ordinal (event numbering);
  an impossibility argument (fills on both sides of one quote can
  close and rebirth within one stamp).
- Evidence: P-30 census, 444 ensemble births, 0 collisions; 0/5
  changes under p3a-c; 0/9 joint vs solo.

D-192 — Stage-hook acceptance (P-29b). Before a node's green_from the
node must fail, and the failure must be NONVACUOUS, UNUSABLE_SIDE, or
an AssertionError whose message starts with CAP:<name>, where <name>
is in the battery.md capability table and that capability's stage is
later than the current stage letter. A pass, any exception that is not
an AssertionError, an untagged assertion, or a tag whose stage is at
or before the current letter is a hook error. At or after green_from
the node must pass. PRECONDITION stays a real failure at every stage.
The marker still carries red_reason; the hook does not match it.
green_from is at least the latest stage among the node's tags. A
violation is reported; this decision does not change a green_from.

D-193 — R-FIX economic trade hash re-pin (operator decision
2026-10-13, conditional).
- Cause: D-191 changes the reference engine's cell_id. R-FIX runs the
  reference engine with band_ticks 4; its band_level draw and its
  composed EXIT order ids read cell_id.
- Evidence (P-29b census Part 2): 98 fills on both trees; the only
  differences are 63 EXIT order ids and 4 band fills on two cells.
  The new economic hash is identical under p3a, p3b and p3c. The old
  one moved under p3a (61a12456…) and p3c (92 fills, 2ff41b4d…): the
  old reference's economics depended on event numbering (F-P29b-10).
- ECONOMIC_TRADE_HASH_RFIX: bb5f94cf…b648 → 61a12456…1b36. The
  fill-count assert stays 98.
- Unpinned, recorded: net −1317.04 → −1321.15; parity 0ec66a9a… →
  46a7f843…. The parity hash still moves under p3a–c through 35 entry
  order ids that follow platform sequence (F-P29b-9; tracked under
  the content-keyed order ids item).
- Condition: the EXEC reproduces 61a12456… with 98 fills; no other
  pin moves.

D-194 — Entry spread orientation (closes contracts.md:199-200; F-P29b-12).
entry_spread_ticks := s × (paying mark − valuation mark) at birth,
in the contract's units, with s = +1 for LONG and −1 for SHORT:
positive in a normal book, zero when locked, negative when crossed.
Rejected: the unsigned difference (negative for every short); the
absolute value (hides crossed books).

D-195 — birth_move is a stage-B capability (F-P30-19, -26, -27).
- contracts.md:258 makes "recompute moves" part of the step, which
  P-30 delivers. Member 11's untagged move check
  (scenarios.py:337-338) already requires correct moves wherever
  snapshots exist.
- Capability table: birth_move B (was D). birth_touch stays D (the
  frozen entry spread, P-50).
- test_m4_birth_syn_partial: green_from B. It checks birth_move only;
  a setup assertion records that the touch clause does not apply to
  its walked partials (touch_clause_cells == 0; battery.md:148-149).
- test_m4_birth_syn and test_m4_birth_real stay green_from D
  (birth_touch).
- Rejected: placeholder moves at B (contradicts the step contract;
  member 11 fails untagged, F-P30-26); birth_move kept at D (a broken
  move at B would be accepted as waiting for D).

D-196 — Partial opposite fill: FIFO lot rule (F-P30-31, F-P31-1).
- A fill opposite to an open cell that does not close it consumes the
  cell's entry lots oldest first, by entry-fill sequence, splitting a
  lot when needed.
- entry_cost_cents and size after the fill are the sums over the
  remaining lots: exact integers.
- The D-99 move identity is unchanged and uses those remaining sums.
- Episode P&L at close is the same under any lot rule, so cells still
  reconcile with the average-cost position store.
- Rejected: average cost (the remaining cost can be fractional;
  contracts.md:206 requires exact integers); whole-episode move
  (changes what stage-E gates read).

D-197 — PositionClosed.correlation_id is the closing event's id
(F-P30-32, F-P31-2):
- the fill that closes the cell, including a sign flip;
- for a close decided on a rail without a fill (END_OF_TAPE,
  contracts.md:178-182), the last usable rail event.
- Rejected: the birth fill (the entry legs are already on the
  record).

D-198 — Phase-14 standing contract (T-3).
- The standing contract is .cursor/rules/exec-guardrail.mdc, rewritten in
  place and always applied. Prompts carry only what is new.
- X0_CORE_EXEC.md and EXEC-RUNBOOK.md are phase 7 and do not bind phase 14.
- AGENTS.md's CI lines are corrected in the same rung.
- The contract changes only through its own rung.
- Spec commits (plan rows, D-entries) are the first commit on exec/<id>,
  as P-31 did (playbook v1.2, rule 8).
- Rejected: a doc named by every prompt (loaded only when named, and the
  phase-7 guardrail stays loaded); the status quo (rules restated in every
  prompt beside a stale guardrail).

D-199 — Evidence from the handoff census HC-1016 (2026-10-16).
- Its state values stand: each matched an independently recorded SHA or
  64-character hash.
- Its rule-file table named two paths that do not exist
  (out/EXEC-RUNBOOK.md, out/RUNBOOK.md; both files are in
  docs/architecture/target/).
- Any other HC-1016 fact a step relies on is re-proven verbatim in that
  step's census.
- Rejected: a full re-run (the state values were already corroborated).

D-200 — Member 2's dwell clause splits at the rail (F-P29b-3).
Operator decision 2026-10-16:
- test_m2_dwell_window_trims_in_step reads the rail. On D-87's
  construction, dwell_window_clean is false on both orientations at the
  quote after the crossed quote and true at t. green_from C; its
  failures carry CAP:dwell_window.
- test_m2_dwell_favorable_ignores_stale_cross keeps its fire and
  DWELL_NOT_CLEAN checks and moves to green_from E, where favorable_fire
  is delivered. This supersedes D-87's green_from for that node only.
- B11 is killed by both nodes.
- Rejected: moving the clause to E (production unchecked for B11 until
  E); a rail node only (loses the gate-side check at E).

D-201 — Member 9 authored (P-39). Supersedes D-91 for member 9, which
now has B rows. Operator decision 2026-10-16:
- clause 1 is exact: while a side's held price is unchanged its age
  grows by exactly the exchange time elapsed, and it is 0 at the quote
  where that price changes (contracts.md:91). Where exchange time does
  not step back, this implies the earlier wording.
- clauses 2 and 3 stand as written.
- capability rail_carry, delivered at C, tags the clause assertions. A
  rail that publishes no absent side fails UNUSABLE_SIDE.
- one broken engine per clause, each killed by its member-9 node: B15
  (age restarts on every usable quote), B16 (an absent side publishes
  the quote's own price), B17 (absent-for measured from the previous
  quote).
- synthetic nodes only. A real node waits for a measurement of
  exchange-time order and absence runs on the cached tape (F-P39-2).
- Rejected: the no-decrease wording (misses B15 unless an absence
  precedes an unchanged price).
- Prediction: no src change; parity constants 64 -> 64, changed 0;
  full suite +4 passed, failed and skipped unchanged; determinism
  unchanged; at stage B the four new nodes are accepted reds (reported
  passed); kill.py reports B11 and B15-B17 KILLED by their named nodes,
  every other row as before, and CONTROL 0 failures.

D-202 — Chat rollover limit 3 and the CI watch (T-4).
  - Operator decision 2026-10-17 (AskUserQuestion). The Claude chat
    rollover limit is 3 merged steps, down from 8: chat 2's rollover signs
    fired at 1-2 merged steps, and the playbook's tuning rule lowers the
    limit when signs fire before the count.
  - Cost trigger. ratio = Tests pytest seconds / Determinism pytest
    seconds, each from pytest's final summary line in the check job's log
    (steps "Tests" and "Determinism under an unpinned hash seed",
    ci.yml:192 and 199 at 8b5fff3f). Runs 38882477168, 38889681488,
    38997439535, 38999684134 and 39000597311 gave 68.28 to 73.66 (median
    73.36) while their check jobs took 547 to 949 s. A ratio above 81
    fires.
  - Timeout guard. The check job's cap is 20 minutes (ci.yml:51). A check
    job above 1080 s (90% of the cap) fires.
  - When either fires, the merge that measured it proceeds and the next
    code rung waits on a tooling census. The plan rows "point-state deep
    copy cost" and "publish cost" use this trigger.
  - Supersedes the 960 s watch rule in the ledger records of P-23b3 and
    P-23a2, and the trigger in F-P30-28.
  - ASSUMES the determinism workload (tests/determinism/, 148 tests) and
    the check runner (ubuntu-latest, Tests at -n 4) are unchanged. A rung
    that changes either re-measures the ratio in its ledger entry.
  - Rejected: raw seconds alone (runner speed moved the same tests 1.73x);
    the ratio alone (a slow runner reaches the cap at a normal ratio);
    step timestamps (whole seconds on a 7 to 13 s step).

D-203 — Rail interface prep for P-40 (P-39b).
  - Operator decisions 2026-10-17 (AskUserQuestion): P-39b, tests only,
    lands before P-40, which is src only; F-P39-1 is scheduled after P-40;
    battery.md "No build rung edits a test" covers the battery apparatus
    (members, the harness, the reference and the broken engines), so P-40
    may update non-battery tests that pin the P-10 stub's signature or
    outputs, each hunk naming the clause or decision that supersedes the
    stub. P-40's spec closure, decided the same day, is recorded as D-204
    in P-40's spec commit.
  - Why. P-40 changes two calls the platform makes on whichever rail class
    is injected: bootstrap constructs the rail with S and D (D-40), and the
    orchestrator passes the quote class from its mark path (D-62).
    ReferenceRail, the B1, B11, B15, B16 and B17 rails and the harness's
    rail wrapper accept neither, and the harness does not feed S and D to
    the platform config.
  - ReferenceRail.__init__ accepts keyword-only slippage_ticks and dwell_ns
    and ignores them; FEELIES_RAIL_DWELL_NS and FEELIES_RAIL_SLIPPAGE_TICKS
    stay its source, so a wrong harness mapping shows up as production
    diverging from the reference.
  - ReferenceRail.on_quote and the on_quote of B1, B11, B15, B16 and B17
    accept keyword-only quality and ignore it; B1 passes it to super().
  - The harness's rail wrapper forwards keyword arguments to the wrapped
    on_quote. The harness copies the two environment values (unset = 0)
    into the platform config when the config has position_rail_dwell_ns and
    position_rail_slippage_ticks; before P-40 it has neither and the config
    is unchanged.
  - Not a battery change: no member, node, broken-engine behaviour or stage
    changes. Battery and kill runs are repeated to show it.
  - Rejected: the rail classifying for itself (reverses D-62); the
    reference reading S and D from the platform config (it would trust the
    harness mapping it should check).

D-204 — Mark rail spec closure (P-40, stage C).
  - Operator decisions 2026-10-17 and 2026-10-18 (AskUserQuestion):
    dwelled_exit_mark is the worst valuation-side price the rail published
    at each quote in the window (long: minimum bid; short: maximum ask), a
    held price standing for an absent side (D-82), None while no usable
    value exists; warmed_up is true when t − first-quote ts ≥ D, in
    exchange time, the first quote of any class counting (D = 0: true from
    the first quote, D-41); an absent side publishes size 0; before any
    usable value a side's age runs from the symbol's first quote, and the
    first usable price is a change, so its age is 0 there.
  - Alignments, no new choice. A quote whose class is not VALID makes both
    sides absent, a zero size on one side included (D-62; battery.md
    member 4). The window holds every quote in (t − D, t] (D-41), so a
    crossed quote leaves it unclean (D-200).
  - Derived. Under D-62 both sides are present or absent together, so the
    worst-side, forced and dwelled marks are None exactly until the first
    usable quote. dwell_window_clean is true when every quote in the window
    is VALID and none has a feed gap, on both orientations alike.
    forced_exit_mark is worst_side_mark less S cents for long, plus S cents
    for short (D-78). Timers are exact differences of exchange timestamps,
    never clamped (D-201). Each quote trims, relative to its own t, every
    retained quote with timestamp ≤ t − D (§1 step order); where exchange
    time steps back, a trimmed quote does not return. The rail also carries
    the symbol's first-quote timestamp.
  - Interface (D-40, D-62). MarkRail takes keyword-only slippage_ticks and
    dwell_ns, which bootstrap reads from PlatformConfig
    position_rail_slippage_ticks and position_rail_dwell_ns; on_quote takes
    keyword-only quality, the class the orchestrator's mark path computed.
    src keeps one classify call site (T4). The contract's mark names are
    published as *_mark_cents and event_sequence as quote_sequence.
  - F-P40-1: battery.md's stage row C omitted member 4's six unusable-side
    nodes (green_from C); the row now names them.
  - F-P40-2: contracts.md §1 reads a feed-interruption fact from ingestion,
    but NBBOQuote carries none. The rail publishes feed_gap_before false
    until a source exists, outside P-40's row; the battery injects gaps
    through the harness wrapper.
  - Prediction: no pin moves (the APP oracle and universe runs do not build
    the rail; both fields are omitted from the config snapshot at default);
    full suite +14; the ten C nodes pass on production at C; battery
    summaries and kill rows unchanged.

D-205 — The unset-resolution digest moves with the rail (P-40).
  - Operator decision 2026-10-18 (AskUserQuestion), at P-40 gate G.
  - test_unset_resolution_matches_stub_records
    (tests/position_engine/test_scenarios.py) pins the digest of the
    records a run with FEELIES_ENGINE and FEELIES_RAIL unset produces.
    Until P-40 that run used the P-10 stub rail; the complete rail (D-204)
    changes its records, so the digest moves:
    00b7771e3c9b3718f21b313b208bf920bcf53e0c822c35fbb99be227c97eec57 ->
    a6cdfc8980963b2d02250c4dbe3222adfc561ec0b930a7de67b75d36acb497a7.
  - P-40's prediction did not list this pin. The move is its own commit,
    touching only that constant; the ledger records the deviation.

D-206 — Rail window upper edge (P-40b).
  - Operator decision 2026-10-19 (P-40b plan): at a quote stamped t the
    dwell window holds the kept quotes stamped at or before t. A kept quote
    stamped after t (exchange time stepped back in sequence order) stays
    kept and counts again once a later quote's t reaches it. Trimming is
    unchanged: each quote trims, relative to its own t, every kept quote
    stamped at or before t − D, and a trimmed quote does not return (D-204).
  - Alignment, no new choice: D-41 bounds the window at (t − D, t];
    F-P40-4 found the upper edge unenforced (mark_rail.py:223-224, 237 at
    728474cb).
  - F-P40-3 is closed without a change (operator decision 2026-10-19):
    _Book.reset has no caller found by name, but
    tests/conformance/test_reset_paths.py::test_reset_path_totality (S16)
    requires a reset path on every run-scoped class, and deleting it
    failed S16 (F-P40b-2).
  - Prediction: no pin moves (the APP oracle and universe runs do not build
    the rail; the economic pins and kill run the reference rail); the post
    capture is the pre capture plus 3 passed (T10), determinism 148; parity
    compare 64 -> 64, changed 0; battery summaries and kill rows unchanged.

D-207 — The reference rail's window follows D-41 and D-206 (P-40c).
  - Operator decisions 2026-10-20 (AskUserQuestion): P-40c next, full
    scope; the pin move below; F-P40c-3 goes to P-39c. Amended the same
    day: trace rows name reference unit tests, as
    test_trace_rows_name_functions_and_tests requires.
  - Change, a battery change under the stage-A rule (contract :123-125):
    the reference trims every row stamped at or before t − D except the
    current one, and reads its dwelled marks and dwell_window_clean from the
    kept rows stamped at or before t (D-41, D-206). B11, B15, B16 and B17
    copy the reference's window code and take the same change (B11, which
    never trims, takes only the read), so each keeps its one defect. New
    broken rails: B18 reads rows stamped after t; B19 keeps, at D = 0,
    every row stamped at t. Each is killed by a new member-2 node.
  - Nodes: test_m2_window_excludes_quotes_stamped_after_t and
    test_m2_d0_window_holds_only_the_current_quote, green_from C, feed the
    rail named by FEELIES_RAIL directly. Reference unit tests
    test_window_excludes_rows_stamped_after_t and
    test_d0_window_holds_only_the_current_row check the same two clauses
    on ReferenceRail and are the trace's tests for them. Backtest replay
    cannot step back in exchange time: its order key is
    (exchange_timestamp_ns, symbol, type rank, sequence)
    (event_resequence.py:33-43), enforced by ReplayFeed
    (replay_feed.py:90-98) and the event log (memory_event_log.py:105-112).
    This answers the order half of F-P39-2.
  - Pin move (operator, exact values), in its own commit:
    tests/position_engine/test_kill_runner.py:116
    old: assert list(REGISTRY) == [f"B{index}" for index in range(1, 18)]
    new: assert list(REGISTRY) == [f"B{index}" for index in range(1, 20)]
  - F-P40c-1 and F-P40c-2 close. F-P40c-3 (run_synthetic's tape key omits
    exchange_timestamp_ns, scenarios.py:2614-2625) goes to P-39c.
  - Prediction: no other pin moves (trial run P-40c-probe1: full suite,
    determinism and the reference battery unchanged); the post capture is
    the pre capture plus 4 passed; battery synthetic runs +2 passed and
    real runs +2 deselected, on production at C and on the reference at E;
    kill shard A 9/9, shard B 10/10, CONTROL 0 failures; parity compare
    64 -> 64, changed 0.

D-208 — Stage-hook tag check and the synthetic cache key (P-39c).
  - Operator decisions 2026-10-20 (AskUserQuestion): the run-time check,
    not a static scan; the plan.
  - Hook (F-P39-1): before a node's green_from, a failure whose CAP:<name>
    tag delivers at a stage later than green_from is a hook error naming
    D-192. D-192's rule that green_from is at least the latest stage among
    the node's tags is now checked wherever the hook sees a tag; a green
    node's tags are not scanned.
  - Cache (F-P40c-3): run_synthetic's tape key includes
    exchange_timestamp_ns, so two tapes that differ only in exchange time
    no longer share one cached run.
  - Not a battery change (D-203's sense): no member, node, broken-engine
    behaviour or stage changes. Battery and kill runs are repeated to show
    it.
  - Prediction: no pin moves; the post capture is the pre capture plus 3
    passed (h8, h9, the cache test); determinism 148; battery and kill
    unchanged; parity compare 64 -> 64, changed 0.

D-209 — Contract version 3: the mutant control by REGISTRY,
reference-battery globs, and the CI watch re-derived (T-5).
  - Operator decisions 2026-10-21 (AskUserQuestion), on the T-5 censuses at
    e8a831d7: LazyTrimRail's docstring is fixed in T-5 (F-P39c-1), and the
    kill shards and control must hold; CI's reference-battery step selects
    tests/position_engine/test_battery_m*.py and test_reference_*.py by glob
    (F-P40b-3), checked by a conformance test; CI running no kill control is
    F-T5-1, placed with F-T5-2 and F-T5-3 at T-6 after P-49; the CI-watch
    cost trigger averages two runs at three standard errors; the reference
    and sigma come from a committed run set and tools/exec/ci_watch.py.
  - Run set: docs/architecture/target/out/exec/ci_watch_runs_T-5.csv, SHA256
    57A5E6007BBEA233EDF5ACAC7D0617B8AB31ACF9A1E5519681B2E84E8B0D8881 as
    extracted: every completed pull_request run of ci.yml created on or
    after 2026-10-08 (f1c237e0, T-2), 50 runs, all eligible. Extracted by
    tools/exec/ci_watch_extract.ps1, SHA256
    EFA026CCA22047D3901A8F062E7AF20C164955937166291E2C7A428FC343D9BA, under
    the operator's gh-read authorisation of 2026-10-21. It matches all 16
    previously reported runs (T-5 census 5, Q2).
  - Within one workload (the same Tests passed count), the slope of log
    Tests seconds on log Determinism seconds is 0.967 (95% CI 0.916 to
    1.019): the ratio cancels runner speed. Its noise is sigma 0.0382 in log
    units.
  - Cost trigger. reference = geometric mean of the ratios of the 12 newest
    runs in the set; sigma = pooled within-workload standard deviation of
    log ratio, workload keyed by the Tests passed count, degrees of freedom
    = runs minus groups; threshold = reference x exp(3 sigma / sqrt(2)).
    tools/exec/ci_watch.py derive prints "reference 75.09 sigma 0.0382
    threshold 81.43 runs 50 groups 13". Every merge report prints the
    geometric mean of the PR-head and merge runs' ratios; above 81.43 fires.
  - Timeout guard. A check job above 90% of the check job's timeout-minutes
    fires: 1080 s at 20 (ci.yml:51).
  - When either fires, the merge proceeds and the next code rung waits on a
    tooling census (as D-202).
  - Old -> new: cost trigger "any single run's ratio above 81" -> "the
    two-run geometric mean above 81.43"; timeout guard "above 1080 s" ->
    "above 90% of timeout-minutes", 1080 s today. Supersedes those two
    clauses of D-202. D-202's ASSUMES clause stands; a rung that changes the
    determinism workload or the check runner re-derives the reference in a
    new D-entry.
  - The reference, sigma and threshold move only by an operator D-entry with
    exact old and new values, after a tooling census.
  - Rejected: a higher single-run literal (an arbitrary margin; at 81 a
    false fire is about 7% per rung); a runner-banded baseline (the ratio is
    runner-invariant); re-anchoring every rung (cumulative cost growth would
    never fire).
  - Prediction (pre-registered): full suite 5395 -> 5398 passed; prepush and
    CI Tests 5378 -> 5381 passed; determinism 148; no pinned literal moves;
    parity constants 64 -> 64, changed 0; kill A 9/9, B 10/10, control 0
    failures; CI's reference-battery step gains the collected nodes of
    test_battery_m9_held_price.py, test_reference_import_boundary.py and
    test_reference_rail.py, all passing.
  - ASSUMES: the Tests passed count identifies the workload; log-ratio noise
    is the same across workloads.
    TOLERABLE BECAUSE: a false fire costs one census, and the timeout guard
    protects the hard cap on its own.
    FALSIFIED BY: two fires in a row whose tooling census finds no cost
    change; or sigma re-derived on a fresh set of 50 or more runs outside
    0.025 to 0.057.
    EXPIRES WHEN: the determinism workload or the check runner changes;
    P-99.
    BLAST RADIUS: merge pacing only; no code path reads the threshold.

D-210 — Member 10 authored (P-49). Supersedes D-91 for member 10.
  - Operator decisions 2026-10-22 (AskUserQuestion), on the P-49 censuses
    and trial runs 1 and 2 at cf82b576.
  - Entry refusal (NO_PAYING_PRICE, CROSSED_AT_BIRTH, CUTOFF_ALREADY_PASSED,
    NO_SCALE_IN) leaves member 10. It is engine 9's (contracts.md §0:26,
    §6:399-405). The kill runner swaps only the engine and the rail
    (kill.py:85-93), so no broken engine for it can be killed. P-51, which
    delivers it, is not the rung that moves stage.txt to D, so the stage
    hook cannot gate a battery node for it (battery.md:357-364). P-51 tests
    refusals outside the battery and first decides how a refusal is recorded
    (F-P49-2).
  - Clauses. (1) The horizon fires on the first rail event at or past the
    deadline, by sequence, including when a gap swallowed the deadline and
    that event's exit side is unusable (contracts.md §2:264-265). (2) A
    closed cell publishes no snapshot, gate decision, requirement or second
    close (§2:155). (3) In EXITING at most one requirement is live, and a
    re-emission follows only a REJECTED ack (§2:157-161; G11, D-106). (4)
    Every opened cell closes; a cell open or EXITING at tape end closes with
    END_OF_TAPE after the last replay index (§2:177-183; §8:428-430).
  - Capability lifecycle, delivered at D by P-50, tags the clause
    assertions. green_from D. Four synthetic nodes, one per clause, in
    tests/position_engine/test_battery_m10_lifecycle.py, on one tape. Each
    NONVACUOUS requires a record only a stage-D engine produces, so at stage
    C the nodes are accepted reds.
  - Broken engines, shard B, each killed by its member-10 node: B20 (the
    horizon fires only when the exit side is usable), B21 (a closed cell
    publishes one more snapshot), B22 (finalize closes OPEN cells only).
    B9's tests start with test_m10_one_live_requirement_in_exiting, so
    member 10 is its named catcher; member 5's nodes still follow.
  - P-50 moves stage.txt to D (member 4's birth_touch node turns green
    there); member 10 goes green at P-50; P-51 and P-52 keep it green.
  - Pin: tests/position_engine/test_kill_runner.py:116 range(1, 20) ->
    range(1, 23), in its own commit, which is the rung's fail first (as
    P-39's d19950b5).
  - Findings: F-P49-1 and F-P49-4 to T-6; F-P49-2 to P-51; F-P49-3 to P-50.
  - Rejected: merging P-51 into P-50 (a larger rung that still cannot kill a
    refusal defect); one tag per clause; B9 unchanged; a real-tape node (the
    kill runner runs no real node).
  - Prediction (pre-registered): no src change; full suite 5398 -> 5402
    passed, 0 failed, 44 skipped, 3 xfailed; determinism 148; prepush and CI
    Tests 5381 -> 5385 passed; parity constants 64 -> 64, changed 0; the
    capture tools fingerprint unchanged; no pinned literal moves except the
    registry pin; at stage C the four nodes are accepted reds (NONVACUOUS);
    on the reference at E they pass; kill.py: A 9/9, B 13/13 with B9 by
    test_m10_one_live_requirement_in_exiting and B20, B21, B22 by their
    nodes, CONTROL 0 failures; the battery synthetic lists with the m10 file
    86 passed, 9 deselected at C and at E; the real lists 12 passed, 85
    deselected; the CI reference-battery step 103 -> 107 passed.
  - Trial run: P-49-probe2.diff, SHA256
    54E5064A30EB8274AEE729ADC2573DFFD3EB1F9C7C9EE86BADC1B05A58736898, 21354
    bytes, applied byte-identically in the IMPL commit.

D-211 — Contract version 4, the CI mutant control, wider doc-integrity
patterns and the run-set extract's parameters (T-6a).
  - Operator decisions 2026-10-23 and 2026-10-24 (AskUserQuestion), on T-6
    censuses 1 and 2 at d9efc876 and the T-6a trial run. T-6 splits: T-6a
    takes F-T5-1 to F-T5-5 and F-P49-4; T-6b takes F-P49-1 (the capture's
    tools fingerprint) alone, because a change to the capture tool is its
    own step (playbook, campaign setup), and F-T6a-1.
  - CI mutant control (F-T5-1). Each mutant-kill shard runs
    kill.py --shard <shard> --control after its kill step; a failure fails
    the job. tests/conformance/test_ci_mutant_control.py checks it. Trial
    run, locally: shard A 134 s, shard B 82 s; the job's timeout is 15
    minutes (ci.yml:524).
  - Battery commands (F-P49-4). The contract states them as CI runs them:
    synthetic, tests/position_engine/test_battery_m*.py and
    test_reference_*.py expanded in ordinal order, -m "not battery_real";
    real, -m battery_real from the repo root with
    FEELIES_REQUIRE_BASELINE_CACHE=1. Trial run: synthetic 107 passed, 9
    deselected at C and at E; real 12 passed, 5441 deselected at C and at E.
  - Doc integrity (F-T5-2, F-T5-3). The decision pattern matches table rows
    "| D-n |" and prose entries "D-n — "; one id in both forms is a
    duplicate. The ladder pattern matches P-, T- and S- rows with letter or
    digit suffixes. At d9efc876: 190 table and 20 prose ids, no duplicate,
    no overlap; 63 ladder ids, no duplicate.
  - Run set (F-T5-4).
    docs/architecture/target/out/exec/ci_watch_runs_T-5.csv as stored and
    checked out (eol: lf): blob
    d654a490beca2b784513f886cdc80820c0ba7c4c, SHA256
    1aa9eb45e9f267e65cd7fec5fa4351950dbf5055f51bba4b645861c605819f18, 0 CR
    bytes. D-209's 57A5E600 hash is the same content as extracted (CRLF).
    D-209 stands; this entry adds the stored form.
  - Extract parameters (F-T5-5). tools/exec/ci_watch_extract.ps1 takes
    -CreatedFrom (default 2026-10-08), -CreatedTo (default 2026-10-20,
    inclusive), -Attempt latest|first (default latest) and a required
    -OutputPath; the CSV format and CRLF endings are unchanged. With the
    defaults it reproduced T-5's run set byte for byte (50 runs, SHA256
    57A5E6007BBEA233EDF5ACAC7D0617B8AB31ACF9A1E5519681B2E84E8B0D8881) under
    the operator's gh-read authorisation of 2026-10-23. Script blob
    55ffdf70032ae690fab9bc59ddf7062bb0c804b1 ->
    3339b4d5d06ba2aa9d72228b3f5231ff1d2ac126. F-T6a-1: -Attempt accepts any
    case, and only lowercase first selects attempt 1; destination T-6b.
  - Rejected: one T-6 (its own compare would warn); a separate control job;
    explicit file lists in the contract; deferring the parameters.
  - Prediction (pre-registered): no src change; full suite 5402 -> 5406
    passed, 0 failed, 44 skipped, 3 xfailed; determinism 148; prepush and CI
    Tests 5385 -> 5389 passed; tests/conformance 224 -> 228 passed, 2
    xfailed; parity constants 64 -> 64, changed 0; the capture tools
    fingerprint unchanged (the .ps1 is outside it), so compare prints no
    warning; no pinned literal moves; kill A 9/9, B 13/13; each shard's
    control CONTROL 0 failures; the battery commands as above; the contract
    137 -> 144 lines; ci.yml 557 -> 560 lines.
  - Trial run: T-6a-probe1.diff, SHA256
    9611a15684e165c8db326335dfe023eb32f9afa11c9212956c01d95de8c3a0dd, 8566
    bytes; the IMPL tree reproduces it for the four files.

D-212 — The capture fingerprint covers baseline.py alone; -Attempt takes
exact values (T-6b).
  - Operator decisions 2026-10-24 (AskUserQuestion), on T-6b censuses 1 and
    2 at 2cfc3696 and the T-6b trial run.
  - Fingerprint (F-P49-1). tools_fingerprint hashes tools/exec/baseline.py
    alone, by relative path and then bytes as before; the result keeps its
    shape {sha256, files} and compare is unchanged. A capture runs git, uv
    run pytest -q, uv run pytest tests/determinism -q and
    tools/arch/measure.py, and no other tools/exec file; the parity
    constants and test counts come from baseline.py itself.
    tests/conformance/test_capture_fingerprint.py checks that an unrun tool
    beside baseline.py leaves the fingerprint unchanged, that an edit to
    baseline.py moves it, and that baseline.py imports only the standard
    library, so no future import escapes the fingerprint.
  - tools/arch/measure.py fills the capture's evidence block, which the
    contract's compare (--parity-only) does not read. It stays outside the
    fingerprint, as before (F-T6b-1, not scheduled).
  - -Attempt (F-T6a-1). ci_watch_extract.ps1 declares [ValidateSet('latest',
    'first', IgnoreCase = $false)], so -Attempt First fails at binding
    instead of selecting the latest attempt.
    tests/conformance/test_ci_watch_extract.py checks the declaration's
    text; no CI step or test runs PowerShell. In the trial run, Windows
    PowerShell 5.1.26100.9444 read the binding attribute as IgnoreCase True
    before the change and False after.
  - Rejected: baseline.py plus the tools/exec modules it imports (import
    parsing in the frozen tool, and no check on other imports); baseline.py
    plus tools/arch/measure.py (wider than D-211 gave T-6b); a pytest that
    runs pwsh on every run (a new dependency for the suite).
  - Prediction (pre-registered): no src change; full suite 5406 -> 5410
    passed, 0 failed, 44 skipped, 3 xfailed; determinism 148; prepush and CI
    Tests 5389 -> 5393 passed; tests/conformance 228 -> 232 passed, 2
    xfailed; at FAILFIRST the two new files give 2 failed, 2 passed; parity
    constants 64 -> 64, changed 0; tools fingerprint
    c950b6e0b292e86a05c169e4c8dc2b4f17e1ca96b917f7b3d44c465d41b3fd73, files
    4 (pre) ->
    261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
    1 (post), so compare prints the X0 D2 warning by design and the parity
    evidence rests on the CI parity oracle and the pinned-literal tests; no
    pinned literal moves; battery commands synthetic 107 passed, 9
    deselected and real 12 passed, 5445 deselected, at C and at E; kill A
    9/9, B 13/13, each shard's control CONTROL 0 failures; universe check 1
    passed; the evidence block is not predicted.
  - Trial run: T-6b-probe1.diff, SHA256
    55522e9f88c6295119f454e92be86740804aa8fd99d9cf024e2869b06e5a6313, 4645
    bytes; the IMPL tree reproduces it for the four files.

D-213 — Engine seam and stage-proofing for P-50 (T-7).
  - Operator decisions 2026-10-25 and 2026-10-26 (chat 7): T-7, tests only,
    lands before P-50 (D-203 pattern).
  - Seam. PositionEngine takes keyword-only session_bounds
    (TradingSessionBounds | None, default None), the session close fact of
    contracts.md §2:192-193 [A-11]. The reference, the broken engines that
    define __init__, and ProbeEngine accept it and ignore it. The
    reference's deadline cap is F-P50-2, scheduled before stage E.
  - Stage-proofing (battery.md amendment rule). Eight node functions, 14
    pytest ids (m3 barriers_and_deadline; m5 deadline_beyond_stop; m6 a4,
    a5 quiet, valuation_absent and paying_absent, a6 short and long)
    predate D-210. Each calls require_adverse_level first: CAP:gate_fire
    unless an ADVERSE GateDecision has drawn_level_ticks > 0 (contracts.md
    §4:360, §4:381; L2 makes a real level at least 2; the stub publishes 0).
  - Prediction: battery 107 passed, 9 deselected and 12 passed at C and E;
    the 14 ids accepted red at C with CAP:gate_fire; kill A 9/9, B 13/13,
    controls 0 failures, killers unchanged; tests + 2; parity constants
    64 -> 64, changed 0; no pinned value moves.
  - Rejected: requiring a firing gate (six under-limit A5 ids fail on the
    reference at E; T-7-probe1).

D-214 — P-50 horizon deadline (F-P49-3).
  - Operator decision 2026-10-25 (chat 7), option A.
  - horizon_deadline_ns = min(birth_fill_ts + T, session_close_ns −
    cutoff_before_close_ns) (contracts.md §2:202) with session_close_ns =
    TradingSessionBounds.resolve_for_timestamp(birth_fill_ts).rth_close_ns,
    frozen at birth. No bounds: birth_fill_ts + T (D-45). Bootstrap passes
    the bounds it resolved (D-213 seam).
  - Rejected: always birth_fill_ts + T (near the close the platform
    flatten would record exits as EXTERNAL:SAFETY, not HORIZON); the
    fallback alone now and the cap later.

D-215 — Entry spread at birth.
  - entry_spread_ticks = s × (paying − valuation) on the cell side's
    orientation of the first MarkRailUpdate for the symbol at or after the
    birth fill (the rail of the cell's first snapshot), fixed before that
    snapshot. A None mark there gives 0 (operator 2026-10-27). A cell
    closed before any rail has 0 and closed_on_stale_data True.
  - Why: battery member 4's birth-touch identity holds by construction
    only when the spread and the first move share a rail (P-50-probe1:
    -816 against -288 with the rail before the fill).

D-216 — Resolve at stage D.
  - Only HORIZON resolves (contracts.md §2:264-265, unconditional on data
    quality). The gates stay the stage-B stubs until stage E. An
    invalidation latches and does not act until P-52. triggered_paths
    lists HORIZON only.

D-217 — Exit requirement, exit legs and re-emission (G11).
  - On the deciding rail engine 13 publishes a DeRiskRequirement:
    order_id cell_id|EXIT|attempt (from 1), the side that reduces the cell,
    quantity the remaining size, reason HORIZON, source_layer POSITION.
    The cell goes EXITING. A fill whose order_id starts cell_id|EXIT| is an
    exit leg (D-76), never SIGN_FLIP; size 0 closes with the winning reason.
  - Engine 13 subscribes OrderAck (contracts.md §0 and §2 amended at
    P-50). REJECTED on the live order re-emits with attempt + 1 at the next
    rail whose valuation side is present. One live requirement at a time.

D-218 — Closing record at stage D.
  - Filled at P-50: exit_reason; triggered_paths (HORIZON, the
    forced_exit_mark at the deciding rail, trigger DEADLINE);
    proposed_price_cents (the same mark); horizon_deadline_ns;
    entry_spread_ticks; exit legs; extremes; lived_through_feed_gap;
    closed_on_stale_data (contracts.md §9:461, Q = favorable.quiet_limit_ns)
    and first_event_exit, both at the deciding rail. A None mark there
    gives no path and price None (operator 2026-10-27, as D-102).
  - Left at stage-B values until stage E: drawn_level_ticks,
    exited_on_unusable_data, stop_inside_round_trip, target_inside_round_trip.

D-219 — End of tape and extremes.
  - finalize() closes OPEN and EXITING cells END_OF_TAPE (D-84, D-102).
    Price: the valuation mark of the last rail whose valuation side was
    present; flags and correlation_id from that rail. None ever: price
    None, closed_on_stale_data True, the last rail's correlation_id. No
    requirement.
  - Extremes seed at the first CLEAN rail after birth whatever the move
    (D-79); the stub skipped a zero move (F-P50-3).

D-220 — R-SYN re-pin (P-50).
  - Operator decision 2026-10-27 (AskUserQuestion): ECONOMIC_TRADE_HASH_RSYN
    3b795e551574d0f56e5c2319acaef921137396f80baba52868434bb07201060c ->
    b62b42d2dcc8e7315ca4d75de9b6748af605a6d280ed424dac0edd9cacfd4535; the
    record count stays 29. Cause: HORIZON exits on the production
    engine's synthetic run. Its own commit, after IMPL.

D-221 — Stage D's gate (F-P50-1) and P-50's prediction.
  - battery.md's stage table and plan row P-50 named member 11 green at
    D; its nodes are green_from E with NONVACUOUS
    (test_battery_m11_audit.py:33). Stage D's gate is member 4's birth
    nodes and member 10's four nodes.
  - Prediction: full 5413 passed, 0 failed, 44 skipped, 2 xfailed (T7c
    turns from xfail to pass); determinism 148; parity constants 64 -> 64,
    changed 0; universe 1 passed; battery 107 passed, 9 deselected and 12
    passed at D and at E; the 14 D-213 ids accepted red at D with
    CAP:gate_fire; kill A 9/9, B 13/13, controls 0 failures, killers
    unchanged; prepush 5396 passed, 5 skipped, 57 deselected, 1 xfailed;
    R-SYN moves as D-220; no other pinned value moves.

D-222 — Refusal record for entry admission (F-P49-2).
  - Operator decision 2026-10-28 (AskUserQuestion): an owned alpha's refused
    entry is recorded as an Alert, severity WARNING, alert_name
    position_entry_refused. Context: symbol, strategy_id, side, intent,
    refusal_reason, rail_quote_sequence (None when the name has no rail
    yet), slice_quantity. The four reasons are tokens in
    src/feelies/core/order_admission.py beside BLOCK_*, spelled as
    contracts.md §6 names them. The no-order trace row carries the reason.
  - Evidence at 5f4f8503: the PORTFOLIO admission block records refusals
    this way (orchestrator.py:2191-2205); Alerts there are per-gate forensic
    markers, not part of the decision (:4704); backtest_report.py:272-276
    selects Alerts by name. The alert taxonomy pin replays a standalone
    fixture (test_alert_taxonomy_replay.py:28-75), so a kernel alert
    cannot move it.
  - Rejected: a new typed event (moves PINNED_PAYLOAD and the manifest
    fingerprint); RiskVerdict REJECT (engine 8's record; contracts.md §0:26
    places admission in engine 9); OrderAck REJECTED (claims a broker
    reply; corrupts backtest_report.py:182-183).

D-223 — NO_SCALE_IN basis.
  - Operator decision 2026-10-28 (AskUserQuestion): admission refuses an
    owned alpha's same-side increase when the slice quantity is non-zero on
    the order's side, or when an _active_orders entry with the same
    strategy_id, symbol and side is not terminal (FILLED, CANCELLED,
    REJECTED, EXPIRED are terminal).
  - Reason: engine 13 keeps a cell only while it is OPEN or EXITING, and
    branches on a slice update of quantity 0 (position/engine.py:63, :232 at
    5f4f8503); the kernel holds the same slice quantity. A second working
    entry order would add a fill the cell cannot refuse (D-77, A-04).
  - Rejected: slice quantity only (two working entries double an episode);
    a kernel subscription mirroring the cell; refusing SCALE_UP by intent
    (misses an ENTRY while the slice is not flat).

D-224 — P-51 interpretations, commit order and prediction.
  - Plan approved 2026-10-28 (AskUserQuestion). Owned: a strategy_id that is
    a key of bootstrap's exit_policies map, passed to the orchestrator as one
    keyword-only input. The kernel keeps the latest MarkRailUpdate per
    symbol where it publishes it, and clears that map on reset.
  - The check runs on the SIGNAL path after admission_block_reason and
    before the reversal branch, only for an order that opens or increases
    exposure: ENTRY, SCALE_UP and a reversal's entry leg. The PORTFOLIO leg
    path is unchanged.
  - Order: CROSSED_AT_BIRTH; NO_PAYING_PRICE (no rail yet for the name, or
    the order side's orientation, BUY long and SELL short, has its paying
    side absent); CUTOFF_ALREADY_PASSED; NO_SCALE_IN. Crossed is first
    because a crossed book is absent on both sides (D-62).
  - Cutoff: quote.exchange_timestamp_ns at or past the effective session
    rth_close_ns minus the policy's cutoff_before_close_ns; skipped when the
    kernel has no session bounds (synthetic runs; F-P50-2).
  - The per-reason report line stays with P-95 and P-99 (plan row P-99).
  - Commits: SPEC A, B, C; IMPL-a (tokens, input, rail map; nothing reads
    them); FAILFIRST (four reason tests fail on an assertion, two controls
    pass); IMPL-b (the check); baselines; ledger.
  - F-P51-1: on configs/bt_position_arbitrary_not_calibrated.yaml the check
    refuses 13 entries (CUTOFF_ALREADY_PASSED 1, NO_SCALE_IN 12) while
    trade-journal records (100) and PositionClosed (44) equal the base. The
    13 orders' fate at base is not traced. Destination: P-52's census.
  - Prediction (pre-registered; trial runs 1-4; P-51-probe4.diff SHA256
    CCBC8571F440BFC8BBEC08247B5B3127129110ADB3C8AD5E052D036043723ADF, 19788
    bytes): full 5413 -> 5419 passed, 0 failed, 44 skipped, 2 xfailed;
    determinism 148; parity constants 64 -> 64, changed 0; R-SYN b62b42d2
    with 29 records and 0 refusals; prepush serial 5402 passed, 5 skipped,
    57 deselected, 1 xfailed, and -n 4 5402 passed, 5 skipped, 1 xfailed;
    battery 107 passed, 9 deselected and 12 passed, at D and at E; the 14
    D-213 ids accepted red at D with CAP:gate_fire; kill A 9/9, B 13/13,
    controls 0 failures; no pinned value moves.

D-225 — Stage-proofing for P-52 (T-8).
  - Operator decisions 2026-10-31 (AskUserQuestion, chat 9): T-8, tests
    only, lands before P-52 (D-213 pattern); plan approved; E0 is the stage
    hook's verdict, not a FAILFIRST commit (no helper or seam is added).
  - Why. With P-52's trial gate (P-52-gate.diff SHA256
    0F1261A8EAE83CF5192460E238FE0069285E395BB5BBE55A24736CFAE9F71D65) a
    latched invalidation acts at stage D, and three nodes reach stage-E
    assertions: test_m5_invalidation_at_take_profit and
    test_m5_gap_through_trail_and_stop fail "M5: no close carries FAVORABLE
    and <path>"; test_m6_a2_v5 fails "A2: no suppression record on the
    injected run". The stage hook calls each red for the wrong reason
    (tests/position_engine/conftest.py:30-40, :144-146).
  - Change. Each calls require_adverse_level first, immediately after its
    run (m6: the clean run), as T-7 did (battery.md amendment rule).
  - E0 (trial in an outside-repo copy of c62acd66). Accepted reds at D:
    base, the m5 pair NONVACUOUS and test_m6_a2_v5 CAP:exit_accounting;
    with T-8, CAP:gate_fire for all three; with T-8 and P-52's plumb and
    gate diffs, CAP:gate_fire for all three; on the reference at E, 3
    passed.
  - Prediction (pre-registered; T-8-probe1.diff SHA256
    E2B88D8414A5751576D1C3F41F8DA487C8F4C166448605C4AD756F0EAB99CA77, 1803
    bytes): full 5419 passed, 0 failed, 44 skipped, 2 xfailed; determinism
    148; parity constants 64 -> 64, changed 0; universe 1 passed; prepush
    serial 5402 passed, 5 skipped, 57 deselected, 1 xfailed, and -n 4 5402
    passed, 5 skipped, 1 xfailed; battery 107 passed, 9 deselected and 12
    passed, at D and at E; accepted reds at D with CAP:gate_fire 14 -> 17;
    kill A 9/9, B 13/13 with B8 by test_m6_a2_v5, controls 0 failures; the
    battery.md blob moves (one line after :516); no pinned value moves.
  - Rejected: stage-proofing inside P-52 (a larger rung); a wider
    red_reason regex (it widens every node of the member); a FAVORABLE-only
    CAP helper (gate_fire is the stage-E capability, D-213).

D-226 — Stage-proofing test_m5_real for P-52 (T-9).
  - Operator decision 2026-11-01 (AskUserQuestion, chat 9): a separate
    tests-only rung before P-52, as T-7 and T-8 (D-213, D-225).
  - Why (F-T8-1). D-225 stage-proofed three synthetic nodes but its trial
    ran the real battery list without P-52's gate. With P-52's gate
    (P-52-gate2.diff SHA256
    83A65581C9D4FD960BBAC46F0F63268512AA8CD814443E1D1A30F68D5BAD4163),
    test_m5_real passes at stage D and the stage hook fails it: "battery
    member 5 passed before its stage E (current stage D)".
  - Change. test_m5_real calls require_adverse_level first, immediately
    after run_real() (battery.md amendment rule).
  - E0 (trial in an outside-repo copy of
    3cde1484de986b3204d8fa9a1fd2f2cc9dfb286f; the stage hook's verdict, as
    D-225). Real list at D: base, test_m5_real accepted as NONVACUOUS; with
    T-9, CAP:gate_fire; with T-9 and P-52's plumb2 and gate2 diffs,
    CAP:gate_fire; on the reference at E it passes in every case. Every
    battery list, synthetic and real, at D and at E, ran with and without
    the gate.
  - Prediction (pre-registered; T-9-probe1.diff, full index, SHA256
    5CEAF657C5C005EFE9ECA18F6880E7D5D9B6BD9723502B8ACDD89C27660028F1, 634
    bytes): full 5419 passed, 0 failed, 44 skipped, 2 xfailed; determinism
    148; parity constants 64 -> 64, changed 0; universe 1 passed; prepush
    serial 5402 passed, 5 skipped, 57 deselected, 1 xfailed, and -n 4 5402
    passed, 5 skipped, 1 xfailed; battery 107 passed, 9 deselected and 12
    passed, at D and at E; accepted CAP:gate_fire reds at D, synthetic 17
    and real 1 -> 2; kill A 9/9, B 13/13 with B8 by test_m6_a2_v5, controls
    0 failures; the battery.md blob moves (one line after the T-8 line); no
    pinned value moves.
  - Rule added: stage-proofing for a later rung runs every battery list,
    synthetic and real, with that rung's gate applied.
  - Rejected: folding the change into P-52 (mixes stage-proofing into a
    platform-wide engine rung).

D-227 — Outside-repo probes; F-P51-1 closed; P-52 census.
  - Decided by: operator, phase 14 chat 9.
  - Answer: Outside-repo probe trials are authorised (git archive into
    %USERPROFILE%\feelies-probes\P-52, scratch git, no repo writes).
    F-P51-1 closed: at base 5f4f8503 none of the 13 refused decisions became
    an order (12 resting-order guard, 1 edge-cost gate). Census: engine 13
    already latches invalidation (src/feelies/position/engine.py:198-208 at
    c62acd66); _resolve acted on HORIZON only (D-216). Real config
    bt_position_arbitrary_not_calibrated: 141 owned Signals, 7 opposite while
    OPEN, 0 FLAT, 0 while EXITING; the kernel's only owned-slice exits were 7
    reversal flatten-only legs (fcf4e335, c82c2c7b, 9540abae, 4212b780,
    8ee004dd, 57b0e938, 335e03d3). R-SYN: 0 opposite or FLAT owned Signals.
  - Evidence: P-52 census (chat 9); P-52 trial 3 (chat 10).
  - Supersedes: none.

D-228 — How P-52 is validated.
  - Decided by: operator, phase 14 chat 9.
  - Answer: fail-first engine-13 intake and kernel no-order tests outside the
    battery (tests/position_engine/test_p52_invalidation_intake.py,
    tests/kernel/test_p52_owned_exit.py). Member 5 stays green_from E
    (battery.md :195, :201); member 10 stays green.
  - Evidence: plan row P-52.
  - Supersedes: none.

D-229 — Owned exit and reverse intents at the kernel.
  - Decided by: operator, phase 14 chat 9; reversal clause 2026-11-02.
  - Answer: owned EXIT, REVERSE_LONG_TO_SHORT and REVERSE_SHORT_TO_LONG intents
    go to _finish_no_order with token OWNED_EXIT_BY_ENGINE
    (src/feelies/core/order_admission.py), trace reason only, no Alert, placed
    immediately before the D-222/D-223/D-224 refusal block. An owned REVERSE
    opens no opposite position; the next Signal from FLAT opens (on the
    alternating-signal fixture this halves closed cells, m3 200 -> 100).
  - Evidence: P-52 trial 3 E0, E1, E2.
  - Supersedes: none.

D-230 — P-51's test_owned_reduction_is_admitted under P-52.
  - Decided by: operator, phase 14 chat 9.
  - Answer: amended to P-52's rule (no order, OWNED_EXIT_BY_ENGINE trace); name
    kept for ledger traceability; _drive gained an optional trace sink.
  - Evidence: P-52 trial 3 T2.
  - Supersedes: none.

D-231 — P-52 interpretations, commit order, prediction.
  - Decided by: operator, 2026-11-02.
  - Answer: (1) The engine resolves a latched invalidation on the next OPEN
    rail; when the deadline and the latch meet on one rail HORIZON wins; the
    latch clears when acted on; EXITING ignores it; exit_reason and the
    requirement reason follow the winner; triggered_paths lists every path that
    triggered. (2) Commit order: SPEC, IMPL-a (token), FAILFIRST (tests),
    IMPL-b (engine and kernel gate), baselines, ledger. (3) Prediction:

```
PREDICTION (already recorded in D-231 by S1; never change it)
Changes:
- tests: full 5419 -> 5427 passed (0 failed, 44 skipped, 2 xfailed);
  prepush 5402 -> 5410 serial and -n 4 (5 skipped, 1 xfailed);
  tests/position_engine 286 -> 291.
- battery synthetic D, same 23 red ids and same prefix tally; messages change
  on exactly four:
  test_m3_barriers_only "CAP:conservation: m3_barriers closed cells 100 < 200"
  test_m3_barriers_swapped "CAP:conservation: m3_barriers_swapped closed cells 100 < 200"
  test_m3_band_draw "CAP:conservation: m3_band closed cells 100 < 200"
  test_m11_synthetic "CAP:audit: proposed 10028 != executable 10029 of quote 2103"
- real config (unpinned): B_HASH c78284b5… ->
  b00583c1b54cfd0b5aa33380f18d1cc17c3a65a0f26b19365f5713b58c55784f;
  100 records; 44 closed, EXTERNAL:SIGN_FLIP 7 -> INVALIDATION 7 (HORIZON 37
  unchanged); refusals CUTOFF_ALREADY_PASSED 1, NO_SCALE_IN 12 unchanged;
  OWNED_EXIT_BY_ENGINE 0 -> 7.
Holds:
- determinism 148; parity 64 constants, 0 changed; fingerprint 261f203f…,
  files 1.
- battery synthetic 107 passed / 9 deselected at D and E; real 12 at D and E;
  0 reds at E.
- synthetic D red ids and prefixes (23): CAP:gate_fire 17
  (test_m3_barriers_and_deadline, test_m5_invalidation_at_take_profit,
  test_m5_deadline_beyond_stop, test_m5_gap_through_trail_and_stop,
  test_m6_a4_gap_through, test_m6_a5_quiet[298|299|300],
  test_m6_a5_valuation_absent[299|300|301],
  test_m6_a5_paying_absent[299|300|301], test_m6_a6_short, test_m6_a6_long,
  test_m6_a2_v5); CAP:conservation 3 (the three m3 above); CAP:audit 1
  (test_m11_synthetic); CAP:favorable_fire 1
  (test_m2_dwell_favorable_ignores_stale_cross, message unchanged apart from
  a generator address); NONVACUOUS 1 (test_m11_gap_through, message
  unchanged).
- real D reds 2, messages unchanged: test_m5_real "5:CAP:gate_fire: no
  ADVERSE GateDecision with drawn_level_ticks > 0"; test_m6_real
  "6:CAP:gate_fire: A2: placement rule P found no eligible cell".
- kill A 9/9, B 13/13, controls 0; universe 1.
- R-SYN: A_HASH b62b42d2dcc8e7315ca4d75de9b6748af605a6d280ed424dac0edd9cacfd4535,
  29 records, 15 closed (HORIZON 14, END_OF_TAPE 1), no refusals, no
  owned-exit.
Mechanism: an owned opposite or FLAT Signal latches invalidation; the next
OPEN rail resolves it (HORIZON wins on a shared rail) and the engine places
the exit; the kernel finishes owned EXIT and REVERSE intents with no order,
so a reversal no longer opens the opposite cell and the kernel's own exit
legs disappear.
```

    (4) F-P52-3: check_m11_proposed falls back to the last gate outcome when an
    exit has no fire and no path rail_sequence, which names the quote after the
    deciding rail (trial 3 E3: proposed 10028 is the bid of deciding quote
    2102; the check prices 2103). Scheduled with F-P50-2 in the apparatus rung
    before stage E. (5) Assumption F-P52-4: m3's 200-close floor at stage E
    with the production engine under engine-owned reversals; stage E passes
    with the reference engine; expires when stage E is proofed.
  - Evidence: P-52 trial 3 (T2, M1-M7, E0-E3).
  - Supersedes: none.

D-232 — Apparatus rungs before P-59; T-10 probes.
  - Decided by: operator, 2026-11-03 (decision A); split carried by the
    operator's go on the T-10 trials (2026-11-03, 2026-11-04).
  - Answer: The apparatus findings land before P-59 as two rungs: T-10 closes
    F-P52-3 (member 11's deciding rail for resolve exits, tests only); T-11
    closes F-P50-2 (the reference engine's deadline cap, D-214; reference,
    trace and tests). Outside-repo probe trials for T-10 are authorised under
    %USERPROFILE%\feelies-probes\T-10 (git archive, scratch git, no repo
    writes).
  - Evidence: census C10-NEXT, T-10-C, T-10-C2 (chat 10).
  - Supersedes: none.

D-233 — T-10 interpretations, amendment, stage hook, commit order, prediction.
  - Decided by: operator, 2026-11-04.
  - Answer: (1) Amendment under battery.md's amendment rule, stated without
    results: a step publishes its snapshot before resolve and a cell leaves
    OPEN only in resolve (contracts.md §2:258-268), and gate outcomes while
    EXITING can be hold (§2:157, §2:167-168); so for a HORIZON or INVALIDATION
    close whose paths carry no rail_sequence the deciding rail is the last
    snapshot taken while OPEN. scenarios.py gains _last_open_snapshot_sequence;
    _first_triggering_gate keeps gate exits only (its last_live branch goes).
    (2) Stage hook: test_m11_synthetic claims ADVERSE among its exit reasons
    once an engine finalizes; no gate fires at stage D, so it calls
    require_adverse_level first and fails as CAP:gate_fire until stage E
    (as D-225, D-226). (3) Commit order: SPEC, FAILFIRST, HOOK, FIX,
    baselines, ledger. Diffs from feelies-probes\T-10: T-10-tests1.diff SHA256
    70A347F91EFD4AB30280150F9B86ECC3880D342F22739CD170E88CB795985ECC,
    T-10-hook2.diff F5768581E11001D4B39F836E756F72A688B76271D0708BA0F5A74EB6C90294BA,
    T-10-fix1.diff 0AC3AD0807857753F7E9F3FF885388ACEC2F41440DD90C2005D496129731BABD.
    (4) Prediction: the PREDICTION block of the T-10 EXEC prompt, verbatim:

```
PREDICTION (recorded in D-233 by S1; never change it)
Changes:
- tests: full 5427 -> 5429 passed (0 failed, 44 skipped, 2 xfailed);
  prepush 5410 -> 5412 serial and -n 4 (5 skipped, 1 xfailed);
  tests/position_engine 291 -> 293.
- battery synthetic 107 -> 109 passed, 9 deselected, at D and E; real 12
  passed at D and E, deselected 5461 -> 5463.
- synthetic D: test_m11_synthetic red changes from
  "11:CAP:audit: proposed 10028 != executable 10029 of quote 2103" to
  "11:CAP:gate_fire: no ADVERSE GateDecision with drawn_level_ticks > 0";
  tally CAP:audit 1 -> 0, CAP:gate_fire 17 -> 18.
Holds:
- synthetic D reds 23 in total; the other 22 ids and messages unchanged
  (CAP:gate_fire 17 as in D-231, CAP:conservation 3 "closed cells 100 < 200",
  CAP:favorable_fire 1, NONVACUOUS 1 test_m11_gap_through
  "no ADVERSE close in m11_gap"); passed-before-stage none.
- real D reds 2 unchanged (test_m5_real, test_m6_real, CAP:gate_fire);
  E reds 0 synthetic and real.
- determinism 148; parity 64 -> 64, 0 changed; fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1.
- kill A 9/9, B 13/13 (B5 and B6 by test_m11_synthetic), controls 0;
  universe 1.
- no src/ file changes; position-record hashes not re-measured.
Mechanism: the check now prices a resolve exit at the last OPEN snapshot,
which is the deciding rail; at stage D the production engine's INVALIDATION
closes then audit cleanly, so the hook makes the node fail on the stage-E
capability it needs (gate_fire) instead of passing early.
```

  - Evidence: T-10 trials 1 and 2 (chat 10). Closes F-P52-3.
  - Supersedes: none.

D-234 — T-11 probes.
  - Decided by: operator, 2026-11-05.
  - Answer: Outside-repo probe trials for T-11 are authorised under
    %USERPROFILE%\feelies-probes\T-11 (git archive, scratch git, no repo
    writes).
  - Evidence: T-11 trial 1 (chat 10).
  - Supersedes: none.

D-235 — T-11 interpretations, commit order, prediction.
  - Decided by: operator, 2026-11-05.
  - Answer: (1) The reference engine keeps session_bounds and freezes
    horizon_deadline_ns at birth as min(birth_fill_ts + T,
    resolve_for_timestamp(birth_fill_ts).rth_close_ns −
    cutoff_before_close_ns); without bounds birth_fill_ts + T (D-214, D-45).
    This replaces D-213's "the reference ... accept it and ignore it" for the
    reference only; broken engines and ProbeEngine still ignore it.
    (2) Synthetic runs resolve no bounds; on the real tape (APP 2026-03-26,
    T 120 s, cutoff 300 s) no reference cell is capped (trial 1 M7: 34 closes,
    0 capped), so battery outcomes do not move; the cap is proved by the
    reference contract test, not by the battery. (3) Commit order: SPEC,
    FAILFIRST, FIX, baselines, ledger. Diffs from feelies-probes\T-11:
    T-11-tests1.diff SHA256
    1961E090799C7EFF302994032A199F65C78BC9B79E5A9CC0410DD0E22B036A37,
    T-11-fix1.diff
    2CBABDF496E990B773A14745923042333600851FCC26331C25EAAAE7B68449DD.
    (4) Prediction: the PREDICTION block of the T-11 EXEC prompt, verbatim:

```
PREDICTION (recorded in D-235 by S1; never change it)
Changes:
- tests: full 5429 -> 5431 passed (0 failed, 44 skipped, 2 xfailed);
  prepush 5412 -> 5414 serial and -n 4 (5 skipped, 1 xfailed);
  tests/position_engine 293 -> 295.
- battery synthetic 109 -> 111 passed, 9 deselected, at D and E; real 12
  passed at D and E, deselected 5463 -> 5465.
Holds:
- synthetic D reds 23, same ids and messages (CAP:gate_fire 18,
  CAP:conservation 3, CAP:favorable_fire 1, NONVACUOUS 1); real D reds 2
  (test_m5_real, test_m6_real, CAP:gate_fire); E reds 0; passed-before-stage
  none.
- determinism 148; parity 64 -> 64, 0 changed; fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1.
- kill A 9/9, B 13/13, controls 0, killed-by lines unchanged; universe 1.
- M7 reference real E: 34 PositionClosed (ADVERSE 32, HORIZON 2); 0 capped
  cells.
- no src/ file changes.
Mechanism: the reference now applies D-214's cap only when session bounds
resolve; synthetic runs have none, and on the real tape no entry fills late
enough for the cap to bind, so only the two new reference tests change any
count.
```

  - Evidence: T-11 trial 1 (chat 10). Closes F-P50-2.
  - Supersedes: D-213 (the reference's session_bounds clause only).

D-236 — Outside-repo probes for P-59.
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion, 2026-11-06).
  - Answer: Outside-repo probe trials are authorised for P-59 (git archive
    of 329e4930 into %USERPROFILE%\feelies-probes\P-59, scratch git, the
    repo's .venv interpreter with PYTHONPATH on the probe, the real-data
    cache read-only, no repo writes). Trials: t1 (member 8, B23, B24), t1b
    (injected definition; member-10 run dropped), t2 (member 7, B25, full
    kill, battery gates), t2b (first-run guard order), t2c (shared guard
    run). The IMPL tree is P-59-t2c.diff, SHA256
    E75E1782611D542E63DB337A12D8701A2CD2FCC193C82BF25BDFFD7CD81FDA64,
    38914 bytes.
  - Evidence: P-59 censuses 1-8 and trials t1-t2c, all at 329e4930.
  - Supersedes: none.

D-237 — Member 8 authored (P-59). Supersedes D-91 for member 8.
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion), on P-59
    censuses 3-5 and trials t1 and t1b.
  - Battery wording unchanged. Interpretations, each stated without
    reference to results: (1) An open cell is one not CLOSED, so OPEN or
    EXITING (contracts.md §2:157, §2:172, §4:360). A cell's events are the
    rail events for its symbol from the first after its birth fill to the
    last before its PositionClosed, both inclusive, taken from the rail
    stream, not from snapshots. (2) "fire or hold" includes ESCALATION_NOOP
    while EXITING, the contract's recorded form of a fire there (§2:167-168,
    D-95). Each event needs at least one ADVERSE GateDecision. (3) A blocked
    favorable comparison is a FAVORABLE GateDecision with outcome
    suppressed; its reason is one of the six (§9:453-455). Their order and
    reason = suppressions[0] stay contract facts, not member 8's. (4) An
    injected tape is a run edited by a Fixtures injection helper
    (battery.md:19-23): hold, remove_side, remove_side_run, cross,
    force_class to a non-VALID class, or the feed-gap rail seam. excise and
    shift_from are constructions (battery.md:216). Both counts must be
    non-zero on every injected run; a zero count is NONVACUOUS.
  - Runs: member 6's synthetic runs; its real clean run and three copies.
  - Nodes, green_from E: test_m8_adverse_record and
    test_m8_favorable_reasons in test_battery_m8_records_syn.py, and their
    _real twins in test_battery_m8_records_real.py (battery_real). The
    adverse half calls require_adverse_level first (CAP:gate_fire, as
    D-213, D-225, D-226, D-233). The favorable half has no guard: the
    stage-D production stub publishes only outcome none (trial t1), so it
    fails NONVACUOUS; its real twin fails CAP:gate_fire first through member
    6's placement rule P.
  - Broken engines, shard B: B23 (the adverse gate is not evaluated while
    EXITING; its decision records outcome none) and B24 (a suppressed
    favorable decision carries a reason outside the six). B7 stays member
    6's. Member 6's synthetic runs carry 16 EXITING rail events, so member
    10's tape is not added.
  - Finding F-P59-1: no rung row writes stage.txt E, and
    require_adverse_level stops guarding once P-60 lands drawn levels.
    Destination: P-60 opening design.
  - Rejected: B23 as unpublished hold decisions (member 1's gate count also
    catches it); reusing B7 (drops member 6's A5 kill); synthetic runs only;
    rewording the battery for ESCALATION_NOOP; any edited tape counting as
    injected.
  - Supersedes: D-91 for member 8.

D-238 — Member 7 authored (P-59). Supersedes D-91 for member 7.
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion), on P-59
    censuses 5-7 and trials t2, t2b and t2c.
  - Battery wording unchanged. Comparison unit: a population-stable
    configuration. Signals every 60 s (horizon_seconds 30, odd boundaries,
    alternating), T 50 s, fees 0, each tape ending at least 55 s after its
    last signal. Every cell closes FAVORABLE, ADVERSE or HORIZON before the
    next signal, so every setting has the same cells; the population is
    checked.
  - Clauses: D, the FAVORABLE count is non-increasing (a longer window
    contains the shorter). Give-back, the FAVORABLE count is
    non-increasing, the total is constant and every other exit is ADVERSE
    or HORIZON. S, the integer sum of §9 results is non-increasing from
    S 0. Band, d = result(B) - result(0) per matched cell; it fails if
    mean(d) > 4 SE (member 3's constant), with at least 200 cells.
  - S: no decision and no fill reads S in this campaign. forced_exit_mark
    is a proposed price (contracts.md §2:276-278); MARKET fills price at the
    touch (market_fill.py:254-285); stop slippage is a fee (:256-260); §9
    results exclude fees. The S results are therefore equal. Stated limit:
    an S leak into a decision is caught only when it improves the result.
  - Vacuity: NONVACUOUS unless the knob reaches its first consumer (S: the
    forced mark by the S step; D: dwell_window_clean or warmed_up;
    give-back: reference_ticks; band: drawn_level_ticks); also at least one
    FAVORABLE exit at D 0 and at k 0.5, and 200 closed cells per band run.
  - Settings and seeds, fixed before any run: S {0, 1, 2, 4}; D {0, 1, 3,
    10} s, on a seed-29 tape of 30 300 quotes with a crossed quote at each
    index i >= 25 with i mod 50 = 25; give-back k {0.5, 1, 1.5, 2}, trailing
    form, archetype informed_flow_following (loader L5), seed 31, 2-tick
    spread; band B {0, 2, 4, 8}, centre 11, lo 7, hi 15, seed 37, 120 300
    quotes. A vacuous sweep is reported, never re-seeded.
  - Guard: every node first builds the shared S 0 / D 0 run and calls
    require_adverse_level (CAP:gate_fire), so at stage D the file costs one
    run (trial t2c 15.49 s; before, 315.48 s).
  - Broken engine B25, shard B: the trailing give-back inverted,
    R = max(1, floor(spread / k)). Killed by test_m7_giveback (FAVORABLE
    30 -> 34).
  - Observation (trial t2, reference at E): band d at B 2, 4, 8 is +0.98,
    -0.36, +2.71 SE; inside the bound; not acted on.
  - Rejected: aggregate statistics on the unchanged fixture; the band clause
    as a diagnostic; a flat sweep as NONVACUOUS (a correct engine's S sweep
    is always flat); B25 as "ignore D" or "S in the adverse comparison".
  - Supersedes: D-91 for member 7.

D-239 — P-59 pin, commit order, prediction.
  - Decided by: operator, phase 14 chat 11.
  - Pin: tests/position_engine/test_kill_runner.py:116 range(1, 23) ->
    range(1, 26), in its own commit, the rung's fail first (as D-210).
  - Commit order: SPEC, PIN, IMPL (P-59-t2c.diff without its pin hunk,
    applied byte-identically), baselines, ledger.
  - Finding F-P59-2: tests/position_engine/mutants.py:1 says "B1–B14"
    (stale). Not in FILES; unscheduled.
  - Prediction (pre-registered): no src change; full suite 5431 -> 5439
    passed, 0 failed, 44 skipped, 2 xfailed (8 nodes; the full capture
    collects the real nodes); determinism 148; prepush and CI Tests
    5414 -> 5420 passed, 5 skipped, 59 deselected, 1 xfailed; parity
    constants 64 -> 64, changed 0; fingerprint unchanged; no pinned literal
    moves except the registry pin; battery synthetic 117 passed, 11
    deselected at D and E; real 14 passed, 5471 deselected at D and E;
    accepted reds at D synthetic 29 (CAP:gate_fire 23, NONVACUOUS 2,
    CAP:conservation 3, CAP:favorable_fire 1) and real 4 (CAP:gate_fire);
    at E 0; kill A 9 of 9, B 16 of 16 (B23 and B24 by member 8, B25 by
    member 7), controls 0 failures.
  - Supersedes: none.

D-240 — Contract version 5: long runs, dirty captures, network retries (T-12).
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion, 2026-11-07),
    on the T-12 censuses at 29ccbd6a.
  - Long runs: a capture, gate or other command that can outlast the
    runner's limit is started in the foreground and awaited, polled and
    never relaunched; at launch the capture file is absent and no capture
    process is live. Evidence (F-T10-1): at P-59 two background starts
    reported aborted at 02:05:48Z and 02:06:13Z, and the foreground capture
    at 02:36:26Z found baseline_pre-P-59.json already written (a capture
    runs about 30 minutes). The same dirty first capture occurred at T-6a
    (LEDGER ## T-6a DEVIATIONS), T-10, T-11 and P-52.
  - Dirty capture: moved outside the repo with its SHA256 recorded as a
    deviation and retaken once in the foreground; a second dirty capture is
    a STOP (as T-6a and T-10 did).
  - Network retries (F-T11L-1): three pushes returned at the runner's 30 s
    limit with the ref unmoved (T-11 ledger, the exec/P-59 branch, the P-59
    ledger); each was retried after ls-remote and succeeded. A retry needs
    ls-remote showing the ref unmoved and no live git process.
  - PRs stay drafts (exec-guardrail.mdc:29-30); gh pr ready runs only in the
    merge session. PRs 302-306 were drafts made ready before merge; PR 307
    was opened as a non-draft by Claude's PUSH prompt (deviation; the merge
    checks were unaffected).
  - Closes F-T10-1 and F-T11L-1. E0 none: docs and agent rules only (as
    T-4, D-202).
  - Prediction (pre-registered): no src or test change; full suite 5439
    passed, 0 failed, 44 skipped, 2 xfailed at pre and post; determinism
    148; parity constants 64 -> 64, changed 0; fingerprint unchanged;
    prepush 5420 passed, 5 skipped, 59 deselected, 1 xfailed; -n 4 5420
    passed, 5 skipped, 1 xfailed; docs tests and test_doc_integrity.py
    green with the same counts on SPEC and IMPL; universe check 1 passed.
  - Supersedes: none.

D-241 — Stage E is entered at P-62; P-60 and P-61 build their gates dark
(closes F-P59-1).
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion, 2026-11-08),
    on P-60 censuses 1-3 at d826e54c.
  - The stage hook orders "ABCDE" (conftest.py:11) and fails a node that
    passes before its green_from (conftest.py:113-118). battery.md's stage E
    is one delivery: both gates and precedence, all eleven green.
    Publishing a real drawn level at stage D would let the
    require_adverse_level guards pass, so guarded nodes would pass early.
  - Answer: P-60 lands the adverse gate and P-61 the favorable gate as pure
    functions in src/feelies/position, tested outside the battery (as
    D-228), not called by engine.py; published GateDecisions stay the
    stage-B stubs. P-62 wires both into publication and resolve, writes
    stage.txt E, and all eleven members turn green there. The Gate cells
    "+ 6, 8 (adverse half)" (P-60) and "+ 6, 8 (favorable half), 7" (P-61)
    move to P-62. green_from stays E for every node.
  - Rejected: one stage letter per rung (conftest, battery.md, every
    green_from E node, kill.py, ci.yml and the contract change first); one
    merged rung for P-60 to P-62 (one large production change with no
    intermediate check).
  - Supersedes: D-189 D3, D-237 and D-238 on the rungs where members 6, 7
    and 8 turn green (P-60, P-61 -> P-62) only.

D-242 — The P-60 trigger of content-keyed order ids is retired.
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion, 2026-11-08).
  - D-190 deferred content-keyed order ids with the trigger "before P-60's
    band draw hashes cell_id". D-191 later keyed cell_id on the birth
    fill's timestamp, not on event numbering or the universe (0/9 joint vs
    solo), and cell_id contains no order id; an id rewrite moves the parity
    hash while the fills stay put (D-180).
  - Answer: the band draw needs no order-id change. The other triggers
    stay: before any PORTFOLIO alpha; before a second hazard-enabled alpha
    on one symbol (F-P24-10). The universe check covers the published draw
    from P-62.
  - Supersedes: D-190's first trigger only.

D-243 — P-60: the adverse gate as a pure function.
  - Decided by: operator, phase 14 chat 11 (AskUserQuestion, 2026-11-08).
  - Module src/feelies/position/adverse_gate.py, standard library only
    (hashlib), integers only. drawn_level(cell_id, centre, band) =
    (centre - band // 2) + (int.from_bytes(sha256(cell_id.encode("utf-8"))
    .digest()[:8], "big") mod (band + 1)) (D-44, D-83). evaluate_adverse
    returns AdverseDecision(outcome, trigger, drawn_level_ticks,
    proposed_price_cents).
  - Interpretations: (1) BLIND first: when paying_absent_ns,
    valuation_absent_ns or quiet_ns exceeds A (strict, D-42) the outcome is
    fire with trigger BLIND, even if the level also breaches (§4:369, "fire
    unconditionally"). (2) Otherwise fire with trigger LEVEL when
    move_worst <= -L x size (§4:363); a None move_worst is absent (D-99)
    and holds. (3) proposed_price_cents is the forced_exit_mark, None when
    that mark is None; its wire form is decided at P-62. Crossed, locked
    and feed gap need no branch (§4 table).
  - Blast radius local: engine.py does not call it.
  - Tests: tests/position_engine/test_p60_adverse_gate.py, 12 ids, outside
    the battery; fail first on import.
  - Prediction (pre-registered): full suite 5439 -> 5451 passed, 0 failed,
    44 skipped, 2 xfailed; tests/position_engine 303 -> 315; prepush and CI
    Tests 5420 -> 5432 passed, 5 skipped, 59 deselected, 1 xfailed; -n 4
    5432 passed, 5 skipped, 1 xfailed; determinism 148; parity constants
    64 -> 64, changed 0; fingerprint unchanged; mypy 257 -> 258 source
    files; ruff format 815 -> 817 files; lint-imports 2 kept, 0 broken;
    battery at D: synthetic 117 passed, 11 deselected, reds 29 (same
    split); real 14 passed, 5471 -> 5483 deselected, reds 4; universe
    check 1 passed.
  - Supersedes: none.

D-244 — P-61: the favorable gate as a pure function.
  - Decided by: operator, phase 14 chat 12 (AskUserQuestion, 2026-11-09),
    on P-61 censuses 1, 2 and 2B at c7339793.
  - Module src/feelies/position/favorable_gate.py, standard library only
    (fractions, math), integers on the decision path.
    giveback_ticks(k, entry_spread_ticks) = max(1, floor(Fraction(repr(k))
    x entry_spread_ticks)) (D-83, D-101). fixed_disarmed(X,
    entry_spread_ticks, fee_round_trip_ticks) = X <= entry_spread_ticks +
    fee_round_trip_ticks (battery.md L1 runtime clause).
    evaluate_favorable returns FavorableDecision(outcome, reason,
    suppressions, form, proposed_price_cents, reference_ticks,
    reference_sequence); its mapping to GateDecision is decided at P-62.
  - Interpretations: (1) The six blocks are computed in D-43 order. If any
    fails, the outcome is suppressed, suppressions is every failing token
    in that order and reason is the first; no comparison is made
    (contracts.md §3:328, "checked before any comparison"). SYMBOL_QUIET is
    symbol_quiet_ns > Q, strict. valuation_age_ns and locked are not inputs
    (§3:330-331). (2) fixed: none when disarmed; else fire when
    move_now_cents >= X x size. (3) trailing: none while best_clean is None
    (D-79, D-100) or best_clean <= (R + round_trip_ticks) x size; else fire
    when move_now_cents <= best_clean - R x size. best_clean only rises, so
    arming needs no state. (4) A None move_now_cents gives none (D-99).
    (5) proposed_price_cents is dwelled_exit_mark always, None when that
    mark is None; its wire form is decided at P-62. (6) reference_ticks is
    X (fixed) or R (trailing); reference_sequence is None (fixed) or
    best_clean's sequence (trailing) (§3:345). (7) The inputs carry none of
    forced_exit_mark, worst_side_mark, paying_mark or the adverse decision
    (§3:348-349; battery.md:502-504). (8) The disarm is recomputed each
    event from frozen inputs; counting it (target_inside_round_trip) stays
    with the closing record (§9:476).
  - Ceiling C is out of scope: a non-None ceiling_ticks raises ValueError.
    ASSUMES no alpha wired at P-62 declares ceiling_ticks. TOLERABLE
    BECAUSE the gate is not called before P-62 and §3:339-340 gives C no
    comparison. FALSIFIED BY a loaded configuration with ceiling_ticks set.
    EXPIRES WHEN an alpha needs C; that rung amends §3 first.
  - Blast radius local: engine.py does not call it.
  - Tests: tests/position_engine/test_p61_favorable_gate.py, 27 ids,
    outside the battery; fail first on import.
  - Prediction (pre-registered): full suite 5451 -> 5478 passed, 0 failed,
    44 skipped, 2 xfailed; tests/position_engine 315 -> 342; prepush and CI
    Tests 5432 -> 5459 passed, 5 skipped, 59 deselected, 1 xfailed; -n 4
    5459 passed, 5 skipped, 1 xfailed; determinism 148; parity constants
    64 -> 64, changed 0; fingerprint unchanged; mypy 258 -> 259 source
    files; ruff format 817 -> 819 files; lint-imports 2 kept, 0 broken;
    battery at D: synthetic 117 passed, 11 deselected, reds 29 (same
    split); real 14 passed, 5483 -> 5510 deselected, reds 4; universe
    check 1 passed.
  - Supersedes: none.

D-245 — T-13: a fill leg's sequence is the fill-ack sequence; the battery
reaches a fill's quote through the ack.
  - Decided by: operator, phase 14 chat 12 (AskUserQuestion, 2026-11-10
    and 2026-11-11), on T-13 censuses 1, 2, 3 and 3B and trials t1 and t2
    at 87f4a223, and P-62 trials t1 and t2.
  - Answer: PositionFillLeg.sequence is the fill-ack sequence
    (contracts.md §2:190, §2:299). The reference engine records it so: its
    _tape_sequence goes and every method signature stays, because broken
    engines override them (B4). scenarios.fill_quote returns the pricing
    quote of the OrderAck whose sequence is the leg's, and every battery
    read of a fill's quote goes through it: _cell_born, check_a4,
    cell_economics, check_m11_gross, _alive_at_gap, displacement_identity,
    m3 _spread, m6_real _spans, m7 _result_map. audit_m11 gains gross
    (default True); the D-115 golden runs with gross=False because its
    stream has no OrderAck rows. test_scenarios cases carry OrderAck bridge
    rows; no assertion text changes.
  - Amendment (battery.md amendment rule, stated without results): the
    members read a leg's sequence as a tape quote sequence, which the
    contract does not say; §2:190 names the fill ack sequence.
  - Findings: F-P62-1 closed (the battery located cells by the leg's
    sequence as a quote sequence). F-P62-2 closed (production's small ack
    sequences are valid quote keys, so a member could read the wrong quote
    without failing). F-T13-1 open, unscheduled: require_barrier_differs
    builds a cell id from a quote sequence (D-191 keys the fill timestamp);
    harmless at band 0, its only battery use.
  - Evidence: T-13-t2.diff SHA256
    C3426D8CB133F018D749D9483D44227DA64FE337B9D9C5201054798E7625084D,
    applied byte-identically. With P-62-t1.diff (SHA256
    186B3A40CEC71B7491DDAE3E4AC077B47A846598086352659B6AAE1C8E018725) on
    top at E, production battery synthetic 117 passed, 11 deselected and
    real 14 passed, reds 0.
  - Blast radius platform-wide (battery apparatus and the reference
    engine). No production change. No fail-first commit: the failure
    appears only with P-62's wiring.
  - Prediction (pre-registered): full suite 5478 passed, 0 failed, 44
    skipped, 2 xfailed (unchanged); tests/position_engine 342; prepush and
    CI Tests 5459 passed, 5 skipped, 59 deselected, 1 xfailed; -n 4 5459
    passed, 5 skipped, 1 xfailed; determinism 148; parity constants 64 ->
    64, changed 0; fingerprint unchanged; mypy 259 source files; ruff
    format 819 files; lint-imports 2 kept, 0 broken; production battery at
    D: synthetic 117 passed, 11 deselected, reds 29 (same split); real 14
    passed, 5510 deselected, reds 4; reference battery at E: synthetic 117
    passed, 11 deselected, real 14 passed, reds 0; mutant kill A 9, B 16,
    no survivor, controls 0; universe check 1 passed.
  - Supersedes: none. P-62's design entry becomes D-246.

D-246 — P-62: both gates wired; stage E.
  - Decided by: operator, phase 14 chat 12 (AskUserQuestion, 2026-11-09 to
    2026-11-13), on P-62 censuses 1-7 and trials t1 and t2 at 87f4a223,
    after T-13 (D-245).
  - Answer: engine.py evaluates both pure gates (D-243, D-244) on every
    rail event of every open cell, OPEN and EXITING, on the one frozen
    snapshot; publishes the ADVERSE then the FAVORABLE GateDecision; then
    resolves. stage.txt is E (D-241); all eleven members are green.
  - Interpretations: (1) ADVERSE GateDecision: outcome fire or hold;
    reason is the trigger (LEVEL, BLIND) on fire or escalation, else
    empty; reference_ticks = drawn_level_ticks = L; reference_sequence 0;
    form empty; proposed price the forced_exit_mark. (2) FAVORABLE
    GateDecision: outcome fire, none or suppressed; reason and
    suppressions from the gate; reference_ticks X or R; reference_sequence
    the peak's sequence, else 0; drawn_level_ticks 0; form from the
    policy; proposed price the dwelled_exit_mark. (3) In EXITING (D-95,
    D-233, D-237) an ADVERSE fire publishes ESCALATION_NOOP when the live
    reason is HORIZON, INVALIDATION or FAVORABLE and hold when it is
    ADVERSE; a FAVORABLE fire publishes none; no order. (4) OPEN resolve:
    triggered paths in rank ADVERSE > HORIZON > INVALIDATION > FAVORABLE,
    the first wins; path prices are the forced_exit_mark, FAVORABLE's the
    dwelled_exit_mark; the close's proposed price is the worst (LONG min,
    SHORT max); with no usable mark, no paths and price None (D-218).
    triggered_paths holds the deciding event's paths only (§2:300);
    escalations stay as ESCALATION_NOOP decisions. Triggers: ADVERSE LEVEL
    or BLIND, HORIZON DEADLINE, INVALIDATION INVALIDATION, FAVORABLE FIXED
    or TRAILING. Requirement reasons ADVERSE_EXCURSION, HORIZON,
    INVALIDATION, FAVORABLE_EXCURSION (D-47). (5) Close flags:
    exited_on_unusable_data when the deciding path is ADVERSE with trigger
    BLIND; stop_inside_round_trip when L <= entry_spread_ticks +
    fee_round_trip_ticks; target_inside_round_trip when the fixed form is
    disarmed; drawn_level_ticks is L, recomputed, never stored. (6)
    GateDecision.proposed_price_cents widens to int | None (D-99; field
    names unchanged, no pin moves). AS-17 still covers the adverse
    reference_sequence and the favorable drawn_level_ticks and
    reference_sequence without a peak.
  - Operator declaration (exempt economic route, D-190; not among the 64
    parity constants): R-SYN in tests/harness/test_economic_trade_hash_pins.py,
    trade count 29 -> 30; ECONOMIC_TRADE_HASH_RSYN
    b62b42d2dcc8e7315ca4d75de9b6748af605a6d280ed424dac0edd9cacfd4535 ->
    72ee12faec3b32d4e67f66f1ede2a86eb2d19e89da3417b95ec639a64bc8f0d7.
    Mechanism: the production engine now exits cells on ADVERSE and
    FAVORABLE. Measured in P-62 trial t2; not cited as an economic
    improvement.
  - Blast radius platform-wide (wires a safety control). Engine
    independence: production sessions never opened the reference.
  - Evidence: P-62-t1.diff SHA256
    186B3A40CEC71B7491DDAE3E4AC077B47A846598086352659B6AAE1C8E018725,
    applied byte-identically; with T-13 at E, production battery
    synthetic 117 passed, 11 deselected and real 14 passed, reds 0 (T-13
    trial t2, T5).
  - Prediction (pre-registered): fail first (stage E alone) production
    battery synthetic 29 failed, 88 passed, 11 deselected; real 4 failed,
    10 passed, 5510 deselected. After wiring and the re-pin: full suite
    5478 passed, 0 failed, 44 skipped, 2 xfailed; tests/position_engine
    342; prepush and CI Tests 5459 passed, 5 skipped, 59 deselected, 1
    xfailed; -n 4 5459 passed, 5 skipped, 1 xfailed; determinism 148;
    parity constants 64 -> 64, changed 0; fingerprint unchanged; mypy 259
    source files; ruff format 819 files; lint-imports 2 kept, 0 broken;
    production battery at E: synthetic 117 passed, 11 deselected, real 14
    passed, 5510 deselected, reds 0; R-SYN 30 trades and the declared
    hash; universe check 1 passed.
  - Supersedes: none.

D-247 — Contract version 6: detached long runs, explicit blocking, capture
labels (T-14).
  - Decided by: operator, phase 14 chat 13 (2026-11-14), option A after the
    T-14p probe; on the T-14 census at 6b515db9.
  - Probe T-14p (Cursor 3.2.11, commit e9ee1339; outside the repo, under
    %USERPROFILE%\feelies-probes\T-14): a 720 s job with block_until_ms
    900000 returned on completion (720519 ms, exit 0); a 660 s job with
    block_until_ms 60000 was sent to the background at 60 s, recorded
    aborted with exit code 1, its process gone, no log or exit file
    written (F-T14-1); a 720 s job started with Start-Process completed
    with exit 0. The shell tool's default block is 30000 ms.
  - Long runs: the hot-path profile refresh, a capture, the prepush gate,
    -n 4, and any command expected over 5 minutes or of unknown length run
    detached (script, log and exit file under feelies-probes, PID printed,
    short polls until the exit file exists, never relaunched while the PID
    is alive or the exit file is absent). Supersedes D-240's long-run
    clause; its dirty-capture and network-retry clauses stand.
  - Every other command sets block_until_ms explicitly, at least twice its
    expected runtime and at most 900000 (the probed range). A command sent
    to the background is a lost run, reported verbatim, relaunched only
    after Get-CimInstance shows no copy live.
  - Capture labels: a capture retaken after a fix takes a new label
    (post-<id>-fix, then -fix2); a tracked baseline is never removed or
    overwritten to re-capture (as P-62's post-P-62-fix).
  - Closes F-T13-2; records F-T14-1. E0 none: docs and agent rules only
    (as T-12, D-240).
  - Prediction (pre-registered): no src or test change; full suite 5480
    passed, 0 failed, 44 skipped, 2 xfailed at pre and post; determinism
    148; parity constants 64 -> 64, changed 0; fingerprint unchanged;
    prepush ruff check passes, ruff format 820 files, mypy 259 source
    files, lint-imports 2 kept 0 broken, 5461 passed, 5 skipped, 59
    deselected, 1 xfailed; -n 4 5461 passed, 5 skipped, 1 xfailed; docs
    tests and test_doc_integrity.py green with the same counts on SPEC and
    IMPL; universe check 1 passed.
  - Supersedes: D-240's long-run clause only.

D-248 — CI watch re-anchored after P-62; check job timeout 25 minutes
(T-15).
  - Decided by: operator, phase 14 chat 13 (2026-11-15), on the T-15c and
    T-15c2 censuses and the T-15p2 timing probe at 1acedfb8.
  - Tooling census (D-209). D-209 fired at P-62 (mean 83.01) and T-14
    (84.11). Run ratios T-10 to T-13 ranged 63.02 to 67.99; P-62 and T-14
    gave 81.66, 84.40, 83.54, 84.69; determinism 148 throughout. Probe
    T-15p2 (local, CPython 3.12.13, -n 4, 1cecc34d against c874f845):
    per-test sum 1064.96 s -> 1261.58 s (+196.62 s);
    test_battery_m7_monotonicity.py +221.64 s (test_m7_band 0.17 s ->
    135.55 s), member 7 running in full at stage E (P-62, D-241);
    tests/harness/ +1.67 s. The cost is test apparatus, not the production
    path, and is accepted.
  - Re-anchor. Reference 75.09 -> 83.56: the geometric mean of the four
    post-P-62 run ratios (651.61 / 7.98, 945.24 / 11.20, 923.95 / 11.06,
    931.54 / 11.00). Sigma 0.0382, unchanged (D-209's run set). Threshold
    81.43 -> 90.61 = reference x exp(3 x 0.0382 / sqrt(2)). Computed with
    python in T-15; tools/exec/ci_watch.py needs 12 runs and is not used.
    tests/conformance/test_ci_watch.py keeps pinning the T-5 derivation.
  - Timeout. ci.yml check job timeout-minutes 20 -> 25 (ci.yml:51); the
    guard at 90% moves 1080 s -> 1350 s. Check jobs reached 1033 to
    1058 s. Other jobs unchanged.
  - ASSUMES: the four post-P-62 runs stand for the stage-E workload.
    TOLERABLE BECAUSE: their spread is 0.036 in log units, under one
    sigma, and a false fire costs one census.
    FALSIFIED BY: two fires in a row whose tooling census finds no cost
    change (as D-209).
    EXPIRES WHEN: 12 completed pull_request runs since the P-62 merge
    exist (re-derive with tools/exec/ci_watch.py on a new run set, under
    an operator gh-read authorisation), or P-99.
    BLAST RADIUS: merge pacing and the check job's hard limit; no code path
    reads either.
  - Records F-T15c-1 (ci_watch.py takes no flags; --help is read as a
    path), F-T15p-1 (stale worktree admin dirs that prune cannot delete),
    F-T15p-2 (member 7 cost, test_m7_band 135 s; unscheduled), F-T15p-3
    (a detached log shows stderr as NativeCommandError; the exit file
    decides).
  - E0 none: configuration, docs and agent rules only (as T-14, D-247).
  - Prediction (pre-registered): no src or test change; full suite 5480
    passed, 0 failed, 44 skipped, 2 xfailed at pre and post; determinism
    148; parity constants 64 -> 64, changed 0; fingerprint unchanged;
    prepush ruff check passes, ruff format 820 files, mypy 259 source
    files, lint-imports 2 kept 0 broken, 5461 passed, 5 skipped, 59
    deselected, 1 xfailed; -n 4 5461 passed, 5 skipped, 1 xfailed; docs
    tests, test_doc_integrity.py and tests/conformance/test_ci_*.py green
    with the same counts on SPEC and IMPL; universe check 1 passed.
  - Supersedes: D-209's reference, threshold and timeout figure only; its
    method, sigma and rules stand.

D-249 — P-95 attribution diff: amended classes, location, legacy exit reason, tests

Decided by the operator, 2026-11-19 (chat 14; options a, b, c, d as
recommended). Evidence: censuses P-95c3 and P-95c4 at ade584f9
(engine.py:209-219 and 231-275: the engine creates a cell only from a fill
and never gates an entry; bootstrap.py:750 and 1550: separate position and
signal sequence streams; orchestrator.py:2341-2352 and 2476-2490: reversal
orders carry no reason; pyproject.toml:173 and 182-196: forensics may import
only feelies.core). Supersedes the class list of evaluation.md §3 as written
before this entry.

(a) Classes. Episodes are keyed by (symbol, strategy_id, entry Signal).
SAME, EXIT_CHANGED, ENTRY_CHANGED, LEGACY_ONLY (replaces ENTRY_REFUSED),
ENGINE_ONLY, UNEXPLAINED. A one-arm entry is explained when the other arm
held a position on that key at the entry signal (reason ENGINE_IN_POSITION
or LEGACY_IN_POSITION) or a rejecting RiskVerdict with the same
correlation_id and symbol exists in the other arm (reason RISK:<verdict
reason>). Otherwise it is UNEXPLAINED. UNEXPLAINED must be empty;
non-empty is a defect. ENGINE_ONLY may be non-empty.
(b) Location. Pure core src/feelies/forensics/exit_attribution.py,
importing only feelies.core, not exported from feelies.forensics. Tests:
tests/forensics/test_exit_attribution.py (hand-built event streams) and
tests/position_engine/test_p95_exit_attribution_tape.py (one constructed
tape through run_synthetic in both arms). The real-day runner lands in P-99.
(c) Legacy exit reason: the exit order's non-empty reason; else the Signal
with the same correlation_id, symbol and strategy_id (FLAT -> SIGNAL_FLAT,
opposite direction -> SIGNAL_REVERSE); else UNATTRIBUTED (reported and
counted, not a defect); no exit fill -> END_OF_TAPE.
(d) Tests: classes exact on the hand-built streams and on the constructed
tape; the tape's expected classes and reasons are written in the test
before the implementation exists and are reviewed at the step's gate.

Pre-registered prediction (P-95):
Changes: full-suite passed rises by exactly N, where N is the number of
test ids pytest collects from files 6 and 7 (recorded at G1, before the
post capture); prepush, -n 4 and CI Tests passed rise by exactly N' = the
subset of those N that prepush selects (recorded at G1 with the reason
for any not selected); tests/position_engine count rises by the ids from
file 7; ruff format file count 820 -> 823; mypy source-file count rises by
the number of new .py files inside mypy's configured scope (scope and
expected count recorded at G1 from the config).
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped,
59 deselected, 1 xfailed; determinism 148; parity 64 constants; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; test_doc_integrity.py 13; tests/conformance/test_ci_*.py 15;
KILLED A 9, B 16; and every other field of the baseline capture.
Mechanism: one new pure module reached only by the two new test files; no
production module, config, contract or CI file is edited.

G1 values (P-95): N = 24. Pytest collects 22 ids from
tests/forensics/test_exit_attribution.py (test_same, test_exit_changed,
test_entry_changed, test_legacy_only_engine_in_position,
test_legacy_only_risk_reject, test_engine_only_legacy_in_position,
test_unexplained, test_legacy_reason_order_reason,
test_legacy_reason_signal_flat, test_legacy_reason_signal_reverse,
test_legacy_reason_unattributed, test_legacy_reason_end_of_tape,
test_zero_crossing_split, test_mae_long, test_mae_short,
test_net_after_fees, test_manifest_hash_difference_matches,
test_refuses_signal_metadata_other_than_manifest_hash,
test_refuses_signal_streams_differ,
test_refuses_opening_order_with_zero_signals,
test_refuses_opening_order_with_two_signals,
test_refuses_engine_cross_check_mismatch) and 2 ids from
tests/position_engine/test_p95_exit_attribution_tape.py
(test_tape_f_favorable_exit_changed, test_tape_h_horizon_exit_changed).
File 7 adds those 2 ids. N' = 24. Prepush selects pytest -m "not functional
and not paper_rth and not battery_real and not universe_check"
(scripts/ci_gate_expr.txt, scripts/prepush.py). None of the 24 carry those
markers, so none are excluded. mypy scope is src/feelies
(pyproject [tool.mypy] strict, no per-module ignore_errors; prepush runs
mypy src/feelies). New .py files in that scope: 1
(src/feelies/forensics/exit_attribution.py).

G1 amendment (P-95, operator, 2026-11-20). (i) Signal field equality and
the episode match key exclude Signal.metadata["manifest_hash"], which
differs between the arms by construction (removing exit_policy changes the
manifest hash); any other metadata difference still refuses. (ii) An
episode with no exit fill in an arm: holding time and maximum adverse
excursion run to that arm's last quote for the symbol; net result is
realised cash flow after fees, with no mark. (iii) The constructed-tape
test captures Signals with a test-only bus hook because run_synthetic's
Records carry none. Recorded as a standalone docs commit before the
implementation commit, not as the step branch's first commit (rule 8
position noted).

G1b amendment (P-95, operator, 2026-11-20). The constructed-tape test no
longer pins the two arms' manifest_hash values; it asserts each arm's
Signal metadata holds only manifest_hash and that the two values differ.
Reason: tests/determinism/test_parity_manifest.py rejects unregistered
module-level 64-hex constants (F-P95-5), and those values belong to the
fixture manifest, not to P-95. No attribute() expectation changes; N and N'
stay 24. Recorded as a standalone commit before the implementation commit.

G2 amendment (P-95, operator, 2026-11-21; Bugbot review comment 4651298800).
An episode is closed only when its running quantity returns to zero. An
episode whose running quantity is not zero at the arm's last quote for the
symbol, with or without partial exits, is open: its exit reason is
END_OF_TAPE in the legacy arm; its holding time and maximum adverse
excursion run to that last quote; its net result is exit proceeds minus the
episode's average entry price times the exited quantity, minus all entry and
exit fees; the remaining quantity carries no mark. This replaces G1 (ii),
which keyed the rule on "no exit fill" and so treated a partial exit as a
close.
Pre-registered prediction (P-95 fix), against baseline_post-P-95.json:
Changes: full-suite passed 5504 -> 5507; prepush, -n 4 and CI Tests passed
5485 -> 5488; total_sloc changes (direction not predicted).
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped,
59 deselected, 1 xfailed; determinism 148; parity 64 constants, changed 0;
fingerprint 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
files 1; total_files 260; n_modules 209; n_edges 718; public_symbols 641;
n_cycles 1; alphaleak 0; ruff format 823 files; mypy 260 source files;
lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: three added tests in tests/forensics/test_exit_attribution.py;
a logic change inside src/feelies/forensics/exit_attribution.py with no new
public name.

G3 amendment (P-95, operator, 2026-11-21). Maximum adverse excursion is per
share, measured against the running average entry price of the shares held
at each quote (fills with timestamp at or before the quote's timestamp are
applied first; exits leave the average unchanged): average entry price minus
bid for a long, ask minus average entry price for a short; the largest value
over the episode's quotes, floored at zero. This replaces the first-fill,
unfloored definition the P-95 implementation used, which the G2 test
test_partial_exit_open_average_cost pinned at -0.60; that literal becomes
0.00. Found at the P-95 fix report (T3 MAE line).
Pre-registered prediction (P-95 fix2), against baseline_post-P-95-fix.json:
Changes: full-suite passed 5507 -> 5509; prepush, -n 4 and CI Tests passed
5488 -> 5490; total_sloc changes (direction not predicted).
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped,
59 deselected, 1 xfailed; determinism 148; parity 64 constants, changed 0;
fingerprint 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
files 1; total_files 260; n_modules 209; n_edges 718; public_symbols 641;
n_cycles 1; alphaleak 0; ruff format 823 files; mypy 260 source files;
lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; every existing MAE expectation other than the one literal
above; and every other field of the baseline capture.
Mechanism: two added tests and one changed literal in
tests/forensics/test_exit_attribution.py; a change inside the MAE
computation of src/feelies/forensics/exit_attribution.py, no new public name.

D-250 — P-95 evidence-census delta accepted as explained

Decided by the operator, 2026-11-21 (chat 14). The P-95 prediction (D-249)
named test, ruff and mypy counts and held "every other field of the
baseline capture", but did not name the evidence-census fields a new
module moves. The post capture (BASE 2721409a) shows total_files 259 -> 260,
n_modules 208 -> 209, n_edges 717 -> 718, public_symbols 633 -> 641,
total_sloc 50406 -> 50921; n_cycles 1 and alphaleak 0 unchanged. Each delta
follows from src/feelies/forensics/exit_attribution.py alone (one module,
one import of feelies.core, eight public names). Recorded as a baseline
MISMATCH, accepted; the prediction is not amended. Future steps that add a
module or public names predict these fields explicitly.

D-252 — Attribution linkage via the signal-order trace; NO_ORDER explanations

Decided by the operator, 2026-11-22 (chat 14; all options as recommended).
Evidence: probe P-99ap on exec/P-99a at 4846c15a (8 UNEXPLAINED episodes,
each with the other arm flat, RiskVerdict ALLOW, no order, and a NO_ORDER
trace row resting_order_guard_blocked_duplicate_passive_order; the signal-61
legacy exit is a reverse exit whose order correlation_id is the quote's);
census P-96c at 34101503 (exit_attribution.py:197-230 links a live order
through the RiskVerdict at the order's timestamp, a rule absent from D-249;
388-402 legacy reason by order correlation_id; 425-432 explanations;
orchestrator.py:3419-3433 trace rows carry quote_correlation_id and
signal_sequence; pyproject.toml:173-174 allows feelies.forensics to import
feelies.kernel).
(a) P-99a is parked on exec/P-99a (4846c15a, unmerged); it is redone after
P-96 merges, on a fresh branch with its own pre-registered prediction.
(b) Linkage. ArmEvents gains signal_order_traces (default empty). When an
arm has trace rows, an order's Signal is the one whose sequence, symbol and
strategy_id equal those of the unique trace row with outcome ORDER_SUBMITTED,
quote_correlation_id equal to the order's correlation_id, and the order's
symbol and strategy_id. For an opening order, zero or several such rows, or
no such Signal, is an AttributionError (no fallback). When an arm has no
trace rows, the D-249 rule applies (the Signal with the order's
correlation_id), then the fallback the P-95 implementation used, declared
here: the Signal whose correlation_id equals that of the unique RiskVerdict
for the order's symbol at the order's timestamp_ns.
(c) Explanation of a one-arm entry, first that applies: the other arm held
a position (ENGINE_IN_POSITION / LEGACY_IN_POSITION); a REJECT RiskVerdict
in the other arm with the signal's correlation_id (RISK:<reason>); a
NO_ORDER trace row in the other arm with signal_sequence, symbol and
strategy_id equal to the signal's, first in stream order
(NO_ORDER:<its first reason>); otherwise UNEXPLAINED.
(d) Legacy exit reason: the exit order's non-empty reason; else the Signal
linked to the exit order by (b) (FLAT -> SIGNAL_FLAT, opposite direction ->
SIGNAL_REVERSE); no linked Signal -> UNATTRIBUTED; open at the arm's last
quote -> END_OF_TAPE.
(e) src/feelies/forensics/exit_attribution.py may import
feelies.kernel.signal_order_trace (amends D-249 (b), which allowed
feelies.core only).
Also recorded: F-P99a-1 (legacy arm on APP 2026-03-26: a resting passive
entry order blocked new entries for about 36 minutes, signals 71 to 89, and
filled later; passive-order lifecycle, unscheduled); F-P95m-1 (the P-95
merge report stated the CI-watch guard as 1215 s; the contract says 1350 s,
exec-guardrail.mdc:156; the count of post-P-62 pull_request runs is 7 of
12, including merge run 44913229009).
Pre-registered prediction (P-96), against the pre capture:
Changes: full-suite passed 5509 -> 5514; prepush, -n 4 and CI Tests passed
5490 -> 5495; n_edges 718 (hold); total_sloc changes (direction not
predicted).
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped,
59 deselected, 1 xfailed; determinism 148; parity 64 constants, changed 0;
fingerprint 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
files 1; total_files 260; n_modules 209; public_symbols 641; n_cycles 1;
alphaleak 0; ruff format 823 files; mypy 260 source files; lint-imports
2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; all
29 existing P-95 tests pass unchanged; and every other field of the
baseline capture.
Mechanism: one new optional ArmEvents field and the linkage, explanation
and legacy-reason rules above inside exit_attribution.py; five tests
appended to tests/forensics/test_exit_attribution.py.

E2 amendment (P-96, operator, 2026-11-23). (e) is withdrawn:
tests/conformance/test_import_contracts.py pins engine-to-kernel imports at
none (_KERNEL_IMPORT_RESIDUALS empty, line 36) and feelies.forensics is an
engine module; the full suite failed test_engine_kernel_imports_equal_pin
(F-P96-3). src/feelies/forensics/exit_attribution.py does not import
feelies.kernel; ArmEvents.signal_order_traces holds any objects with the
SignalOrderTraceRow attributes the D-252 rules read, typed by a private
structural Protocol. D-249 (b) (feelies.core only) stands again. The
prediction line "n_edges 718 -> 719" is replaced by "n_edges 718 (hold)";
this is decided before the post capture because the design changed, not
because of a measured value. Every other prediction line stands.

D-253 — P-99 split; real-day P-95 report design

Decided by the operator, 2026-11-22 (chat 14; options a, b, c, d as
recommended), restated after P-96. D-251 was drafted on the unmerged branch
exec/P-99a (4846c15a) and is not used. Evidence: censuses P-99c1 and P-99c2
at 34101503; probe P-99ap; P-96 merged at 07297212 (D-252).
(a) P-99 becomes three rungs: P-99a real-day report (local, report-only);
P-99b position oracle pinned under evaluation.md §2 (platform-wide);
P-99c campaign close.
(b) The two-arm runner lives in scripts/ (scripts/p95_attribution_report.py),
reads the local disk cache only, enables the signal-order trace and passes
each arm's trace rows to feelies.forensics.exit_attribution (D-252).
(c) The legacy arm is committed files: the fixture alpha minus exit_policy
(tests/position_engine/fixtures/sig_position_fixture_v1_legacy.alpha.yaml)
and configs/bt_position_legacy_arm.yaml, which extends
bt_position_arbitrary_not_calibrated.yaml and replaces alpha_specs only.
A drift test asserts the legacy spec equals the fixture minus exit_policy
and the legacy config differs from the arbitrary config in alpha_specs only.
(d) Both arms share the arbitrary config's platform settings, legacy stop
and trail exits off; the legacy arm exits on signals, forced flattens and
end of tape. The diff measures the exit policy alone.
The report is generated by the runner and committed as
docs/architecture/target/out/exec/P-99a_attribution_APP_2026-03-26.{md,json};
it is descriptive, one day, and not evidence of edge (evaluation.md §1).
The parked P-99a run (4846c15a, no traces) found UNEXPLAINED 8; that
report is not committed.
Pre-registered prediction (P-99a), against the pre capture:
Changes: full-suite passed rises by exactly 6 + 1 (6 = the test ids in
tests/scripts/test_p95_attribution_report.py); prepush, -n 4 and CI Tests
passed rise by the subset prepush selects (stated at S2); ruff format file
count 823 -> 823 + 2.
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped,
59 deselected, 1 xfailed; determinism 148; parity 64 constants, changed 0;
fingerprint 261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97,
files 1; total_files 260; n_modules 209; n_edges 718; public_symbols 641;
total_sloc 51019; n_cycles 1; alphaleak 0; mypy 260 source files;
lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: new files outside src/ only; no existing file's behaviour changes.

S2 values (P-99a): N 6, N' 7, M 1

D-254 — P-99b position oracle: design and pre-registration

Decided by the operator, 2026-11-24 (chat 15; options 1a-6a as recommended).
Evidence: censuses P-99b-C1, C2, C3, C4 at 49b2979f.
(1) The position oracle replays APP 2026-03-26 through
configs/bt_position_arbitrary_not_calibrated.yaml with the production engine
and pins: trade-journal fill count; net PnL (position-store realized plus
unrealized, minus the fees of every OrderAck); the trade parity hash
(compute_parity_hash); the economic trade hash (compute_economic_trade_hash);
the raw config hash (compute_config_hash on PlatformConfig.from_yaml); and the
PositionClosed stream: its count, and the SHA-256 of
json.dumps([dataclasses.asdict(e) for e in closed], sort_keys=True,
separators=(",", ":"), default=str) over the events in publication order.
(2) Its four 64-hex constants are exempt in
tests/determinism/test_parity_manifest.py _UNREGISTERED_HASH_EXEMPTIONS. The
manifest and its fingerprint are unchanged.
(3) The test is standalone and mirrors
tests/acceptance/test_backtest_app_baseline.py. It imports
_BASELINE_DATA_VERSION from that module. PositionClosed is captured by a
subscription on the orchestrator bus made inside the platform_factory wrapper.
No src/ edit.
(4) New file tests/acceptance/test_backtest_position_oracle.py. The replay
test is marked functional and runs in the parity-oracle CI job in two new
steps, PYTHONHASHSEED 0 (job env) and random. The cache-free config-hash test
is unmarked and runs in check.
(5) ECONOMIC_TRADE_HASH_RFIX and its test are unchanged.
(6) The constants are not named _BASELINE_* and the file is not added to
tools/exec/baseline.py ACCEPTANCE, so the parity compare holds; a moved pin
fails the full-suite capture and the parity-oracle job.
Under evaluation.md §2: new constants created, none moved.
Pre-registered prediction (P-99b), against the pre capture:
Changes: full-suite passed 5521 -> 5521 + 2 = 5523 (the replay test and the
config-hash test); prepush passed 5502 -> 5502 + 1 = 5503 and deselected
59 -> 59 + 1 = 60 (the replay test is functional); -n 4 and CI Tests passed
5502 -> 5502 + 1 = 5503; ruff format file count 825 -> 825 + 1 = 826.
Holds: 0 failed; 44 skipped; 2 xfailed (full); prepush 5 skipped, 1 xfailed;
determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0 (the census scans src/ only); mypy 260 source
files; lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; KILLED A 9, B 16; legacy oracle 10 / 26.61 /
ab3a2b3fa673c0cbd746a8518c03fde0ee397114ceb64ea2ce3074e1f0d7795e / economic
b6bc1db5c7c48465d186d30f8c19003e011a6b75e88f22bee239ea47a63fc839;
ECONOMIC_TRADE_HASH_RFIX
61a12456fcd669c48512f4d5e76ea29119387d2aea917aa89252e89bdbc81b36;
ECONOMIC_TRADE_HASH_RSYN
72ee12faec3b32d4e67f66f1ede2a86eb2d19e89da3417b95ec639a64bc8f0d7; and every
other field of the baseline capture.
First-run gates, fixed before the run: PositionClosed count 34 (P-99a report:
engine-side episodes 1 + 14 + 19); regime calibration source 2026-03-25 with
50636 quotes; data version equals _BASELINE_DATA_VERSION; OrderAck fees equal
position-store cumulative fees. Any miss is a STOP.
Reported, not a gate: the oracle net beside -1321.15 (sum of engine_net in the
P-99a report); a difference is explained in the ledger NOTES.
New values: fill count, net and the four hashes are read from run A
(PYTHONHASHSEED 0) and must reproduce exactly in run B (random) and run C (0).
Mechanism: one new test file, four exemption entries and two CI steps; no
src/ edit; no existing pin is computed differently.

D-255 — P-99c campaign close: design, findings disposition, contract v8

Decided by the operator, 2026-11-25 (chat 15; P-99c options 1a-6a, then
dispositions 1a and F-P23b-c 2a). Evidence: censuses P-99c-C1 to C5 at
140b2a3b; register2.csv SHA256 48079A7B...9569.
Close design: (1a) the findings register is generated, not transcribed:
docs/architecture/target/out/exec/P-99c_make_register.ps1 reads decisions.md,
the plan and LEDGER.md from "## P-00" at 140b2a3b, finds every id matching
\bF-[A-Z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)?\b, and classes each CHECK, CLOSED,
EXCEPTION or RECORD by the rules recorded in the script; the operator decides
CHECK and EXCEPTION ids only; RECORD ids are single-rung observations kept as
recorded. (2a) The standing contract stays in force until campaign 14E's
contract replaces it; version 8. (3a) D-248 is re-derived in P-99c2 with
tools/exec/ci_watch.py under an operator gh-read authorisation. (4a) PR #249
merges to main after P-99c2, by the operator. (5a) Worktree, remote-branch and
parked-branch cleanup is on campaign 14E's setup checklist; exec/P-99a is kept
as an archive tag. (6a) P-99c runs as P-99c1 (this rung) and P-99c2.
Dispositions (each CHECK and EXCEPTION id exactly once):
CLOSED (22): F-P23e-6, F-P23f-1, F-P23f-7, F-P23f-8, F-P29b-1, F-P29b-4,
F-P30-18, F-P30-19, F-P30-27, F-P49-2, F-P50-1, F-P50-3, F-P52-3, F-P39-2,
F-P50-2, F-P95-1, F-P95-2, F-P95-5, F-P96-1, F-P96-2, F-R2, F-R3.
CARRIED-PAPER-LIVE (18): F-P13b, F-P22a2h, F-P23a2-2, F-P23a2-9, F-P23b2-16,
F-P23b2-17, F-P23b3-2, F-P23c-c, F-P23c-i, F-P23e-7, F-P23f-2, F-P24-10,
F-P24-11, F-S1a, F-S1b, F-T14-1, F-T1a, F-T1c.
CARRIED-14E (10): F-P13, F-P23c-f, F-P23c-g, F-P23c-l, F-P23c-m, F-P23e-8,
F-P23e-9, F-P23f-9, F-P99a-1, F-P99b-2.
OPERATOR-POLICY (6): F-P23b2-18, F-P23g-13, F-P23g-2, F-P23g-9, F-T2-10,
F-T2-7.
BACKLOG (26): F-D1-3, F-P22a2f, F-P23b-c, F-P23b3-4, F-P23d-f, F-P23d-g,
F-P23e-4, F-P23g-14, F-P23g2-12, F-P39-1, F-P51-1, F-P52-1, F-P52-4, F-P52-5,
F-P59-2, F-P95-3, F-P95m-1, F-P96-3, F-P99b-1, F-P99b-4, F-T10-2, F-T13-1,
F-T15p-1, F-T15p-2, F-T15p-3, F-T6b-1.
ACCEPTED (20): F-D1-1, F-P13c, F-P23c-a, F-P23c-b, F-P23c-d, F-P23c-h,
F-P23c-j, F-P23e-2, F-P23e-5, F-P23f-3, F-P23f-4, F-P23f-5, F-P23f-6,
F-P23g-15, F-P23g-16, F-P23g-18, F-P23g-20, F-P23g-8, F-P99b-3, F-T10-1.
Notes: F-P23b-c (HIGH): check whether D-191 closed it. F-P96-3 and F-P99b-4:
close at P-99c2 after a repo check. F-T15p-1: campaign 14E setup checklist.
F-T2-7 and F-T2-10: close when PR #249 merges to main.
A disposition is the operator's reading of the cited register line; no id is
CLOSED unless a line in the repo states its closure.
Plan reconciliation: rows P-00, P-11a, P-11, P-12, P-13, P-15, P-16, P-20,
P-21b, P-21c, P-22a1, P-22a2f and P-23d are stamped DONE from their ledger
entries and first-parent merges (census P-99c-C3 Q2); P-22 is DONE via its
parts.
Contract: version 7 -> 8; in force until campaign 14E's contract replaces it;
cites playbook v1.3.
Pre-registered prediction (P-99c1), against the pre capture:
Changes: register counts CLOSED 34 + 22 = 56, CARRIED-14E 10,
CARRIED-PAPER-LIVE 18, OPERATOR-POLICY 6, BACKLOG 26, ACCEPTED 20, RECORD 161,
total 297.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: docs, a script that no test or tool runs, and the contract's header
text; no code path reads any of them.

BEGIN D-256
D-256 — CI watch re-derived (D-248 expired); P-99c2

Decided by the operator, 2026-11-25 (chat 15; P-99c option 3a; gh-read
authorised for this rung). Evidence: F-P99b-4 (run 12 since P-62 was
45148448927); censuses P-99b-C5 and P-99c-C1.
Method (D-209, unchanged): tools/exec/ci_watch_extract.ps1 -CreatedFrom
2026-11-14 -CreatedTo 2026-11-25 -Attempt latest, run after no pull_request
run of ci.yml was in progress or queued; output committed as
docs/architecture/target/out/exec/ci_watch_runs_P-99c2.csv; then
uv run python tools/exec/ci_watch.py derive <that csv> (window 12, z 3,
per_check 2). The printed reference, sigma and threshold replace D-248's;
the contract's threshold figure (exec-guardrail.mdc lines 155 and 157)
becomes the threshold rounded half-up to two decimals. The 1350 s guard and
the check job timeout are unchanged. Supersedes D-248's reference and
threshold; D-209's method, sigma rule and z stand.
Findings: F-P99b-4 closed by this entry. F-P96-3 closed: D-252 E2 removed the
engine-to-kernel import and test_engine_kernel_imports_equal_pin passes in
this rung's captures.
Pre-registered prediction (P-99c2), against the pre capture:
Changes: contract lines 155 and 157 carry the new threshold in place of 90.61
(value fixed by the method above, not predicted); one new CSV.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; tests/conformance/test_ci_watch.py and
test_ci_watch_extract.py green; and every other field of the baseline capture.
Mechanism: a committed CSV and contract text; no code path reads either.
Result: reference 82.87 sigma 0.0211 threshold 86.66 runs 25 groups 6 Run set: 25 runs, 2026-11-14T01:34:40Z..2026-11-25T06:54:46Z, CSV SHA256 A75DE756EB12BE71EF3027CBB85FC2808409B44CE277093FB5CD002156C9E729. Contract figure: 86.66.
END D-256

BEGIN D-257
D-257 — PR #249 unresolved Bugbot threads dispositioned; P-99d

Decided by the operator, 2026-11-26 (chat 16; approved as recommended).
Evidence: PR249-M blocked at gate G2 (Cursor Bugbot neutral on e5629ed1: no
new issues, 5 previously reported issues unresolved); censuses C16-2, C16-3.
Dispositions, by PR #249 review-thread discussion id (all Medium):
- r4133884594 (2026-09-29; mutant-kill also runs on workflow_dispatch,
  .github/workflows/ci.yml line 533, from 82953f6a): ACCEPTED as F-C16-2.
  CI cost only: dispatched runs also run both mutant-kill shards. No
  correctness or parity effect.
- r4277909399 (2026-10-15; partial exits leave stale entry cost): CLOSED,
  fixed by 08960bebc31213ad5fbe78d561bbd2736e483b18 (P-31, D-196 FIFO lot
  rule); exit-order path a53a62e911810348a73dba31dbe650e6215e160f (P-50).
- r4301161738 (2026-10-17; member 9 omitted from the CI battery): CLOSED,
  fixed by af4d98c21a185c7fe928671cae42093f0ee77132 (T-5; the
  reference-battery job runs tests/position_engine/test_battery_m*.py).
- r4653060126 (2026-11-21; legacy exit reason misses orchestrator signal
  exits): CLOSED, fixed by 8c786de8879994e8cd1f91939f23cbf08039aaeb (P-96,
  D-252 trace linkage). Without traces an unmatched exit is UNATTRIBUTED,
  never a wrong reason.
- r4653060131 (2026-11-21; reject reason misses order-level risk verdicts):
  F-C16-1, CARRIED-14E. _reject_reason in
  src/feelies/forensics/exit_attribution.py matches a REJECT verdict only on
  the signal's correlation_id and symbol, so a rejection issued under an
  order's correlation id is not attributed. Attribution only; no P&L or
  parity effect.
The P-99c findings register stays the snapshot generated at 140b2a3b (D-255).
F-C16-1 and F-C16-2 are recorded here and in the P-99d ledger entry and enter
campaign 14E's register. The operator answers each thread on GitHub naming
this entry and resolves it.
Pre-registered prediction (P-99d), against the pre capture:
Changes: none in the baseline. Files: decisions.md (this entry), the plan
(one P-99d row), LEDGER.md (the P-99d entry), two new captures.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: docs text only; no code path reads these entries.
END D-257

BEGIN D-258
D-258 — main event cache primed; push CI on main restored (F-C16-3)

Decided by the operator, 2026-11-26/27 (chat 16; authorised by running each step).
Evidence: PR #249 merged to main at db472ce765ff0458414c65e791aac834c929dac0
(2026-11-26T06:41:30Z; gates G1-G5 passed on head d26fd6ea). Push run 45769966144
attempt 1 failed at "Check event cache" in check and parity oracle: the cache
feelies-eventcache-APP-2026-03-25_26-v2 existed only under refs/heads/arch/exec and
refs/pull/249/merge, and main cannot restore another branch's cache.
Done: one workflow_dispatch of ci.yml on main with allow_fetch=true (run
45919834948, success; reference battery (real) fetched APP 2026-03-25 and
2026-03-26 and saved the cache under refs/heads/main, 15624741 bytes); then a rerun
of the failed jobs of 45769966144 (attempt 2 success; check 964 s; parity oracle
502 s; both locked APP baseline replays passed).
Rule: main keeps the event cache in its own scope. A cache-key change needs one
operator-authorised dispatch on main with allow_fetch=true.
Findings: F-C16-3 opened and closed by this entry. F-T2-7 and F-T2-10 closed: PR
#249 merged.
END D-258

BEGIN D-259
D-259 — Campaign 14E data split (option C); F-C16-4

Decided by the operator, 2026-11-27 (chat 16). Evidence: censuses C16-5 (cache
inventory, 340 lines, SHA256
23ED2F1BDDE46AE98FB3A1151D7E0857E88D9B9B0B03EE8B44F56581610D628B) and C16-6 (APP
manifests, SHA256 B5A63DA461CF2C608236E31CECB87C8C0CC278E3CE293A3B328B24119117E1B9).
- Universe: APP, CROX, DIOD, ENSG, MLI, OLN, PCTY, RMBS.
- In-sample, calibration only: every cached day whose manifest has
  ingestion_health HEALTHY and event_count > 0. The list is generated from the
  manifests, never hand-picked.
- Embargo: 2026-07-23 to 2026-07-31, never used.
- Out-of-sample, evaluation only: every regular session from 2026-08-03 to
  2026-10-30 on the exchange calendar; half days kept and tagged.
- Read barrier: no out-of-sample day is fetched or read until the 14E plan fixes
  delta, the alpha and configuration set, and the configuration counter N
  (evaluation.md section 4). The fetch is its own per-run operator authorisation.
  A fetched day that is not HEALTHY with event_count > 0 is a STOP.
Reason: every cached day was fetched for earlier work and some were read with the
engine on; all cached days therefore go in-sample, and the out-of-sample block is
unseen, later in time and chosen by a date rule.
Findings: F-C16-4 (APP 2026-03-21, a Saturday: empty placeholder, event_count 0,
ingestion_health UNKNOWN, 20-byte data file) closed by the in-sample rule. The file
stays in place.
END D-259

BEGIN D-260
D-260 — Campaign 14E state files and branch

Decided by the operator, 2026-11-27 (chat 16).
- Integration branch: arch/exec. Protected branch: main.
- Plan: docs/architecture/target/out/phase14e_calibration.md (new).
- Ledger: docs/architecture/target/out/exec/LEDGER_14E.md (new), used from T-18.
  Contract version 8 binds T-16 and T-17, so their ledger entries go in LEDGER.md;
  their plan rows are in the 14E plan.
- Decisions: this file, one D-id space.
- Findings: a generated 14E register (T-18), not hand-kept.
- Contract: .cursor/rules/exec-guardrail.mdc version 9 (T-17) replaces version 8.
END D-260

BEGIN D-261
D-261 — Phase 14 cleanup executed (D-255 5a; F-C16-5)

Decided by the operator, 2026-11-27 (chat 16); run by the operator.
- Worktrees: 7 removed. The 5 with uncommitted changes were archived first as
  patches under %USERPROFILE%\feelies-probes\cleanup-14e\ (p23g wt-cap 49138 B,
  wt-g7 51040 B, wt-red 1905 B; p23g2-exec wt-patch 13168 B; wt-head's untracked
  baseline_pre-P-23g2.json copied).
- exec/P-99a: tag archive/exec-P-99a (tag object 5f20eb7c188c08b2f7552fd5602332af2865bd28,
  commit 4846c15a7d448d887291ecd9fcf2d225c8e09514) pushed; the branch deleted.
- exec/T-1-main: deleted locally and on origin (in main via PR #266).
- Every exec/* branch merged into arch/exec deleted: 74 on origin, all local.
- F-C16-5: the four submitted_order_journal-*.jsonl files moved from the event-cache
  root to %USERPROFILE%\feelies-probes\cleanup-14e\F-C16-5\. Closed.
Not touched: the operator's claude/* and refine-grok-* branches and stash@{0}.
Left: 37 orphan folders under .git\worktrees that OneDrive holds read-only (F-C16-6).
END D-261

BEGIN D-262
D-262 — Campaign 14E setup decisions; T-16

Decided by the operator, 2026-11-27 (chat 16).
- Freeze tag 14e-setup-base on arch/exec at T-16's merge commit.
- Playbook master republished as v1.4 after T-17 (rules 103-129, gated MERGE G1-G5).
- Cursor Hooks: watch until after T-18.
- Cursor Bugbot auto-fix: off (operator's dashboard check, 2026-11-27).
- Tooling review at setup, 2026-11-27: cursor.com/changelog has no entry after
  2026-11-06; candidates unchanged from chat 15.
Pre-registered prediction (T-16), against the pre capture:
Changes: none in the baseline. Files: decisions.md (D-258 to D-262), the 14E plan
(new), LEDGER_14E.md (new, header only), LEDGER.md (the T-16 entry), two new
captures.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: docs text only; no code path reads these entries.
END D-262

BEGIN D-263
D-263 - Post-T-16 dispositions; repository moved out of OneDrive

Decided by the operator, 2026-12-02 (chat 16).
(a) 160da07dec5800d87a6a237897f9528a9d43b241 ("T-16: record delayed merge
verification and freeze tag", direct to arch/exec, 2026-12-01) is accepted as
T-16's merge stamp after review in chat 16: T-16 merged 7bc3d21a (PR #322); CI
watch head 745 s ratio 83.67, merge leg run 46554704514 via PR #323 1026 s ratio
83.37, mean 83.52, not fired; freeze tag 14e-setup-base (object e0bd85a0) at
7bc3d21a.
(b) PR #323 (draft, arch/exec -> main, "Campaign 14E integration") is the
standing integration PR; merge runs on arch/exec are its pull_request runs.
F-C16-8 closed.
(c) F-C16-9 (RECORD): a ledger stamp was pushed to arch/exec from a session the
chat did not issue. Rule: stamp commits are issued only from the Claude chat.
(d) F-C16-10 closed: three files in the old checkout (pyproject.toml,
src/feelies/kernel/orchestrator.py, uv.lock) held pre-phase-14 content not made
by anyone in the loop; the diff was archived
(%USERPROFILE%\feelies-probes\C16-7\local_dirt.diff, SHA256
9B5438B3CAB972748BC66B6F7A15C7A839908082C62B6B96786AA481DB7030C3) and the files
restored.
(e) The repository moved to D:/dev/feelies: fresh clone of arch/exec at 160da07d;
local-only refs restored from a bundle (SHA256
D43771F1F409A21E8D83CFA2B90331C5ADFF2B9705A6F45E9D42D23B196FC99E), stash kept as
branch archive/stash-codebase-optimization; environment Python 3.12.13, 50
packages identical (name==version) to the old environment; determinism 148
passed. The OneDrive copy is kept untouched until T-17 merges. F-C16-6 closed.
END D-263

BEGIN D-264
D-264 - Contract version 9; nightly real battery; temp on the repository's drive

Decided by the operator, 2026-12-02 (chat 16).
- .cursor/rules/exec-guardrail.mdc version 9 replaces version 8 (D-255). It adds:
  the repository root and integration PR (D-263); the environment build and check
  (F-C16-11); temp on the repository's drive (F-C16-12); the out-of-sample read
  barrier and generated in-sample lists (D-259); the main event-cache rule
  (D-258); stamps from the chat only (D-263); the configuration counter N
  (evaluation.md section 4); merge gates G1-G5 (Bugbot neutral is a fail); the
  merge run via PR #323; PowerShell rules from chat 16. Thresholds, the rollover
  limit and the never-list otherwise carry over. Written in ASCII.
- F-C16-7 closed: the nightly dispatcher on main runs ci.yml on arch/exec without
  allow_fetch; its reference battery (real) reads cached sessions only. This is a
  standing CI authorisation; it authorises no data fetch.
- F-C16-11 closed by the Environment section.
- F-C16-12 (OPEN): tests/conformance/test_p40_rail.py builds a path with
  os.path.relpath from pytest's temp directory to configs/bt_app.yaml, which
  raises when they are on different drives (test_t2_negative_slippage_ticks,
  test_t2_negative_dwell_ns). Mitigated by TMP and TEMP set to D:\dev\tmp for
  every run (probe: 2 failed without, 2 passed with). The test fix is a later
  code rung.
- Deviation: the first issue of T-17 (SPEC 4d4aa2df, local only, deleted) took a
  pre capture that was BASELINE RED (5521 passed, 2 failed: F-C16-12), SHA256
  E8E1F07124349FA0F472868C0EB1E02A39DA99E3CCD508F6F2818E07B5B40EFE, archived in
  %USERPROFILE%\feelies-probes\T-17\runs. This entry was amended before the second
  issue ran.
Pre-registered prediction (T-17), against the pre capture:
Changes: none in the baseline. Files: decisions.md (D-263, D-264), the contract
(version 9), the 14E plan (two Open lines removed; F-C16-12 carried), LEDGER.md
(the T-17 entry), two new captures.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: docs text only; no code path reads these files (P3). Every run sets
TMP and TEMP to D:\dev\tmp.
END D-264

BEGIN D-265
D-265 - Chat 17 confirming census: STATE corrections and exec branch cleanup

Decided by the operator, 2026-12-03 (chat 17).
- The chat-17 handoff said no exec/* branches remained. The census found
  remote exec/T-16 at f0e9600f7f97f1c5e30c07108fdb8d43be05e980, remote
  exec/T-17 at 2c049e9411892e9319197483f7b5de26631f31d4, and a local
  exec/T-17; the D:/dev/feelies clone not fetched after the T-17 merge
  (local arch/exec 160da07dec5800d87a6a237897f9528a9d43b241, checkout on
  exec/T-17); and Cursor's workspace on the OneDrive checkout.
- Evidence: census C17-A and C17-B (merge-base --is-ancestor f0e9600f and
  2c049e94 into 9445f7ff both exit 0; merge tree equals step tree); GitHub
  compare 9445f7ff...f0e9600f behind, ahead_by 0, behind_by 7;
  9445f7ff...2c049e94 behind, ahead_by 0, behind_by 1.
- Answer (a): delete all three. Done by the operator 2026-12-03: git branch
  -d exec/T-17 exit 0; git push origin --delete exec/T-16 exec/T-17 exit 0;
  fetch --prune exit 0; ls-remote refs/heads/exec/* no lines; local and
  remote exec/* counts 0 and 0. Clone fast-forwarded 160da07d..9445f7ff
  (ff-only, exit 0, porcelain 0). Cursor sessions open on D:\dev\feelies
  only. Deleting the OneDrive checkout stays an open operator decision.
- The T-17 stamp 01e9351c24a73944d3ad512171778a2a02439a49 was issued from
  the chat (contract line 47); its PR #323 run 47021886418 succeeded.
- Supersedes: none.
END D-265

BEGIN D-266
D-266 - 14E findings register: method and dispositions

Decided by the operator, 2026-12-03 (chat 17).
- Method: P-14E_make_register.ps1 reads, at ref
  01e9351c24a73944d3ad512171778a2a02439a49 via git show, the P-99c register
  CSV (297 ids, D-255) and the sources after it: LEDGER.md from line 38973
  to the end, and decisions.md from "BEGIN D-256" (line 2069) to the line
  before "### D-66". It applies an explicit change list; each entry names a
  file:line at that ref and a phrase the script checks is on that line (or
  the next). It asserts that the ids scanned in those ranges equal the
  change list's scanned ids, so no new id goes unlisted. Output: the full
  register, every id with its P-99c and 14E disposition (option 2a),
  written to %USERPROFILE%\feelies-probes\T-18\ and copied into
  docs/architecture/target/out/exec/ with hashes recorded.
- Changes: F-P96-3, F-P99b-4 BACKLOG -> CLOSED (D-256). F-T2-7, F-T2-10
  OPERATOR-POLICY -> CLOSED (PR #249 merged to main). New: F-C16-1 and
  F-C16-12 CARRIED-14E; F-C16-2 ACCEPTED; F-C16-9 RECORD; F-C16-3..8,
  F-C16-10, F-C16-11 CLOSED.
- F-P23b-c (HIGH) BACKLOG -> CARRIED-14E (option 1a). D-191 keys cell_id
  and derived exit order ids only; F-P23b-c (LEDGER.md 31474-31477) is
  entry order_id from the global sequence and a drain RNG seeded by it,
  which D-191 does not address. Whether the code still does so is
  unverified. A stage-1 code census settles it before any multi-symbol
  result, since order ids from a global sequence would make a symbol's
  fills depend on universe width.
- Plan row 36 corrected: F-C16-6 and F-C16-7 closed at T-17 (LEDGER.md
  39991-39992). The 14E carried set is the 10 P-99c CARRIED-14E ids plus
  F-C16-1, F-C16-12 and F-P23b-c.
Pre-registered prediction (T-18), against the pre capture:
Changes: register counts CARRIED-14E 13, CARRIED-PAPER-LIVE 18,
OPERATOR-POLICY 4, BACKLOG 23, ACCEPTED 21, CLOSED 68, RECORD 162, total 309.
Scanned post-P-99c id set at 01e9351c = 16 ids, equal to the change list
minus F-P23b-c. Files: the 8 above.
Holds: full suite 5523 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5503
passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5503; determinism 148;
parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 826 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; and every other field of the baseline capture.
Mechanism: docs and a PowerShell script outside src/ and tests/; no code path
or test reads them. Every run sets TMP and TEMP to D:\dev\tmp.
END D-266

BEGIN D-267
D-267 - Project hooks guard; contract version 10
Decided by the operator, 2026-12-04 (chat 17).
- Probe H-P1 (D:\dev\hooks-probe, outside the repository; Cursor 3.32.25,
  Windows): the hook fired on every command; a deny blocked
  "echo HOOKPROBE-DENY"; a crashing hook blocked "echo HOOKPROBE-CRASH"
  (failClosed); allowed commands ran. "ask" is not used.
- Probe H-P3: the live runner is Windows PowerShell 5.1.26100.9444 and
  delivers the payload as one pipeline object in $input (ExpectingInput
  True, items 1, payload begins "{").
- Decision (1a, 2a, 3a): a project hook denies, in Cursor sessions, every
  git push, gh workflow run, gh run rerun, gh pr merge and gh pr ready.
  The operator pushes step branches and stamps, opens draft PRs, runs any
  authorised CI dispatch, and runs gh pr ready and gh pr merge after a
  merge session reports G1-G5 PASS.
- Limits: the hook sees only the command line it is given; a command
  inside a script file (the long-run method) is not inspected. The
  never-list binds by itself; the hook is a second layer. A hook block is
  a STOP. An empty payload or command fails closed. The hook files change
  only through their own rung, and a hook is proven through the live
  runner, with the exact file to be committed, before its change commit.
- Deviation, first issue (2026-12-04): SPEC
  7ccbd5548b0be7cb3b32de4aba5c08aa57571dce, TEST
  a17fe57df9817b76a1a456e0772655c647f9acb4, CHANGE
  9341aa3d3775826b5cca4d5fbdcb9e7903bce8b3, local only; post capture RED
  (5545 passed, 1 failed: test_bom), SHA256
  DA8D2B5CE73B0B2E696152ECD869D55036F59F79B781915FC7A5E719AFEA1CCD; pre
  capture SHA256
  269FD90F719ADF6FCA91629DDFAA905C0C82BDE68B5492AD8268C0F210A47553; both
  in %USERPROFILE%\feelies-probes\T-19\first-issue. Cause: stdin decoded
  by the console code page (936 in the capture's hidden console). Tag
  archive/exec-T-19a (object 1a66726f882252a1f0773a974d25a0a18d9b4a05).
- Deviation, second issue (2026-12-04): SPEC
  22ae46a57956acdedfe39361c76377b25ff1aa1d, TEST
  c0fee3a57deb7eb6dfd714b1018fb81c62b623d7, CHANGE
  359be7275ee1a31dc379172caf80f93c02e3b4b2, BASE
  22a4be4b9cc86cc68fc9a46dd6aab813b2cef176, LEDGER
  c45bf295d4fe2d02fa570a2e1f2398ad6ee79e44, local only; captures GREEN,
  but probe H-P2 showed the guard failed open under the live runner: it
  read stdin bytes (none sent), lost $input inside Invoke-Expression, and
  allowed an empty command (log lines "bytes=0|bom=no|allow|" with no
  command; git push and gh pr ready ran). Tag archive/exec-T-19b (object
  287da72a63ddeed4fcdb82fed38bb25514bbf5d1).
- Verification: 25 cases in tests/scripts/test_exec_guard.py delivered as
  a pipeline object under every installed PowerShell and in a hidden
  console; the exact guard proven through the live runner (probe H-P4)
  before hooks.json is written; after the merge, a read-only session in a
  fresh Cursor window shows a denied sentinel blocked before the stamp.
- Contract version 10: Hooks section; push, PR and merge moved to the
  operator; dispatch by the operator; playbook v1.4 reference.
- Supersedes: none.
Pre-registered prediction (T-19), against the pre capture:
Changes: full suite 5523 -> 5548 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5503 -> 5528 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5503 -> 5528; ruff format 826 -> 827 files; contract version 9 -> 10.
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; every other
field of the baseline capture.
Mechanism: a test file and a PowerShell hook outside src/; no production
code path reads them. Every run sets TMP and TEMP to D:\dev\tmp.
END D-267

BEGIN D-268
D-268 - T-19 Bugbot findings fixed in the rung
Decided by the operator, 2026-12-04 (chat 17).
- PR #326 merge gate T-19-M: G2 FAIL (Bugbot neutral, 2 findings), G3 FAIL
  (cursor[bot] review), G5 FAIL (2 unresolved threads); G1 and G4 PASS
  (run 47336968227, check 749 s, Tests 5528 passed, ratio 81.89).
- B1 (High, thread 4800016243): quoted and wrapped forms bypassed the
  start-anchored matcher; contract line 230's cmd /c advice makes the
  wrapper form likely. Fix: match on the command with quotes and
  backticks removed, anywhere in the string. Cost: a command whose text
  contains the denied words in a message is denied (safe direction).
- B2 (Medium, thread 4800016272): a logging error threw before the output
  and failClosed blocked allowed commands. Fix: output first; logging in
  try/catch that cannot change the decision.
- Disposition: both fixed in T-19 (fixing commit named in the ledger and
  on each thread); the candidate guard proven through the live runner
  (probe H-P5) before it replaces .cursor/hooks/guard.ps1. Limits stay as
  D-267: the hook sees only the command line; the never-list binds by
  itself.
- Supersedes: none.
Pre-registered prediction (T-19 fix), against baseline_pre-T-19.json:
Changes: full suite 5523 -> 5553 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5503 -> 5533 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5503 -> 5533; guard cases 25 -> 30.
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 827 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; contract version 10 unchanged; hooks.json unchanged; every
other field of the baseline capture.
Mechanism: test and hook files outside src/; no production code path reads
them.
END D-268

BEGIN D-269
D-269 - T-19 guard reads quoting (Bugbot head finding fixed in the rung)
Decided by the operator, 2026-12-05 (chat 17).
- PR #326 re-gate T-19-M2 at 20a672cc: G2 FAIL (Bugbot neutral, 1
  finding), G3 FAIL (cursor[bot] review 6191512823, comment 4801745809
  on the head); G1, G4, G5 PASS (run 47362650129, check 774 s, Tests 5533
  passed, ratio 84.26).
- B3 (High, comment 4801745809): a quoted -C or -c value with whitespace
  split once quotes were stripped, and the push check missed. Fix: the
  guard tokenizes with quoting (quoted runs stay one token; separators
  ; | & ( ) split; backtick escapes; quoted tokens with whitespace are
  re-tokenized to depth 3) and checks git and gh subcommands by token,
  skipping options and their separate arguments.
- Scope: forms an honest command line uses (quotes, wrappers, paths,
  options) are covered. Deliberate evasion (aliases, variables, iex,
  encoded or runtime-built commands) is out of scope; D-267's limits
  stand.
- Disposition: fixed in T-19 (fixing commit named in the ledger and on
  the thread); candidate proven through the live runner (probe H-P6)
  before it replaces .cursor/hooks/guard.ps1.
- Supersedes: none.
Pre-registered prediction (T-19 fix 2), against baseline_pre-T-19.json:
Changes: full suite 5523 -> 5558 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5503 -> 5538 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5503 -> 5538; guard cases 30 -> 35.
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 827 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; contract version 10 unchanged; hooks.json unchanged; every
other field of the baseline capture.
Mechanism: test and hook files outside src/; no production code path reads
them.
END D-269

BEGIN D-270
D-270 - T-19 guard: line continuation, comma lists, equivalent commands
Decided by the operator, 2026-12-05 (chat 17).
- PR #326 re-gate T-19-M3 at 31e6cfdd: G2 FAIL (Bugbot neutral, 2
  findings), G3 FAIL (cursor[bot] review 6200351780, comments 4808939231
  and 4808939236 on the head), G5 FAIL (2 unresolved threads); G1, G4
  PASS (run 47475684661, check 779 s, Tests 5538 passed, ratio 83.98).
- B4 (High, 4808939231): a backtick line continuation stayed inside the
  next token (a regression from D-269; D-268's stripping had turned it
  into whitespace). B5 (High, 4808939236): comma argument lists stayed one
  token; the contract's own long-run method uses Start-Process
  -ArgumentList lists. Fix: commas split tokens outside quotes; a
  backtick before a line break is whitespace.
- Equivalent forms closed in the same rung: git send-pack, git subtree
  push, git.cmd/git.bat, and gh api calls that merge, dispatch, rerun or
  mark ready (path markers /merge, /dispatches, /rerun; GraphQL
  mergePullRequest, markPullRequestReadyForReview,
  enablePullRequestAutoMerge). Contract version 10 Hooks gains one bullet
  naming them.
- Scope unchanged from D-269: deliberate evasion (aliases, variables, iex,
  encoded or runtime-built commands) is out of scope.
- Disposition: fixed in T-19 (fixing commit named in the ledger and on
  both threads); candidate proven through the live runner (probe H-P7)
  before it replaces .cursor/hooks/guard.ps1.
- Supersedes: none.
Pre-registered prediction (T-19 fix 3), against baseline_pre-T-19.json:
Changes: full suite 5523 -> 5570 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5503 -> 5550 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5503 -> 5550; guard cases 35 -> 47; contract version 10 text gains one Hooks
bullet (version stays 10).
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 827 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; hooks.json unchanged; every other field of the baseline
capture.
Mechanism: test, hook and contract files outside src/; no production code
path reads them.
END D-270

BEGIN D-271
D-271 - T-19 guard: two comma readings, subtree push, merge paths
Decided by the operator, 2026-12-05 (chat 17), option b (fix in the rung)
over accepting the findings with a one-time gate exception.
- PR #326 re-gate T-19-M4 at a1b10e90: G2 FAIL (Bugbot neutral, 3
  findings), G3 FAIL (cursor[bot] review 6201455113, comments 4809835734,
  4809835738, 4809835746 on the head), G5 FAIL (3 unresolved threads);
  G1, G4 PASS (run 47494771310, check 1083 s, Tests 5550 passed; Tests
  974.51 s / Determinism 11.33 s; the gate report's printed ratio 37.5
  was a count ratio, not the seconds ratio).
- B6 (4809835734): subtree option arguments were read as the subcommand.
  Fix: subtree is denied when a later token in the same segment is push.
- B7 (4809835738): a comma inside a -c or -C value shifted tokens. Fix:
  two readings (commas split / commas literal); a deny in either wins.
  Cost: a command that reads as a push in only one reading is denied
  (safe direction).
- B8 (4809835746): "/merge/", "/merge?..." and "/merges" escaped an
  ends-with check. Fix: contains "/merge". Reads such as
  --jq .mergeable_state stay allowed.
- Scope unchanged from D-269/D-270: deliberate evasion is out of scope.
- Disposition: fixed in T-19 (fixing commit named in the ledger and on
  all three threads); candidate proven through the live runner (probe
  H-P8) before it replaces .cursor/hooks/guard.ps1.
- Supersedes: none.
Pre-registered prediction (T-19 fix 4), against baseline_pre-T-19.json:
Changes: full suite 5523 -> 5579 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5503 -> 5559 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5503 -> 5559; guard cases 47 -> 56.
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept 0
broken; ruff format 827 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; contract (version 10, sha256
ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd) and
hooks.json unchanged; every other field of the baseline capture.
Mechanism: test and hook files outside src/; no production code path reads
them.
END D-271

BEGIN D-272
D-272 — Chat 18 confirming census; PR #326 gate exception; sentinel; ladder

Decided by the operator: the PR #326 exception in chat 17 (2026-12-05); the
rest in chat 18 (2026-12-05 to 2026-12-06). Evidence: census C18-0 and its
Q9 regroup, all MATCH at 6f94f7d5dd38f158115d12a396b24702e7429fc3; operator
reads: git ls-remote exit 0 (arch/exec 6f94f7d5, main db472ce7, no exec/*),
PR #323 draft at head 6f94f7d5, run 47521172187 on 6f94f7d5 completed
success with reference battery (real) skipped.
- PR #326 at head 7f610e80 only: G2 (Bugbot neutral) and G3 (bot review on
  the head) accepted. F-C17-1 (subtree scan crosses newline statements,
  comment 4810783747) and F-C17-2 (merge substring denies ordinary API
  reads, comment 4810783761) are BACKLOG: over-blocking only, destination a
  later guard rung. Deviation: both threads were resolved after the merge,
  so G5 was not met at merge time. One-time; not a precedent.
- Hook sentinel: the D-267 verification ran in a fresh read-only session as
  the single command git push hooks-sentinel-none HEAD, blocked with
  "Blocked by the 14E guard (D-267): git push"; HEAD and status unchanged.
  It is the only exception to campaign rule 141 (denied command text never
  on a Cursor command line).
- Census note: the handoff's main value is the remote ref; there is no local
  main branch. Local branches archive/stash-codebase-optimization,
  claude/reverent-perlman-c3e3bf and refine-grok-repl-no-zip-parity-v2 are
  recorded, not deleted (operator decision pending).
- Ladder: rows T-20 to T-29 in phase14e_calibration.md, approved by the
  operator in chat 18 (stage-1 design: D-273 to D-276).
Pre-registered prediction (T-20), against the pre capture:
Changes: none in the baseline capture. decisions.md 2747 -> 2899 lines;
phase14e_calibration.md 54 -> 64 lines.
Holds: full suite 5579 passed, 0 failed, 44 skipped, 2 xfailed; prepush
5559 passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5559 passed;
determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; ruff format 827 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; contract (version 10, sha256
ac2e7d004e122595909dee3f731e51a9774646cb9684a32cb53e461ffd0761cd), guard.ps1
and hooks.json unchanged; every other field of the baseline capture.
Mechanism: docs text only; no code path reads these entries or plan rows.
END D-272

BEGIN D-273
D-273 — Switch-on bar item 1: the delta rule

Decided by the operator, 2026-12-06 (chat 18; points 1-4 as recommended).
Evidence: evaluation.md:164-166 at 6f94f7d5; D-259.
- Unit: basis points of entry notional per episode. Both arms share entries
  and size, so the conversion is exact.
- Interval: item 1 reads the lower bound of the two-sided 95% CI.
- Rule: delta = 0.10 x the in-sample median entry half-spread in bps,
  computed per alpha from that alpha's in-sample entries after the alpha and
  configuration set is fixed (D-274) and before any out-of-sample read, then
  frozen in the plan.
- Power gate: in-sample, with day-clustered standard errors and the expected
  out-of-sample episode count (in-sample episode rate x out-of-sample
  session count), an engine equal to legacy passes item 1 with probability
  at least 0.80. Failure is a STOP for an operator decision; delta is never
  widened.
Reason: item 1 is a non-inferiority margin. A cost-anchored margin stays
positive and stable whatever legacy's edge is; widening delta to pass would
change the bar (evaluation.md:173).
END D-273

BEGIN D-274
D-274 — Campaign 14E alpha and configuration set

Decided by the operator, 2026-12-06 (chat 18; items 1-11 as stated).
Evidence: censuses C18-2 to C18-11 at 6f94f7d5.
1 Alphas: sig_benign_midcap_v1, sig_kyle_drift_v1, sig_inventory_revert_v1,
  sig_hawkes_burst_v1. Excluded: paper_smoke_v1 (smoke, no mechanism claim),
  sig_contra_fixture_v1 (instrument, no edge claim), sig_moc_imbalance_v1
  (closing-auction entries against the engine's close cutoff; exogenous
  prior), pro_burst_revert_v1 and pro_kyle_benign_v1 (PORTFOLIO,
  decommissioned), sig_position_fixture_v1 (no decay to calibrate; stays
  the position-oracle pin).
2 Feasibility gate, in-sample: IC at the alpha's horizon_seconds positive
  with a day-clustered 95% CI excluding zero, and at least 100 entries. A
  failing alpha is dropped and recorded before any out-of-sample read; none
  passing is a STOP.
3 One configuration per alpha. Calibration is a deterministic measurement,
  never a sweep; a recalibration counts again in N (D-275).
4 Verdict per alpha; delta and the power gate are per alpha (D-273).
5 exit_policy archetype: informed_flow_following for sig_benign_midcap_v1,
  sig_kyle_drift_v1 and sig_hawkes_burst_v1; liquidity_provision with
  favorable form fixed for sig_inventory_revert_v1.
6 Legacy arm: the shipped spec with the platform stop and trail settings
  (platform.yaml:80-82). Engine arm: the shipped spec minus hazard_exit and
  safety_exit_policy, plus the calibrated exit_policy, with platform stops
  and trails 0 (alphas/SCHEMA.md L6). sig_hawkes_burst_v1's legacy arm keeps
  its hazard_exit. Generalises D-253 (c); its drift test changes with it.
7 A configuration is the alpha spec plus its shipped config's overrides and
  gates (configs/bt_sig_*.yaml), except item 9-10.
8 Universe: the eight D-259 symbols, one symbol per backtest run, pooled per
  alpha.
9-10 Routing in both arms: execution_mode market and
  position_manager_urgency_exec false. Every 14E run checks its order log;
  any non-MARKET order is a STOP. Declared exception to item 7: entries are
  taker, so the edge-cost gate admits fewer entries than the shipped
  passive_limit setup; the tested entry set is not production's.
11 Cost parity: exit cost classes come from STOP_EXIT_REASONS in
  src/feelies/execution/_fill_helpers.py (stop, hazard and engine adverse
  exits pay the stop surcharge; signal, session-flat and favorable exits do
  not). Assumption, falsified by any exit reason in a 14E run that cannot be
  placed in one of these two classes; that is a STOP.
Code evidence: orchestrator.py:2043-2048, 4635, 4670-4671, 5874-5888;
execution/position_manager.py:110-111, 143, 165-166, 172, 296;
market_fill.py:18, 149-161, 256-258; position/engine.py:42.
END D-274

BEGIN D-275
D-275 — Configuration counter N

Decided by the operator, 2026-12-06 (chat 18; rules 1-7 as recommended).
Evidence: evaluation.md:161; exec-guardrail.mdc:128-131; D-259.
1 Identity: a configuration is the hash of every chosen input (alpha spec,
  config, overrides, routing settings, calibrated exit_policy values);
  symbol and date are excluded. A rerun with the same hash adds 0.
2 Scope: every distinct configuration hash run on 14E data, both arms,
  in-sample and out-of-sample, including alphas the feasibility gate drops.
3 One campaign-wide N enters every alpha's deflated Sharpe.
4 N0: every distinct engine-on configuration hash recorded in LEDGER.md
  before 14E is counted as a starting offset, generated by a command (T-22).
5 A configuration rerun after a code change that alters its results
  (parity or attribution diff) counts as a new configuration.
6 N is frozen at the read barrier. Only configurations registered before
  the first out-of-sample read are eligible for the switch-on bar; later
  ones are counted in N and never pass it. A failed alpha needs a new
  out-of-sample window by a new decision.
7 N is generated by a command over the ledger's config-hash lines and
  written to a register file; the plan's N equals that output in every rung.
END D-275

BEGIN D-276
D-276 — F-P23b-c disposition (stage-1 code census)

Decided by the operator, 2026-12-06 (chat 18). Evidence: censuses C18-12 and
C18-13 at 6f94f7d5.
- Drain RNG half: closed. passive_limit_router.py:874-877 seeds the fill
  draw from symbol, vendor sequence number, exchange timestamp, side and
  limit price; order_id is not an input (:869-871). 14E routes market
  (D-274), so the passive router is not built (bootstrap.py:1053, 1080).
- Entry order_id half: entry ids still derive from the global sequence
  (orchestrator.py:2235-2236). They do not affect the 14E bar: P-95 matches
  episodes across arms by (symbol, strategy_id, entry Signal identity)
  (exit_attribution.py:610-611; evaluation.md:103); order_id joins fills
  within one arm only; the tool refuses when the arms' Signal streams differ
  (evaluation.md:135-136, D-249 G1).
- Disposition: F-P23b-c CARRIED-14E -> CARRIED-PAPER-LIVE, effective at the
  next register regeneration (T-21).
END D-276

BEGIN D-277
D-277 — Counter N: configuration identity and the N0 seed (amends D-275)

Decided by the operator, 2026-12-06 (chat 18). Evidence: censuses C18-16
and C18-17 at 0ec63c8746f55e03eb5e8f618c3fe3213a5e7f34.
- Identity (D-275 rule 1, made concrete): SHA-256 of
  PlatformConfig.snapshot(ts_ns=0).data without RUN_KEYS, serialised as
  snapshot() serialises (json.dumps, sort_keys=True, default=str). RUN_KEYS:
  symbols, ssr_active_symbols, moc_session_date, rth_session_date,
  early_close_dates, market_holiday_dates, session_open_ns,
  event_calendar_path, disk_cache_ingestion_health_rows. Alpha specs enter
  through their manifest hashes (platform_config.py:793-798). A change to
  RUN_KEYS is its own declared change with a test.
- N0 (replaces D-275 rule 4): the identity of
  configs/bt_position_arbitrary_not_calibrated.yaml, the only engine-on
  configuration run on a cached day before 14E: one commit (54e6a3a1), the
  fixture alpha unchanged since P-21a (8d63fe88), the position oracle
  pinned once (P-99b) with no recorded break. It seeds the counter's set,
  so N0 = 1 and a 14E configuration with the same identity adds 0.
- Ledger: every 14E rung lists each configuration it runs on 14E data as
  "  CONFIG:        <identity> <alpha_id> <arm> <sample>". N is the size of
  {oracle identity} plus every CONFIG identity in LEDGER_14E.md, generated
  by tools/exec/config_counter.py, which also writes
  docs/architecture/target/out/exec/P-14E_config_register.csv.
Supersedes: D-275 rule 4.
Pre-registered prediction (T-22), against the pre capture:
Changes: full suite 5579 -> 5587 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5559 -> 5567 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5559 -> 5567 passed; ruff format 827 -> 829 files; Counter N 1.
Holds: determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; contract
and hooks unchanged; every other field of the baseline capture.
Mechanism: a tool under tools/exec and a test under tests/conformance; no
src/ file changes, and no production code path imports either.
END D-277

BEGIN D-278
D-278 — T-22 Bugbot finding: run-health field in identity; identity point; G3

Decided by the operator, 2026-12-07 (chat 18). Evidence: PR #329 Bugbot
thread on tools/exec/config_counter.py:12-25 (High, at 8e5cd73a);
censuses C18-18 and C18-19 at 8e5cd73aa58e9c3a71630599f6dfe6dacfcdef18.
- Finding: ingest_terminal_symbol_health is set per run
  (backtest_runner.py:501) and was missing from RUN_KEYS. Fixed in the rung:
  RUN_KEYS gains it (10 keys).
- Identity point (amends D-277): identity is computed on the configuration
  as loaded (YAML plus declared 14E overrides), before any harness or
  bootstrap step changes it (backtest_cli.py:88-108, backtest_runner.py:200
  and 481-502, bootstrap.py:901, dependency_graph.py:385); never on the
  snapshot bootstrap takes (bootstrap.py:737).
- CHOICE_KEYS, fields a harness step derives from chosen inputs and that
  stay in identity: cost_stress_multiplier, backtest_fill_latency_ns,
  market_data_latency_ns (inv12_stress.py:41-52), sensor_specs
  (dependency_graph.py:385). A source-scan test requires every field
  passed to a config replace in src/feelies to be in RUN_KEYS or
  CHOICE_KEYS.
- G3: a review by cursor[bot] is accepted when each of its findings is
  fixed in the rung and its thread is resolved naming the fixing commit.
  A later contract rung writes this into G3.
Pre-registered prediction (T-22 fix 1), against post-T-22:
Changes: full suite 5587 -> 5588 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5567 -> 5568 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5567 -> 5568 passed; oracle identity changes (one key fewer in the hashed
data), so the register file changes; Counter N 1.
Holds: ruff format 828 files (prepush scope src/ tests/ scripts/; no new
file); determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; contract
and hooks unchanged; every other field of the baseline capture.
Mechanism: tool and test changes under tools/exec and tests/conformance;
no src/ file changes.
END D-278

BEGIN D-279
D-279 — Chat-19 handoff corrections; campaign rules 146-148

Decided by the operator, 2026-12-08 (chat 19). Evidence: censuses C19-0,
C19-1, C19-2 at 9e78462db185e6491aba61d017de044f181b83e7.
- Tags: refs/tags/14e-setup-base (e0bd85a0) and refs/tags/archive/exec-P-99a
  (5f20eb7c) exist on origin and equal the local tags; only
  archive/exec-T-19a and archive/exec-T-19b are local-only. The chat-18
  handoff called all four local-only.
- Plan row T-22 corrected: N0 is the oracle configuration identity (D-277),
  not a count from LEDGER.md; the test file holds 9 tests (D-278).
- Campaign rules: 146 a handoff calls a ref local-only only from a quoted
  ls-remote line showing it absent; 147 under Windows PowerShell 5.1 no
  argument to a native command contains a double-quote character; 148 every
  shell call in a prompt defines the helpers it uses.
END D-279

BEGIN D-280
D-280 — T-23 14E arm runner: design, exit-reason classes, F-T22-c

Decided by the operator, 2026-12-08 (chat 19). Evidence: censuses C19-1,
C19-2, C19-3 at 9e78462db185e6491aba61d017de044f181b83e7.
1 Runner: scripts/p14e_arm_runner.py, a new script following
  scripts/p95_attribution_report.py (disk cache only,
  _run_backtest_phases_2_7, a bus recorder through the platform factory).
  One alpha, one arm, one symbol, one sample per run. run_backtest_api is
  not used, so the runner has no network path.
2 Identity first: the runner loads the configuration with
  tools/exec/config_counter.load_config and computes identity() before any
  harness step (D-278), then runs.
3 Order type: every OrderRequest in a run must be OrderType.MARKET; any
  other is a STOP (D-274 items 9-10).
4 Exit-reason classes, on OrderRequest.reason (read by market_fill.py:256):
  surcharge class = STOP_EXIT_REASONS imported from
  feelies.execution._fill_helpers; no-surcharge class = the empty reason
  (signal-path orders, events.py:480, exit_attribution.py:444-454),
  SESSION_FLAT (risk/stop_exit.py:78), FAVORABLE_EXCURSION
  (position/engine.py:42). Any other reason is a STOP (D-274 item 11).
  FORCE_FLATTEN orders are in the surcharge class and reported by count.
5 CONFIG line: every run that reaches the backtest writes
  "  CONFIG:        <identity> <alpha_id> <arm> <sample>" to its output,
  STOP or not (D-275 rule 2). Run outputs go outside the repository. T-23
  writes no CONFIG line to LEDGER_14E.md, so Counter N stays 1.
6 Legacy arm: configs/bt_14e_legacy_benign_midcap.yaml,
  bt_14e_legacy_kyle_drift.yaml, bt_14e_legacy_inventory_revert.yaml,
  bt_14e_legacy_hawkes_burst.yaml, each extending its configs/bt_sig_*.yaml
  and setting only execution_mode market and position_manager_urgency_exec
  false. Drift test: each loaded legacy configuration differs from its
  loaded shipped configuration in exactly those two fields. The D-253 tests
  stay unchanged (the P-99a legacy arm still exists); the new test is the
  generalisation D-274 item 6 names.
7 Engine arm: the runner holds the spec transform (shipped spec minus
  hazard_exit and safety_exit_policy, plus exit_policy) and the L6 platform
  overrides (stop_loss_pct, stop_loss_per_share, trail_activate_pct,
  trail_activate_per_share, all 0), tested on constructed exit_policy
  values. Committed engine-arm files arrive at T-26.
8 F-T22-c: load_config resolves relative alpha_specs against the repository
  root; identity() refuses an alpha spec whose manifest hash is empty. The
  snapshot carries spec names and hashes only (platform_config.py:793-803),
  so no identity changes.
9 Real-path test: the oracle configuration on APP 2026-03-26 through the
  runner, skipped on a cache miss as the APP baseline test is. Its identity
  is N0, so it adds 0. Expected: a STOP on a non-MARKET order (INFERRED:
  the oracle inherits the platform execution_mode; T-23 P4 prints it).
Findings: F-C19-1 (RECORD) two frozensets are named STOP_EXIT_REASONS:
execution/_fill_helpers.py:11 is the cost set, risk/stop_exit.py:79 is the
routing set. F-C19-2 (BACKLOG) the bus recorder is duplicated in
scripts/p95_attribution_report.py and scripts/p14e_arm_runner.py.
Pre-registered prediction (T-23), against the pre capture:
Changes: full-suite passed plus skipped rises by exactly 10 (2 in
tests/conformance/test_config_counter.py, 8 in
tests/scripts/test_p14e_arm_runner.py, no parametrisation); the split
between passed and skipped follows the real-path test's cache gate and is
stated at S2; prepush, -n 4 and CI Tests rise by the subset prepush selects,
stated at S2; ruff format 828 -> 830 files (prepush scope src/ tests/
scripts/).
Holds: 0 failed; 2 xfailed (full); determinism 148; parity 64 constants,
changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; Counter N 1;
config register sha256
85608daeee933566b941dbd2cb53c63185510796eebc35fedb4c25bee639655e; contract
and hooks unchanged; every other field of the baseline capture.
Mechanism: new files outside src/ and a tool change under tools/exec; no
src/ file changes.
END D-280

BEGIN D-281
D-281 — T-24 split; how the switch-on bar is computed (T-24a)

Decided by the operator, 2026-12-09 (chat 19; decisions 1-6 as recommended).
Evidence: censuses C19-4 and C19-5 at e559728c649c83bde4387c945e997fd692da3f72.
Fixes the computation of evaluation.md section 4 items 1-4; changes no
threshold (evaluation.md:173).
1 Split: T-24a statistics and bar evaluator; T-24b calibrators. T-25 runs
  both arms in-sample (legacy, then the calibrated engine arm), because the
  power gate needs in-sample paired differences (D-273); D-275 rule 2 counts
  every one.
2 Observation: one matched episode pair (P-95 matching, exit_attribution
  attribute), value = engine net minus legacy net in bps of entry notional
  (D-273). LEGACY_ONLY and ENGINE_ONLY enter with net 0 for the absent arm;
  ENTRY_CHANGED enters with both nets; any UNEXPLAINED pair is a STOP.
  Cluster = New York calendar date of the entry signal, across symbols.
3 Item 1: mean with a two-sided 95% CI from the cluster-robust (CR1)
  standard error and Student t with G-1 degrees of freedom (G = days); pass
  when the lower bound is above -delta.
4 Item 2: CVaR5 per arm = mean of the worst ceil(0.05 n) episode nets;
  statistic = engine CVaR5 minus legacy CVaR5; paired day-block bootstrap,
  10000 draws, seed 1400, two-sided 95% percentile CI; pass when the lower
  bound is above 0.
5 Item 3: feelies.research.dsr.deflated_sharpe on the daily paired-difference
  series (sum per day), n_obs = days, n_trials = the frozen N, skewness and
  non-excess kurtosis from that series, trial_sharpe_variance = max(1/(n_obs-1),
  the variance of the in-sample daily paired-difference Sharpes across the
  registered engine configurations, frozen at T-26); no annualisation; pass
  when PSR >= 0.95.
6 Item 4: strata = volatility terciles of realised volatility at entry (cut
  points from in-sample entries, frozen at T-26) x tick-constraint (entry
  spread 1 tick, or more than 1); per stratum a one-sided cluster-t test of
  mean < 0; Holm at 0.05 across tested strata; a stratum with fewer than 30
  pairs or 5 days is reported, not tested; pass when none is rejected.
7 CPCV (evaluation.md:159): a reported diagnostic, not a pass item.
  Out-of-sample days in 6 contiguous groups, every 2-group test set (15);
  the first day of each test group that follows a non-test group is
  embargoed; no purge is needed because every position is flat by the
  session close; report the item-1 statistic per split.
8 Delta (D-273): 0.10 x the median entry half-spread in bps over the
  alpha's in-sample legacy entries.
9 Power (D-273): power = Phi(delta / SE_oos - t), t = Student t 0.975
  quantile with (expected out-of-sample days - 1) degrees of freedom,
  SE_oos = SE_in x sqrt(n_in / n_oos), SE_in the item-1 CR1 standard error
  of the in-sample pairs, n_oos = in-sample pairs per session x
  out-of-sample sessions; pass at >= 0.80, else a STOP for an operator
  decision.
10 Feasibility (D-274 item 2): Spearman IC per day (forward_ic.spearman_ic,
  days with at least 3 entries) of signal value against forward return at
  horizon_seconds; mean across days with a Student t 95% interval
  (D - 1 degrees of freedom); pass when the lower bound is above 0 and the
  alpha has at least 100 entries.
11 Code: tools/exec/p14e_stats.py, standard library plus feelies.research
  (dsr, forward_ic) and feelies.forensics.exit_attribution types; no src/
  change. The Student t quantile is computed from the regularised
  incomplete beta function by bisection.
Pre-registered prediction (T-24a), against the pre capture:
Changes: full suite 5598 -> 5612 passed (14 new tests in
tests/conformance/test_p14e_stats.py, no parametrisation, no markers);
prepush, -n 4 and CI Tests rise by the subset prepush selects, stated at
S2; ruff format 830 -> 831 files (prepush scope src/ tests/ scripts/).
Holds: 0 failed; 44 skipped; 2 xfailed (full); determinism 148; parity 64
constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; Counter N 1;
config register sha256
85608daeee933566b941dbd2cb53c63185510796eebc35fedb4c25bee639655e; contract
and hooks unchanged; every other field of the baseline capture.
Mechanism: a new tool under tools/exec and its tests; no src/ file changes.
END D-281

BEGIN D-282
D-282 — T-24a Bugbot findings: item-3 scale and flat series (fix 1)

Decided by the operator, 2026-12-10 (chat 19). Evidence: PR #331 Bugbot
threads 4852595259 (High) and 4852595273 (Medium) on
tools/exec/p14e_stats.py at 72da8b3b; census C19-6.
- Scale (amends D-281 item 5): the item-3 Sharpe and moments use the
  platform convention, population standard deviation (divisor n), through
  feelies.research.dsr.build_dsr_evidence_from_returns (cpcv.sharpe_ratio
  and dsr.standardised_moments) with trials_count = the frozen N and
  trial_sharpe_variance from the D-281 floor rule; PSR = 1 - dsr_p_value.
  _population_moments is removed.
- Flat series: when the daily paired-difference series has zero
  population standard deviation, item 3 reports PSR as undefined (NaN)
  and fails; an undefined Sharpe is no evidence for the engine.
- Tests: test_item3_floor computes its expected Sharpe with
  statistics.pstdev (declared change); new tests
  test_item3_population_scale and test_item3_flat_series.
- G3 (D-278 reading): each finding is fixed in this rung and its thread
  is resolved with a reply naming the fixing commit.
Pre-registered prediction (T-24a fix 1), against post-T-24a:
Changes: full suite 5612 -> 5614 passed (0 failed, 44 skipped, 2 xfailed);
prepush 5592 -> 5594 passed (5 skipped, 60 deselected, 1 xfailed); -n 4
5592 -> 5594 passed.
Holds: ruff format 831 files (no new file); determinism 148; parity 64
constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; universe 1 passed (PYTHONHASHSEED 0); tests/docs 107; Counter N 1;
contract and hooks unchanged; every other field of the baseline capture.
Mechanism: tool and test changes under tools/exec and tests/conformance;
no src/ file changes.
END D-282

BEGIN D-283
D-283 — CI watch re-anchored after the T-24a fire (T-24w)

Decided by the operator, 2026-12-11 (chat 20, option A). Evidence: T-24a
ledger CI WATCH (mean 88.05065477568938, above 86.66); censuses C20-1,
C20-2 and C20-3; gh reads authorised for C20-2 only.
- Tooling census (D-209 and D-256 method). The committed P-99c2 run set
  re-derives to D-256 exactly. A re-extract of D-256's window holds 28
  runs: its first 25 rows equal the committed rows byte for byte (CR bytes
  removed); the other 3 were created after D-256's extract. Sigma is
  stable: 0.0211, 0.0218, 0.0221. Geometric-mean ratio by Tests passed
  count: 5503 82.80 (12 runs), 5559 85.42 (9), 5578 86.18 (3), 5594 86.95
  (3). The cost follows the tests added from T-18 to T-24a (+91), with no
  single step. It is test apparatus, not the production path, and is
  accepted.
- Run set: tools/exec/ci_watch_extract.ps1 -CreatedFrom 2026-11-14
  -CreatedTo 2026-12-11 -Attempt latest (C20-2 extract B): 65 runs listed,
  64 eligible (45766857424 excluded: check job cancelled). Committed as
  docs/architecture/target/out/exec/ci_watch_runs_T-24w.csv with CR bytes
  removed. SHA256 as extracted (CRLF)
  2E81833386D1DF11DFE2583F755D5B9D1B987568605509AC010C6866085D1599; as
  committed (LF) in the T-24w ledger entry.
- Derive (tools/exec/ci_watch.py derive; window 12, z 3, per_check 2):
  reference 82.87 -> 85.89, sigma 0.0211 -> 0.0221, threshold 86.66 ->
  90.01, runs 64, groups 16. Contract lines 204 and 206 carry 90.01 in
  place of 86.66, and line 207 cites D-283. The 1350 s guard, the check
  job timeout and contract version 10 are unchanged. Supersedes D-256's
  reference, sigma and threshold; D-209's method, rules and z stand.
- F-C20-1, closed by this entry: D-256's recorded SHA256 A75DE756... is of
  the extract as written (CRLF); the committed P-99c2 CSV is LF, SHA256
  908DB79CC848AD4F26699889ECF04D5717664B7DCB97EE4298EC8F3FFCD49F27. A run
  set's D-entry records both hashes from now on.
- D-209's falsifier (sigma outside 0.025 to 0.057 on a fresh set of 50 or
  more runs) is met: 0.0221 on 64 runs. The noise is lower than D-209
  measured, which makes the trigger more sensitive, not less.
  ASSUMES: log-ratio noise within one workload (Tests passed count) is
  sigma 0.0221.
  TOLERABLE BECAUSE: a false fire costs one census, and the timeout guard
  protects the hard cap on its own.
  FALSIFIED BY: two fires in a row whose census finds no cost change; or
  sigma re-derived on 50 or more runs outside 0.015 to 0.030.
  EXPIRES WHEN: the determinism workload or the check runner changes, or
  the watch fires again.
  BLAST RADIUS: merge pacing only; no code path reads the threshold.
Pre-registered prediction (T-24w), against post-T-24a-fix:
Changes: contract lines 204, 206 and 207 as above (contract 251 lines,
unchanged); one new CSV; plan row T-24w; this entry.
Holds: full suite 5614 passed, 0 failed, 44 skipped, 2 xfailed; prepush
5594 passed, 5 skipped, 60 deselected, 1 xfailed; -n 4 5594; determinism
148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641; total_sloc
51019; n_cycles 1; alphaleak 0; mypy 260 source files; lint-imports 2 kept
0 broken; ruff format 831 files; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; battery synthetic 117 passed, 11 deselected; battery real
14 passed, 5646 deselected; Counter N 1; hooks unchanged; every other
field of the baseline capture.
Mechanism: a committed CSV, a D-entry and contract text; no code path
reads any of them.
END D-283

BEGIN D-284
D-284 — Event-cache re-stamp of the S-09 schema-hash change (T-24c)

Decided by the operator, 2026-12-11 (chat 20; 1 d1, 2 yes, 3 yes).
Evidence: censuses C20-7, C20-8 and C20-9 (probe, read-only).
- Finding (F-C20-7): 152 of the 168 cached manifests dated before
  2026-07-23 carry event_schema_hash
  sha256:8ff53428a52107dcaa808fec2be1a4377df8562ec5f2c6d79052bdf1909909a7;
  the current hash is
  sha256:18e8861f5ff92ff6e8a779e4ddd6b1c0ab04a453bf6fcd08e16e5ce55e2cc2fa.
  DiskEventCache.load rejects them, so only 2026-03-25 and 2026-03-26 load.
- Cause: S-09 (759ae409, 2026-08-19) added Event.schema_version (default
  1). The hash rebuilt without schema_version equals the old hash. Every
  line of the 152 days deserializes with today's serializer; 9313281
  events, 0 failures, 0 value mismatches, 0 removed keys; the only added
  key is schema_version, value 1 on every event; every checksum and
  event_count matches (C20-9).
- Repair (d1): tools/exec/cache_restamp.py re-stamps manifests only. A
  manifest is re-stamped when its date is before 2026-07-23 (decided from
  the file name, before any read) and its hash equals the hash rebuilt
  without schema_version. Its event_schema_hash becomes the current hash
  and two keys are added: restamped_from (the old hash) and
  restamp_decision (D-284). Data files are not written. Every candidate
  day is verified first (checksum, event_count, the C20-9 round-trip);
  any failure refuses the whole run before any write. Each manifest is
  backed up outside the cache with a sha256 index before it is written;
  after the write every day must load through DiskEventCache.load and
  return the verified events. A restore mode puts the backups back.
- Run: once, by Cursor, in T-24c after its tests and checks pass, behind
  a platform-wide gate. Exception to contract lines 59-60 (do not touch
  ~/.feelies/cache) for this run only; manifests only.
- APP 2026-03-21 (ingestion_health UNKNOWN, event_count 0) is re-stamped
  like the others and stays excluded by D-259.
- Sequence (amends the ladder): T-24c, then T-24s (adverse level and
  fixed target in entry-spread multiples), then T-24b, then T-25.
Pre-registered prediction (T-24c), against post-T-24w:
Changes: full suite 5614 -> 5623 passed (9 new tests in
tests/conformance/test_cache_restamp.py, no markers); prepush and -n 4
5594 -> 5603; ruff format 831 -> 832 files; battery real deselected
5646 -> 5655; plan rows T-24c and T-24s; this entry. After the cache
write: the 152 manifests carry the current hash; no data file changes.
Holds: 0 failed; 44 skipped; 2 xfailed (full); determinism 148; parity 64
constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files 1;
total_files 260; n_modules 209; n_edges 718; public_symbols 641;
total_sloc 51019; n_cycles 1; alphaleak 0; mypy 260 source files;
lint-imports 2 kept 0 broken; universe 1 passed (PYTHONHASHSEED 0);
tests/docs 107; battery synthetic 117 passed, 11 deselected; Counter N 1;
contract and hooks unchanged; and the full-suite counts above hold again
in a capture taken after the cache write.
Mechanism: a new tool under tools/exec and its tests; a manifest-only
write outside the repository; no src/ change.
END D-284

BEGIN D-285
D-285 — Spread-multiple levels (T-24s)

Decided by the operator (approval A, chat 20; D1 a and D3 yes, chat 21).
Notation: s = the cell's frozen entry spread (D-215; engine _Cell /
snapshot entry_spread_ticks). m = a configured spread multiple.
- D1 Units. A block is in tick form or spread form, never both.
  Spread-form keys: adverse.centre_spread_multiple,
  band_spread_multiple, lo_spread_multiple, hi_spread_multiple,
  crossing_spread_multiple; favorable.target_spread_multiple,
  ceiling_spread_multiple. Any spread-form key present = spread form.
  In spread form every tick-form level key (centre_ticks, band_ticks,
  lo_ticks, hi_ticks, crossing_ticks, target_ticks, ceiling_ticks) must
  be absent, and in tick form every spread-form key must be absent.
  fee_round_trip_ticks, giveback_spread_multiple, premium_bps and the
  time fields are unit-free and unchanged.
- D2 Exact values. A multiple converts as Fraction(repr(v)) for a float
  and Fraction(v) for an int (D-101). bool is rejected. No float on the
  decision path or in the validator's comparisons.
- D3 Schema (core/exit_policy.py). AdversePolicy: centre_ticks,
  band_ticks, lo_ticks, hi_ticks become int | None = None, and the class
  gains centre_spread_multiple, band_spread_multiple, lo_spread_multiple,
  hi_spread_multiple, crossing_spread_multiple: float | None = None.
  blind_limit_ns stays positional-safe. FavorablePolicy gains
  target_spread_multiple and ceiling_spread_multiple: float | None = None.
  resolve_levels(policy: ExitPolicy, entry_spread_ticks: int)
  -> tuple[int, int, int | None, int | None] returns (centre_t, band_t,
  target_t, ceiling_t):
  - tick form: (centre_ticks, band_ticks, target_ticks, ceiling_ticks)
    unchanged; centre_ticks or band_ticks None raises ValueError.
  - spread form: ticks(m) = max(1, floor(m × s)) for centre, target,
    ceiling (None stays None); band_t = 2 × max(0, floor(b/2 × s)).
- D5 Validator (_check_exit_policy). Unit rule first: mixed units, or
  neither centre_ticks nor centre_spread_multiple = L8 failure. Tick
  form: every existing check byte-identical in behaviour. Spread form,
  all comparisons in Fraction:
  L8 centre, lo, hi multiples > 0; band multiple >= 0 (no evenness);
  all must be present.
  L1 form fixed requires target_spread_multiple > 1.
  L2 c - b/2 >= lo and c + b/2 <= hi, and lo > 1.
  L3 ARBITRARY_NOT_CALIBRATED rejects crossing_spread_multiple and
  premium_bps; a calibrated curve_ref requires crossing_spread_multiple;
  c < crossing requires premium_bps.
  L4-L7 unchanged. Error messages keep the existing 'EXIT_POLICY Ln —'
  prefix.
- D6 Engine (three sites only). _adverse, _favorable and _publish_closed
  call resolve_levels(policy, s) and pass centre_t, band_t, target_t,
  ceiling_t where they now pass the policy's tick fields. s is
  snapshot.entry_spread_ticks in _adverse and _favorable and
  cell.entry_spread_ticks in _publish_closed. round_trip, fixed_disarmed
  and every flag keep their formulas, fed the resolved values.
  adverse_gate.py and favorable_gate.py are not edited.
ASSUMES: the frozen entry spread is the right scale for a cell's
excursion within an alpha. Tolerable because the C20-7 medians run 3 to
51 ticks. Falsified by T-24b's crossing in multiples differing by more
than the band between entry-spread terciles within one alpha. Expires at
T-24b. Blast radius: every calibrated level.
Pre-registered prediction (T-24s), against post-T-24c:
Changes: full 5623 -> 5636 passed (+13, the 13 tests of
  test_t24s_spread_levels.py), 0 failed, 44 skipped, 2 xfailed;
  prepush 5603 -> 5616 passed, 5 skipped, 60 deselected, 1 xfailed;
  -n 4 5603 -> 5616; battery real 14 passed, deselected 5655 -> 5668;
  public_symbols 641 -> 642 (resolve_levels); ruff format 832 -> 833;
  total_sloc 51019 -> higher (direction only).
Holds: determinism 148; parity 64, changed 0; fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; total_files 260; n_modules 209; n_edges 718; n_cycles 1; alphaleak 0;
  mypy 260; lint-imports 2 kept 0 broken; universe 1; tests/docs 107;
  battery synthetic 117 passed, 11 deselected; config register sha256
  85608daeee933566b941dbd2cb53c63185510796eebc35fedb4c25bee639655e;
  Counter N: 1.
Mechanism: tick form passes through resolve_levels as the identity, so
  every existing run, fixture and battery member computes the same
  levels; sig_position_fixture_v1.alpha.yaml is untouched, so the config
  checksum (alpha spec bytes) holds; no event or record field changes;
  the new module-level name is one function in an existing module, and
  the validator imports only the standard library.
END D-285

BEGIN D-286
D-286 — The s = 0 rule for spread-multiple levels (T-24s)

Decided by the operator (D2 a, chat 21).
- ticks(m) = max(1, floor(m × s)) mirrors R (D-83): a spread-form
  centre, target or ceiling is never below 1 tick, including at s = 0.
- band_t = 2 × max(0, floor(b/2 × s)): the band is even and never
  negative.
- INFERRED that s is 0 or >= 1 (rail usability, contracts 487-501; D-82;
  engine _spread), to be verified by T-24r member (v).
END D-286

BEGIN D-287
D-287 — Executor switch to Grok Build (T-24s)

Decided by the operator (chat 20: deliberate).
Evidence: T-24c cache-write CONTINUE, ledger and T-24cs stamp sessions
under Grok Build (trailer F-T24c-4); C21-0 guard.log grew 8 allow lines
for the census's own commands and the rule file's body was auto-loaded
without its frontmatter (F-C21-1); C21-P deny probe in D:\dev\hooks-probe
with hooks.json and guard.ps1 equal to the repo pins: git push BLOCKED,
log line deny:git push at 2026-12-13T11:29:02.1162843+08:00, Grok Build
Desktop 3.34.14; old probe files kept in
D:\dev\hooks-probe\_prev_2026-12-05 (guard.ps1 8794, hooks.json 154).
Tooling review 2026-12-13: sources cursor.com/changelog (to Dec 7) and
grok.com/product/build/changelog (to Dec 10, Desktop 3.34); Bugbot check
name unchanged (Cursor Bugbot); candidates: Customize > Hooks load-error
list watch (not found in the Agent Window layout), /context rules list
watch, sandbox and worktrees reject for EXEC, multiplayer agents reject.
END D-287

BEGIN D-288
D-288 — Campaign rules 149-152 (chats 20-21)

Decided by the operator (chat 20; rule 152 chat 21), verbatim:
149 In operator commands, expected values go on their own line, never on
    the command line.
150 D-ids are assigned in spec-commit order; ids named before a rung's
    spec commit are provisional.
151 A finding about commit metadata reads every commit of the rung first.
152 A prompt that places text in a doc names the place by a heading
    printed in a census, never by a rule's assumed scope (C21 T-24s P4f).
END D-288

BEGIN D-289
D-289 — T-24r battery for spread-multiple levels (T-24r)

Decided by the operator (D6: member 16 has two nodes, synthetic and
real; D7: two broken engines for member 15). Stage-A rule (plan row
P-39; contract lines 231-233).
- Members (R5), each green_from E, red_reason ^NONVACUOUS, assertion
  order baseline, PRECONDITION, NONVACUOUS, property (D-107), property
  messages starting 'M<N>:':
  m12 test_m12_band_inside_lo_hi: spread-form variant c 2.5, b 1, lo 1.1,
  hi 3, target 3.5, form fixed, fee 0, on make_tape(spread_cents=s0) for
  s0 in 1, 2, 3, 5, 8; every drawn level lies in [ticks(lo), ticks(hi)]
  and in [centre_t - band_t/2, centre_t + band_t/2] at its close's
  entry_spread_ticks.
  m13 test_m13_s_zero_gives_one_tick: through the FEELIES_ENGINE seam, a
  spread-form cell closed by finalize before any rail has
  entry_spread_ticks 0, drawn_level_ticks 1, closed_on_stale_data True.
  m14 test_m14_tick_form_identity: tick form centre 11, band 4, lo 7,
  hi 15 on make_tape(spread_cents=2): drawn_level_ticks equals the
  contract's band draw at centre 11, band 4.
  m15 test_m15_spread_frozen_first_rail: on a tape alternating 1- and
  3-cent spreads, entry_spread_ticks is the first rail at or after the
  birth fill (D-194 sign), and every ADVERSE decision of a cell carries
  its close's drawn level.
  m16 test_m16_spread_nonnegative_syn (m12's tapes) and
  test_m16_spread_nonnegative_real (battery_real, APP session):
  entry_spread_ticks >= 0 on every close.
- Broken engines (R6), reference subclasses in mutants.py: B26 ceil
  conversion (m12, shard A); B27 max(1, .) dropped (m13, shard B); B28
  tick-form values as multiples (m14, shard A); B29 s re-read from the
  latest rail (m15, shard B); B30 s from the rail before the birth fill
  (m15, shard A); B31 D-194 orientation flipped (m16 syn, shard B). The
  registry pin in test_kill_runner.py becomes B1..B31.
- conftest.py member range 1..16; scenarios.fixture_variant accepts the
  six spread-form level keys and then drops every tick-form level key.
PREDICTION
Changes: full 5636 -> 5644 passed (+8: m12 1, m13 1, m14 1, m15 1, m16 2
  incl. 1 battery_real, reference unit 2), 0 failed, 44 skipped,
  2 xfailed; prepush 5616 -> 5623 passed, 5 skipped, 60 -> 61 deselected,
  1 xfailed; -n 4 5616 -> 5623; battery synthetic 117 -> 124 passed,
  11 -> 12 deselected; battery real 14 -> 15 passed, 5668 -> 5675
  deselected; ruff format 833 -> 838; kill runner: B1-B31 all KILLED,
  each new mutant by its named member; control 0 failures on each shard;
  reference engine on the real battery (stage E, FEELIES_ENGINE and
  FEELIES_RAIL = reference, FEELIES_REQUIRE_BASELINE_CACHE=1,
  -m battery_real) 15 passed.
Holds: determinism 148; parity 64, changed 0; fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; total_files 260; n_modules 209; n_edges 718; public_symbols 642;
  total_sloc 51221; n_cycles 1; alphaleak 0; mypy 260; lint-imports 2
  kept 0 broken; universe 1; tests/docs 107; config register sha256
  85608daeee933566b941dbd2cb53c63185510796eebc35fedb4c25bee639655e;
  Counter N: 1; engine.py sha256 a06138d5...3c74.
Mechanism: src is untouched, so every production figure holds; the
  members pass on production because T-24s implements D-285, D-286 and
  D-215; the reference matches only after R1 and R2; each defect R6
  plants moves exactly the quantity its member asserts.
END D-289

BEGIN D-290
D-290 — Reference entry spread to D-215 (T-24r)

Decided by the operator (D5).
- R1. The reference's entry spread is s × (paying − valuation) of the
  cell side's orientation on the first MarkRailUpdate for the symbol at
  or after the birth fill (the rail of the cell's first snapshot), fixed
  before that snapshot is built; a None mark there gives 0; a cell
  closed before any rail has 0. Not the rail before the fill.
- R2. The reference converts spread-multiple levels from the contracts
  §9 text in its own helper (ticks(m) = max(1, floor(m × s)); band_t =
  2 × max(0, floor(b/2 × s)); m = Fraction(repr(v)), int Fraction(v));
  tick form unchanged. It does not call core/exit_policy.resolve_levels.
- Closes F-C21-3 (the reference took the entry spread from the rail
  before the fill, against D-215) and F-C21-4 (contracts §2 said 'at
  birth'; amended to D-215 in this rung).
Evidence: decisions.md 792-800 (D-215); reference engine.py _birth
  315-326 and trace.md row 39, read at
  a70f1d03a4816889c27c75b005e2c92c8acfaf21.
END D-290

BEGIN D-291
D-291 — T-24r m12 and m16 tape design

Decided by the operator (chat 21).
- m12 runs two variants on make_tape n 12,300: (a) spread_cents 1,
  c 2.5, b 0, lo 1.1, hi 2.5: band 0, so a rounded-up centre (3) exceeds
  ticks(hi) (2) on every cell; (b) spread_cents 3, c 2.5, b 1, lo 1.1,
  hi 3: centre_t 7, band_t 2, L in [6, 8] inside [3, 9]. Both: target
  3.5, form fixed, fee 0. NONVACUOUS: >= 5 closes per run and
  band_t >= 2 on (b).
- m16-syn asserts on m12's two runs.
- Supersedes D-289's m12 tape set (spread 1, 2, 3, 5, 8) and its
  >= 20-close minimum. PREDICTION in D-289 unchanged.
Evidence: T-24r C2, five synthetic nodes 85.72 s at n 60,300 x 5 tapes
  (S3_durations.txt sha256 D301C77D...7C); CI check 1124 s of the 1350 s
  guard and merge ratio 90.61 at T-24s.
END D-291

BEGIN D-292
D-292 — T-24r Bugbot finding: m15 helper ignores closes before the first rail (fix 1)

Decided by the operator (chat 21). Evidence: PR #335 Bugbot review
6326457485, comment 4909730182 (Medium, bug id
8e36f517-ffec-49c9-a68f-d55ab5372062) at 6c57c991, on
test_battery_m15_spread_freeze.py 38-60 and 82-93.
- Finding: valid; Claude's R5 omitted D-215's closed-before-any-rail
  clause.
- Fix F1: _first_rail_spread(records, fill_sequence, side, cell_id):
  after locating the fill's ordinal as now, scan rows in order with
  bus_ordinal > that ordinal; a PositionClosed row whose body cell_id
  == cell_id before any SYN MarkRailUpdate returns 0 (D-215: a cell
  closed before any rail has 0); otherwise the first SYN rail's
  oriented spread as now. The caller passes the close's cell_id. No
  other change to the file's logic.
- Fix F2: new node test_m15_first_rail_spread_stops_at_close in the
  same file: a Records from three hand-made rows in bus order (an entry
  fill via slice_updates/slice_ordinals at ordinal 1; a Record
  type_name PositionClosed with body cell_id X at ordinal 2; a Record
  type_name MarkRailUpdate for SYN with long paying 10003, valuation
  10000 at ordinal 3); asserts _first_rail_spread(..., cell_id=X) == 0
  and, with the close row removed, == 3. Messages start 'M15:'.
- G3 by the D-278 reading.
Pre-registered prediction (T-24r fix 1):
Against post-T-24r. Changes: full 5644 -> 5645 passed (0 failed, 44
skipped, 2 xfailed); prepush 5623 -> 5624 (5 skipped, 61 deselected, 1
xfailed); -n 4 5623 -> 5624; battery synthetic 124 -> 125 passed, 12
deselected; battery real 15 passed, 5675 -> 5676 deselected.
Holds: determinism 148; parity 64, changed 0; fingerprint 261f203f...ba97,
files 1; total_files 260; n_modules 209; n_edges 718; public_symbols 642;
total_sloc 51221; n_cycles 1; alphaleak 0; mypy 260; lint-imports 2 kept
0 broken; ruff format 838; universe 1; tests/docs 107; config register
85608dae...655e; Counter N 1; engine.py A06138D5...3C74; reference real
battery 15 passed; kill runner B1-B31 all KILLED (B29, B30 by
test_m15_spread_frozen_first_rail); controls 0 failures.
Mechanism: no cell on m15's tape closes before its first rail, so F1
leaves the m15 property's verdict unchanged on that tape; F2 is the only
new node, unmarked battery_real, in a test_battery_m* file.
END D-292

BEGIN D-293
D-293 — CI watch re-anchored after the T-24r fire (T-24x)

Decided by the operator, 2026-12-15 (chat 21, option A; option C
recorded as a tooling candidate). Evidence: T-24r ledger CI WATCH (mean
90.436085745379, above 90.01); census C21-6.
- Tooling census (D-209, D-256, D-283 method). D-283 expired (its
  EXPIRES WHEN: the watch fires again). Extract
  tools/exec/ci_watch_extract.ps1 -CreatedFrom 2026-12-10 -CreatedTo
  2026-12-14 -Attempt latest: 15 listed, 15 eligible; 3 already in the
  T-24w set, 12 new (48755970049 .. 49293934168). Geometric-mean ratio
  by Tests passed count: 5594 87.32 (6), 5603 88.36 (3), 5616 88.54 (3),
  5623 87.42 (1), 5624 90.43 (2). The cost follows the tests added since
  T-24w (+30: T-24c, T-24s, T-24r battery members), which run in Tests
  and not in Determinism; production code changed only at T-24s
  (resolve_levels), which both workloads exercise. The 5624 group is
  within about one standard error of 5616. Accepted as test apparatus.
- Run set: T-24w set (64 runs) plus the 12 new rows, 76 runs, committed
  as ci_watch_runs_T-24x.csv; SHA256 (LF)
  34DC6BD5DC9AEBF4468959DE61E8DB57442268C0410308C12F03102BF8563B45; the
  raw extract (CRLF) SHA256
  021AE3F79673D7D21EACF987A9655E41DDD00849DEE230C9539CE31E12C832E4.
- Derive (ci_watch.py derive; window 12, z 3, per_check 2): reference
  85.89 -> 88.50, sigma 0.0221 -> 0.0225, threshold 90.01 -> 92.84, runs
  76, groups 20. Contract lines 204 and 206 carry 92.84, line 207 cites
  D-293. Guard 1350 s, timeout and contract version unchanged.
  Supersedes D-283's reference, sigma and threshold; D-209's method,
  rules and z stand.
- ASSUMES: log-ratio noise within one workload is sigma 0.0225.
  TOLERABLE BECAUSE: a false fire costs one census; the timeout guard
  protects the hard cap on its own. FALSIFIED BY: two fires in a row
  whose census finds no cost change; or sigma re-derived on 50 or more
  runs outside 0.015 to 0.030. EXPIRES WHEN: the determinism workload or
  the check runner changes, or the watch fires again. BLAST RADIUS:
  merge pacing only; no code path reads the threshold.
- Ratchet noted: re-anchoring on each fire catches jumps, not slow
  creep. Candidate (option C): a watch that models the ratio against the
  Tests passed count; a later tooling rung, by operator decision.
- F-C21-5 closed by X3 (plan row T-24r wording).
Pre-registered prediction (T-24x):
Against post-T-24r-fix (baseline_post-T-24r-fix.json).
Changes: contract lines 204, 206, 207 as X2 (contract 251 LF; its sha256
changes); one new CSV (77 LF); plan rows T-24x (new) and T-24r (wording);
this entry.
Holds: full 5645 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5624
passed, 5 skipped, 61 deselected, 1 xfailed; -n 4 5624; determinism 148;
parity 64, changed 0; fingerprint 261f203f...ba97, files 1; total_files
260; n_modules 209; n_edges 718; public_symbols 642; total_sloc 51221;
n_cycles 1; alphaleak 0; mypy 260; lint-imports 2 kept 0 broken; ruff
format 838; universe 1; tests/docs 107; battery synthetic 125 passed, 12
deselected; battery real 15 passed, 5676 deselected; config register
85608dae...655e; Counter N 1; hooks.json and guard.ps1 unchanged;
engine.py A06138D5...3C74; every other field of the baseline capture.
Mechanism: a committed CSV, a D-entry, plan text and contract text; no
code path reads any of them.
END D-293

BEGIN D-294
D-294 — Horizon and adverse calibrators (T-24b)

Decided by the operator, 2026-12-16 (chat 20 B and C; chat 22 decisions
1, 2, 4). Evidence: censuses C22-1, C22-2 at ec110d69. Code:
tools/exec/p14e_calibrate.py. In-sample legacy entries only.
- H1 Forward return: start mid = last VALID quote at or before the fill's
  release quote; end mid = last VALID quote with exchange time <= fill
  time + h; side-signed, bps of the start mid. An entry counts at h only
  if fill time + h < session close - cutoff. n per h is reported.
- H2 Grid 10 15 20 30 45 60 90 120 180 240 300 420 600 900 s. m(h) with
  the day-clustered SE of p14e_stats.cluster_mean. h* = argmax, ties to
  the shorter. T = smallest h with m(h) >= m(h*) - SE(h*).
- H3 STOP: h* = 900 (PEAK_AT_END); m(h*) <= 0 (NOT_POSITIVE). T on
  alternate days (sorted, even and odd index) is reported; more than 2
  grid steps apart = an operator decision for that alpha.
- A1 Path: the first rail is the first quote after the fill's release
  quote; s = entry spread there (D-215). Marks move only on VALID quotes.
  Deadline = min(fill time + T, close - cutoff); the deadline quote is the
  first with exchange time at or after it. Excluded and counted:
  ZERO_SPREAD (s = 0), NO_DEADLINE_QUOTE, NO_FILL.
- A2 Touch of x spreads: first quote before the deadline quote whose
  worst-side loss is >= max(1, floor(x s)) ticks per share (D-285
  conversion; grid 1.25 to 20.00, step 0.25).
- A3 Continuation c(x): net proceeds of exiting at the deadline quote
  minus net proceeds of stopping at the touch, bps of entry notional.
- A4 Pricing: append_market_fill_acks at the entry's size, the run's cost
  settings, the router's timing: arrival = decision quote exchange time +
  market-data latency + order latency; the quote at arrival, else the one
  before it. The stop carries ADVERSE_EXCURSION, the deadline exit
  HORIZON. A rejected order (locked, crossed, zero depth, resting-tick
  timeout) is retried at the next VALID quote after the rejection and
  counted. This replaces chat 20's statement that exit cost cancels.
- A5 hi = deepest x with >= 30 touching entries on >= 5 days. crossing =
  smallest x <= hi with mean c(x) <= 0. Interval: 80% percentile, day-block
  bootstrap, 1000 draws, seed 1401; a draw with no crossing counts as
  hi + 0.25.
- A6 band = interval width rounded up to 0.5, at least 1.0; lo = 1.5;
  centre = max(crossing, lo + band/2), a move recorded.
- A7 STOP: NO_SUPPORT; CROSSING_ABOVE_HI; BAND_ABOVE_HI (centre + band/2
  > hi).
- A8 premium_bps = mean over entries of the average, over the entry's
  integer levels in the engine's band, of the continuation at that level
  (0 if untouched). Entries whose lowest level is <= s are counted.
- A9 Report only, never used to choose: crossing with no stop surcharge
  and no depth depletion, and with both latencies doubled; a move beyond
  the band is flagged.
ASSUMES: the first rail after the release quote is the engine's first
rail. Tolerable because T-24b runs on constructed data only. Falsified by
a T-24d engine run whose PositionClosed.entry_spread_ticks differs.
Expires at T-24d. Blast radius: s, so every level.
END D-294

BEGIN D-295
D-295 — Spread-scaling test (amends D-285's falsifier)

Decided by the operator, 2026-12-16 (chat 22 decision 3), before any
calibration run.
- Entries are split into terciles of s (p14e_stats.tercile_cuts). Each
  tercile's crossing uses its own support rule (D-294 A5). A tercile with
  no supported x is not testable and is reported.
- Spread scaling is rejected when, for a testable pair, the crossings
  differ by more than the pooled band and the day-block bootstrap interval
  of the difference (1000 draws, seed 1402, the same days in both
  terciles, two-sided level 1 - 0.05/3) excludes 0.
- All crossings are reported. A rejection is an operator decision.
Reason: each tercile's crossing is noisier than the pooled one; the
original rule rejected about 55% of the time in a normal simulation in
which scaling held. Cost: small true differences can go undetected.
END D-295

BEGIN D-296
D-296 — Favorable target calibrator, liquidity provision only (T-24b)

Decided by the operator, 2026-12-16 (chat 22 decisions 6 to 8).
- Distance = net gain in entry spreads, grid 0.25 to 20.00, step 0.25.
  Touch: first VALID quote before the deadline quote with gain >=
  max(1, floor(x s)) ticks per share and time since the previous quote
  <= the quiet limit.
- Continuation = exit at the deadline minus take profit at the touch,
  priced by D-294 A4; the take carries FAVORABLE_EXCURSION.
- Support as D-294 A5. target = smallest x with mean continuation <= 0;
  80% interval, seed 1403.
- Reported: share of entries the engine disarms (fixed_disarmed); share of
  target touches later than a touch of the adverse centre.
- STOP, never clamp: NO_SUPPORT; NO_CROSSING; TARGET_INSIDE (target <= 1);
  DISARMED (more than 10% of entries).
ASSUMES: target and stop can be measured separately. Tolerable because
the later-than-centre share is reported. Falsified by a share above 20%.
Expires at T-26. Blast radius: one alpha's target.
END D-296

BEGIN D-297
D-297 — Policy assembly, curve files, T-25 order, rung T-24d

Decided by the operator, 2026-12-16 (chat 22 decisions 5, 9 to 12).
- Order: T, adverse, target; once each.
- favorable.form is fixed for all four alphas. The three informed-flow
  alphas declare target_spread_multiple 100, meant never to fire
  (evaluation.md section 1 (d)). In T-25 each FAVORABLE exit there is
  reported; more than 1% of entries is a STOP.
- fee_round_trip_ticks = ceiling of the median round-trip fee per share in
  ticks, at least 1. Fixed for all: cutoff 300 s, blind limit 30 s, quiet
  limit 5 s. More than 1% of engine entries exiting BLIND is a STOP. No
  ceiling is declared (D-244).
- Each calibration writes one canonical JSON curve file (sorted keys,
  UTF-8, one final newline). curve_ref = p14e_<alpha_id>_<first 12 hex of
  the file's SHA-256>. The file does not contain its own name. T-26 tests
  file, hash and values against the spec.
- T-25: legacy arm for the four alphas, feasibility gate, then calibration
  and the engine arm for the alphas that pass.
- T-24d (new, after T-24b, before T-25): the arm runner classes HORIZON
  and INVALIDATION as no-surcharge (contracts section 5; corrects D-280
  item 4); saves the calibrator's entries; builds the pricing settings
  from the config with a drift test; re-prices every legacy exit against
  its recorded fill (a mismatch is a STOP); one real engine exit runs
  through the runner; the D-294 ASSUMES is checked.
END D-297

BEGIN D-298
D-298 — Chat-22 findings, rule 153, and the T-24b prediction

- F-C22-1 (T-24d): p14e_arm_runner.py's reason classes omit HORIZON and
  INVALIDATION; an engine arm with such an exit reports STOP.
- F-C22-2 (operator decision after T-25 feasibility): fixed_disarmed and
  the trailing arm require a gain above entry spread + fees, but the gain
  is already net of the spread (INFERRED: the spread counts twice).
- F-C22-3 (RECORD, alpha research): sig_inventory_revert_v1's hypothesis
  and its signal comment give opposite meanings to positive asymmetry.
- F-T24r-5 closed: the operator did not confirm the instruction.
- Rule 153 (chat 21): a fail-first expectation is worked out node by node,
  from what each node's inputs exercise.
Pre-registered prediction (T-24b), against baseline_post-T-24x.json:
Changes: full 5645 -> 5669 passed (+24, the 24 tests of
  tests/conformance/test_p14e_calibrate.py, no parametrisation, no
  markers); prepush 5624 -> 5648 passed; -n 4 and CI Tests 5624 -> 5648;
  battery real deselected 5676 -> 5700; ruff format 838 -> 839.
Holds: 0 failed, 44 skipped, 2 xfailed (full); prepush 5 skipped, 61
  deselected, 1 xfailed; determinism 148; parity 64, changed 0;
  fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; total_files 260; n_modules 209; n_edges 718; public_symbols 642;
  total_sloc 51221; n_cycles 1; alphaleak 0; mypy 260; lint-imports 2 kept
  0 broken; universe 1; tests/docs 107; battery synthetic 125 passed, 12
  deselected; battery real 15 passed; Counter N 1; config register,
  contract and hooks unchanged.
Mechanism: one new tool under tools/exec and one new test file; no src/
  file changes and no production path imports the tool.
END D-298

BEGIN D-299
D-299 — Arm runner: saved runs, checks, day rules (T-24d)

Decided by the operator, 2026-12-17 (chat 22 decisions 13, 15 to 17 and 19
to 22). Evidence: census C22-3 at b8ad0d90. Code: tools/exec/p14e_runs.py,
scripts/p14e_arm_runner.py.
- R1 Each run saves its signals, orders, acks, risk verdicts, trace rows
  and position closes as tagged JSON, reads the file back and compares. Any
  difference is a STOP. Traces are on (D-252).
- R2 Pricing settings are read from the live router and saved with the run.
  This replaces D-297's drift test.
- R3 Every filled exit, both arms, is re-priced by D-294 A4 from its
  triggering quote. Any price, size or fee difference, or a retry, is a
  STOP. No allowance for the resting limit is needed: an exit sent before
  the router saw its quote counts one quote more, which can only turn a
  fill into a reject, never change a fill.
- R4 Entry = the fills of the order that opens a flat position. Its release
  quote is the last quote published before the fill. The tape is the quotes
  published on the bus; halted or blocked quotes are saved as skipped.
- R5 Engine arm: PositionClosed.entry_spread_ticks must equal the spread the
  calibrator computes (the D-294 ASSUMES). A difference is a STOP.
- R6 Exits: HORIZON and INVALIDATION join the no-surcharge class (contracts
  section 5; corrects D-280 item 4).
- R7 session_flatten_seconds_before_close is 60 in the four legacy configs
  and so in the engine arms built from them. A position open at the end of
  a run is a STOP. The legacy drift test (D-280 item 6) covers this third
  field. D-281 item 7 needs it: at 0 the flatten fires at 16:00 and the
  replay ends before 16:00.
- R8 Stop and session-flat orders carry no strategy_id. When a saved run is
  loaded for comparison they get the run's alpha id; the saved events are
  not changed. Valid because a run has one alpha.
- R9 A run is one day. In-sample and out-of-sample days must be HEALTHY with
  events and inside their D-259 range; checked before the cache is read. A
  half-day (2025-11-28, 2025-12-24) is refused. If the generated day list
  holds one, the 13:00 close comes back to the operator before T-25.
- R10 The run's session date is set by apply_backtest_session_dates_from_cli
  after the identity is computed. A resolved date other than the run's day
  is a STOP.
- R11 A run with no fill is a valid run with no trades, when the macro state
  is READY and the kill switch is off. The harness reports it as exit 2.
- R12 The day list is generated from the manifests: the D-259 symbols,
  HEALTHY, event_count > 0, before 2026-07-23. A later manifest is not
  opened.
END D-299

BEGIN D-300
D-300 — Signal value for the feasibility gate (completes D-281 item 10)

Decided by the operator, 2026-12-17 (chat 22 decision 14), before any 14E
run.
- Signal value = direction (+1 LONG, -1 SHORT) x strength of the entry's
  signal, linked by D-252.
- Forward return = the market's mid return in bps, not side-signed, by
  D-294 H1 at the alpha's horizon_seconds. An entry D-294 H1 does not count
  at that horizon is left out and counted.
ASSUMES: strength orders signals well enough for a rank IC. Tolerable
because direction carries most of the test; two alphas cap strength at 1,
so strong signals tie. Falsified by an alpha whose entries all have one
strength: report it as a direction test. Expires at the T-25 feasibility
report. Blast radius: one alpha's feasibility verdict.
END D-300

BEGIN D-301
D-301 — Chat-22 findings (2) and the T-24d prediction

- F-C22-4 (fixed in T-24d, R10): the arm runner never set the session date;
  bounds took 2026-03-26 from the calendar file name. Every session-hours
  check re-resolves by quote date, so no entry was blocked.
- F-C22-5 (fixed in T-24d, R8): exit_attribution groups fills by the
  order's strategy_id, so a legacy stop exit raised AttributionError.
- F-C22-6 (fixed in T-24d, R7): the session flatten could not fire inside
  an RTH replay, so legacy positions stayed open at the close, unmarked.
- F-C22-7 (RECORD): for an engine exit the calibrator's resting count is one
  quote lower than the router's; it matters only when exactly
  passive_max_resting_ticks - 1 quotes arrive before the order does.
- F-C22-8 (fixed in T-24d, R11): a day with no fill made the runner fail.
- F-T24b-2 closed by a direct test of sensitivity_pricings.
Pre-registered prediction (T-24d), against baseline_post-T-24b.json:
Changes: full 5669 -> 5685 passed (+16: 13 in
  tests/conformance/test_p14e_runs.py, 2 in
  tests/scripts/test_p14e_arm_runner.py, 1 in
  tests/conformance/test_p14e_calibrate.py; no parametrisation, no
  markers); prepush 5648 -> 5664 passed; -n 4 and CI Tests 5648 -> 5664;
  battery real deselected 5700 -> 5716; ruff format 839 -> 840.
Holds: 0 failed, 44 skipped, 2 xfailed (full); prepush 5 skipped, 61
  deselected, 1 xfailed; determinism 148; parity 64, changed 0;
  fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; total_files 260; n_modules 209; n_edges 718; public_symbols 642;
  total_sloc 51221; n_cycles 1; alphaleak 0; mypy 260; lint-imports 2 kept
  0 broken; universe 1; tests/docs 107; battery synthetic 125 passed, 12
  deselected; battery real 15 passed; Counter N 1; config register,
  contract and hooks unchanged.
Mechanism: tools, a script, tests and four 14E backtest configs that no
  test or run executes; no src/ file changes.
END D-301

BEGIN D-302
D-302 — In-sample run set and the previous-day fetch (T-24f)

Decided by the operator, 2026-12-18 (chat 22 decisions 23 to 29).
Evidence: censuses C22-4 (with its R continuation) and C22-5 at f30f6f3e.
Code: tools/exec/p14e_fetch.py, tools/exec/p14e_runs.py.
- F1 Without a cached previous session the regime model stays uncalibrated
  and every entry gate of the four 14E alphas fails closed
  (orchestrator.py:907-913; regime_gate.py:357). Only 33 of the 167
  in-sample symbol-days, on 9 dates, can trade.
- F2 Run set: an in-sample day is run only if its previous trading day
  (prior_trading_date) is cached, HEALTHY, with events. The list is
  generated by p14e_runs runnable; every other day is listed with its
  reason and not run.
- F3 Fetch: for each in-sample day whose previous day is not cached, that
  previous day, unless it is a weekend, a half-day (D-299 R9), an NYSE
  holiday (2025-11-27, 2025-12-25, 2026-01-01, 2026-01-19, 2026-02-16,
  2026-04-03, 2026-05-25, 2026-06-19, 2026-07-03) or on or after
  2026-07-23. Expected 116 symbol-days on 21 dates; any other count is a
  STOP before a network call.
- F4 Authorisation: one fetch run in T-24f by the executor, under the
  prompt line 'OPERATOR: in-sample previous-day fetch - AUTHORISED
  (D-302)'. It is the exception to contract lines 58-63 for that run
  only. tools/exec/p14e_fetch.py calls ingest_data once per symbol-day;
  MASSIVE_API_KEY comes from the environment and is never printed. No
  out-of-sample day is fetched or read (D-259).
- F5 Safety: a listed symbol-day already cached is refused. Every cache
  file is hashed before and after; any change to an existing file, a new
  file outside the list, or a fetched day not HEALTHY with events is a
  STOP. Rollback deletes exactly the files the run created, listed with
  their sha256, and only on the operator's word.
- F6 Fetched days join the in-sample list (D-259). Expected after the
  fetch: 283 cached symbol-days; 175 runnable on 36 dates.
- F7 F-C22-9 (RECORD): prior_trading_date skips weekends, not holidays
  (cache_replay.py:57-73). No src fix in 14E. In-sample 2025-12-01,
  2025-12-26 and 2026-01-20 stay unrunnable; out of sample 2026-08-03
  (previous day 2026-07-31, embargoed, never fetched) and 2026-09-08
  trade nothing in either arm. Closes F-T24d-2's 2026-07-31 question.
ASSUMES: a fetched day is the same data a fetch in November 2026 would have
given. Tolerable because every day must come back HEALTHY with events and
the existing files are unchanged. Falsified by a STOP in F5. Expires at the
T-24f stamp. Blast radius: the in-sample calibration days.
END D-302

BEGIN D-303
D-303 — The T-24f prediction

Pre-registered prediction (T-24f), against baseline_post-T-24d.json:
Changes: full 5685 -> 5693 passed (+8: 7 in
  tests/conformance/test_p14e_fetch.py, 1 in
  tests/conformance/test_p14e_runs.py; no parametrisation, no markers);
  prepush 5664 -> 5672 passed; -n 4 and CI Tests 5664 -> 5672; battery
  real deselected 5716 -> 5724; ruff format 840 -> 841.
Holds: 0 failed, 44 skipped, 2 xfailed (full); prepush 5 skipped, 61
  deselected, 1 xfailed; determinism 148; parity 64, changed 0;
  fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; total_files 260; n_modules 209; n_edges 718; public_symbols 642;
  total_sloc 51221; n_cycles 1; alphaleak 0; mypy 260; lint-imports 2 kept
  0 broken; universe 1; tests/docs 107; battery synthetic 125 passed, 12
  deselected; battery real 15 passed; Counter N 1; config register,
  contract and hooks unchanged.
Mechanism: two tools and tests, no src/ change; the cache grows outside the
  repository and no committed test reads the new days.
END D-303

BEGIN D-304
D-304 — Executor commit trailer

Decided by the operator, 2026-12-19 (chat 23). Evidence: census C23-0 Q1.
- Grok Build appends the trailer 'Co-authored-by: Grok Build
  <cursoragent@cursor.com>' to commits it writes. The trailer is accepted;
  every other part of a commit message is exactly as the prompt gives it.
  This covers f30f6f3e and 9cbb32d7; no ledger correction.
- The contract is unchanged. Removing the trailer needs a probe of a tool
  setting and a decision that supersedes this one.
END D-304

BEGIN D-305
D-305 — T-25 rung shape and the driver (T-25a)

Decided by the operator, 2026-12-19 (chat 23 decisions: shape A, driver
1a-5a). Evidence: censuses C23-1 to C23-3 at 9cbb32d7. Code:
tools/exec/p14e_t25.py.
- Shape: T-25a driver on constructed data; T-25b legacy arm and
  feasibility, stopping for the operator's decision (F-C22-2); T-25c
  calibration, engine arm and power. Raw runs stay under feelies-probes;
  committed results go to docs/architecture/target/out/exec/p14e/ from
  T-25b.
- plan: reads a runnable csv (p14e_runs runnable), configs, an arm and a
  runs root that must resolve outside the repository. Writes the run list
  csv (alpha_id, arm, config, identity, symbol, day, out) for runnable rows
  only, sorted by alpha_id, symbol, day; out =
  <runs root>/<alpha_id>/<arm>/<symbol>/<day>; identity from
  config_counter.identity. Prints ROWS, rows per alpha, the identities and
  the list's SHA256.
- run: one subprocess per row, sys.executable scripts/p14e_arm_runner.py
  with the row's arguments, sample in-sample. A row whose result.json has
  status CLEAN and the row's identity is skipped. A row folder that exists
  without result.json is a STOP before any launch. The first non-zero exit
  writes the status file and ends the command with that code. At the end
  it writes config_lines.txt: the distinct config_line.txt lines in list
  order. Prints DONE, SKIPPED, NO_TRADE (trades 0) and STOPPED.
- feasibility: per alpha, the saved legacy runs and their tapes;
  p14e_runs.feasibility_rows at the spec's horizon_seconds with the
  calibrator's cutoff (CUTOFF_SECONDS); p14e_stats.feasibility; the count
  left out; the number of distinct strengths (one = reported as a direction
  test, D-300); delta (D-281 item 8) from the half-spread in bps of the mid
  at each entry's last VALID quote at or before its release quote. Writes a
  rows csv per alpha and feasibility.json (sorted keys, one final newline).
- calibrate: one alpha, its legacy entries and tapes: horizon, adverse
  with the A9 variants, spread scaling, target for liquidity_provision only
  (archetypes from D-274), fee_ticks, assemble_policy; writes the curve file
  <out dir>/<curve_ref>.json, the exit_policy json and, by write_engine_arm,
  the engine config under the runs root. A calibrator STOP token or a raise
  writes the result and exits 3 (F-T24b-1).
- power: pairs legacy and engine runs (exit_attribution.attribute,
  p14e_stats.pairs), the item-1 cluster standard error, delta from
  feasibility.json, power_gate with a required --oos-sessions whose value
  T-25c's design sets.
END D-305

BEGIN D-306
D-306 — Chat-23 finding and the T-25a prediction

- F-C23-1 (fixed in T-25a): config_counter.py:44 matched headings with
  ^## (T-\d+)\b, so a lettered heading (T-24a to T-24f, T-25a to T-25c)
  never matched and its CONFIG lines were filed under the last unlettered
  heading (## T-23). The pattern accepts one optional lower-case letter
  after the number. N was not affected.
Pre-registered prediction (T-25a), against baseline_post-T-24f.json:
Changes: full 5693 -> 5706 passed (+13: 12 in
  tests/conformance/test_p14e_t25.py, 1 in
  tests/conformance/test_config_counter.py; no parametrisation, no
  markers); prepush 5672 -> 5685 passed; -n 4 and CI Tests 5672 -> 5685;
  battery real deselected 5724 -> 5737; ruff format 841 -> 842.
Holds: 0 failed, 44 skipped, 2 xfailed (full); prepush 5 skipped, 61
  deselected, 1 xfailed; determinism 148; parity 64, changed 0;
  fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; mypy 260; lint-imports 2 kept 0 broken; universe 1; tests/docs 107;
  battery synthetic 125 passed, 12 deselected; battery real 15 passed;
  Counter N 1; config register, contract and hooks unchanged; every other
  field of the baseline capture.
Mechanism: one new tool under tools/exec, a one-line pattern change in
  another, and tests; no src/ file changes; no 14E data is read.
END D-306

BEGIN D-307
D-307 — T-25b legacy arm: run plan, pilot, the N commit, prediction

Decided by the operator, 2026-12-19 (chat 23: 1a, 2a, 3a, 4a and (a)).
Evidence: census C23-5 at 26ff5295; D-305.
- Lists: one run list per alpha (plan once per legacy config); runs root
  %USERPROFILE%\feelies-probes\C23-6\T-25b\arms; the lists run one at a
  time, detached (contract 137-151).
- Pilot: the first row of each list as one detached run before the rest;
  time per run, bytes per run folder and free disk reported; the
  operator's go before the four lists. A projected 700 runs above half the
  free space of the runs drive is a STOP. Pilot rows are skipped on resume
  and counted like any run.
- Gate: boundary. Stops after the pilot and after the feasibility report,
  for the operator's decision (F-C22-2) before the ledger.
- Committed results: docs/architecture/target/out/exec/p14e/feasibility.json
  and one <alpha>.feasibility_rows.csv per alpha. Run lists and raw runs
  stay under feelies-probes; each list's sha256 goes in the ledger.
- The N commit: the ledger commit carries the four CONFIG lines, the
  register written by config_counter.py --write, the plan line Counter N
  1 -> 5, and test_committed_ledger_n's pin 1 -> 5. Inside that commit the
  pin fails first (quoted), then passes. Both captures precede the
  ## T-25b heading (contract 135); the post capture predates N's move. It
  is checked after the commit by test_config_counter.py and the prepush
  gate; CI on the PR head is the full-suite check.
Pre-registered prediction (T-25b), against baseline_post-T-25a.json:
Changes (ledger commit only): Counter N 1 -> 5 (four legacy in-sample
  identities, one per alpha, all distinct); the register gains four rows
  and its sha256 changes; plan Counter N line 5; the pin 5. No test count
  changes.
Holds: full 5706 passed, 0 failed, 44 skipped, 2 xfailed; prepush 5685
  passed, 5 skipped, 61 deselected, 1 xfailed; -n 4 and CI Tests 5685;
  determinism 148; parity 64, changed 0; fingerprint
  261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97, files
  1; mypy 260; lint-imports 2 kept 0 broken; universe 1; tests/docs 107;
  battery synthetic 125 passed, 12 deselected; battery real 15 passed,
  5737 deselected; ruff format 842; contract and hooks unchanged; no src/
  change; every other field of the baseline capture.
Not predicted: the feasibility verdicts, judged by D-281 item 10 and
  D-300.
Mechanism: arm-runner runs on cached in-sample days write outside the
  repository; the committed results are data files; the N commit moves the
  counter and its three checks together.
END D-307

BEGIN D-308
D-308 — T-25b amendment: results not produced; feasibility verdicts

Decided by the operator, 2026-12-20 (chat 23: D1a, D2a). Evidence: T-25b
evidence C23-6\T-25b (lists, summary.txt, diag.txt); census C23-7.
- The feasibility command aborted (F-C23-2), so the five p14e result files
  were not produced and leave FILES (12 -> 7). Verdicts are recorded in the
  ledger from generated output: summary.txt, diag.txt and
  sig_benign_midcap_v1's printed feasibility line.
- Verdicts (D-281 item 10, D-300; in-sample legacy arm, 175 symbol-days):
  sig_benign_midcap_v1 fails: 195 entries, mean daily IC 0.0941, 95% lower
  bound -0.0883.
  sig_hawkes_burst_v1 fails: 0 entries; its 12 directional signals were all
  below the edge-cost gate.
  sig_inventory_revert_v1 fails: 0 signals and 0 entries. Its sensors are
  registered and its features built (C23-7 Q6-Q8). INFERRED: its spec
  defaults need |asym_z| above about 4.43 in a normal regime to clear its
  5.5 bps cost floor; not measured (F-C23-4).
  sig_kyle_drift_v1 fails: 3 entries.
- No alpha passes; T-25c has no input. The campaign's next step is an
  operator decision (F-C22-2 and the campaign direction), outside T-25b.
- F-C23-2 (RECORD, tooling): p14e_t25.py:288 lets the ValueError of
  p14e_stats.feasibility (fewer than 2 days with at least 3 entries) abort
  the report, leaving earlier alphas' rows csv behind.
- F-C23-3 (RECORD): run writes config_lines.txt beside the list, so lists
  sharing a folder overwrite it.
- F-C23-4 (RECORD): sig_inventory_revert_v1 emitted no signal in 175 runs;
  cause INFERRED as its threshold; sensor values were not recorded.
- D-307's prediction is unchanged.
END D-308

BEGIN D-309
D-309 — Campaign 14E closes without a switch-on (T-29)

Decided by the operator, 2026-12-21 (chat 24; option A; items 1-8 as
recommended).
Evidence: censuses C24-0, C24-1 and C24-2 at
588378a7d4e07e21915a289be421e5501073c4da; D-308; T-25b evidence
%USERPROFILE%\feelies-probes\C23-6\T-25b\.
1 Verdict: 14E closes without a switch-on. No alpha passed feasibility
  (D-308). Campaign 15 does not start (evaluation.md:173). No bar, gate,
  threshold or prediction was changed.
2 sig_benign_midcap_v1: the D-281 item 10 test used 26 days, about 7
  entries per day (180 of 195 entries). It could not detect a true IC below
  about 0.18 (the half-width t x SE). The dispersion of its daily ICs equals
  the dispersion with no signal and the same day sizes. The result is
  evidence neither for nor against edge.
3 sig_hawkes_burst_v1, sig_inventory_revert_v1 and sig_kyle_drift_v1 are
  inert by spec on this data: 12, 0 and 7 directional signals in 175
  symbol-days. sig_inventory_revert_v1's regime gate requires dominant
  normal and P(normal) > 0.65 as literals (its alpha.yaml line 173);
  configs/bt_multialpha.yaml lines 79-82 state a mean P(normal) of about
  0.31 on this data (ASSUMED, not measured in 14E).
4 Regeneration: the item-2 figures are computed in T-29 by a probe script
  outside the repository, over
  C23-6\T-25b\discarded\sig_benign_midcap_v1.feasibility_rows.csv (SHA-256
  EBAB2FFB580398191A5DF30B4CFE036547A1A8756B1D69419C27C10FBC994803), with
  tools.exec.p14e_stats.feasibility and
  feelies.research.forward_ic.spearman_ic, plus a no-signal null of 2000
  draws, seed 1400.
5 Findings: F-C23-4 closed, cause gated off by spec (item 3). F-C22-3
  carried to alpha research, with alpha.yaml line 13. F-C22-2 moot (engine
  arm not run). F-C23-2 and F-C23-3 recorded and closed with the driver, not
  fixed. F-C22-9, F-T24d-2, F-T24d-3 and F-T24f-1 closed as not reached
  (T-27 not run). F-C24-1 open: the executor shell cannot reach
  github.com port 443 (census C24-0 Q2).
6 For any successor campaign: at about 7 entries per usable day, a true IC
  of 0.05 at 80% power needs on the order of 250 or more usable days. Its
  feasibility rule is fixed before its data is read.
7 Unchanged: the out-of-sample window stays unread (contract lines 61-64);
  contract v10 and the hooks bind until a successor rung; PR #323 stays
  draft; counter N stays 5; the config register is unchanged.
8 Plan rows T-25c, T-26, T-27 and T-28: not run (D-309). T-29: this rung.
Pre-registered prediction (T-29), against the pre capture:
Changes: decisions.md gains this entry; plan rows 53-57 change text only
(76 LF unchanged); the ledger gains the T-29 entry.
Holds: every field of the baseline capture (full 5706 passed, 44 skipped,
2 xfailed; determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97);
prepush 5685 passed, 5 skipped, 61 deselected, 1 xfailed; -n 4 5685
passed; mypy 260 source files; lint-imports 2 kept, 0 broken; universe 1
passed; ruff format 842 files; counter N 5; config register sha256
05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa;
contract and hooks unchanged.
Probe (item 4), against the rows file: mean 0.09406490944952482 and lo
-0.08830331620544739, exactly as in the T-25b feasibility log; days_used
26; entries 195; entries on used days 180; entries per used day min 3,
median 7, max 12; SE 0.0885; t 2.0595; half-width 0.1824 (4 dp); passed
False. APP only: days_used 23, mean 0.0571. Without APP: days_used 10,
mean -0.1048 (4 dp). Null SE 0.0886 within +/- 0.005.
Mechanism: documentation, and a probe outside the repository; no code or
configuration change.
END D-309

BEGIN D-310
D-310 — Production architecture locked, version 1.4 (LOCK-1)

Decided by the operator, 2026-12-24 (production review, chat 1).
Evidence: the review R0 to R8 in docs/architecture/target/production/, read
at 025bd0bec67821c005c07f0387c47467f2230808. Read, not run.
1 The text to build from is
  docs/architecture/target/production/feelies-production-book.md, version 1.4,
  234 rules, sha256
  0e0172e0aae4e9c3bd620db5326a5ae4b9c5382884115ea43b8c2ad065002766.
  Aim: live trading at minimum size with few symbols, after a paper stage.
2 A contract in the book changes only by a decision of the operator with a
  reason, the rules touched and a new version (REL-2). Numbers follow NUM-1.
  A step that cannot be built as written stops and reports.
3 Where the book differs from an older design sheet, the book wins (REL-3).
  Where the review R1 to R8 differs from the book, the book wins.
4 The work continues as campaigns B0 to B7 (book, section 26). Campaign 15 is
  not started; B3 takes its place.
5 The review found 206 gaps, 74 of them SAFETY: production/findings.csv, one
  row and one campaign each. A new finding joins the list with a campaign and
  is not fixed on the way (BLD-2).
6 PAPER stays off until B6 is closed (PAP-1). At this commit nothing in the
  code prevents it from starting; the first code change of B0 does.
Limits: nobody independent has read the final wording of repairs J1 to J10.
What is assumed of IBKR is listed in section 28 of the book and is tested
before B5.
Supersedes: none.
END D-310

BEGIN D-311
D-311 — Strategy results are no evidence for architecture

Decided by the operator, 2026-12-23 (production review, chat 1; plan,
sections 2 and 7).
1 No P&L, IC, entry count or feasibility verdict of a strategy is evidence
  for an architecture decision, nor a reason to change a contract (REL-2).
2 The present alphas and recorded days serve to test the platform end to end.
  Scripted strategies supply the traffic for proofs (SWI-4).
3 Whether a strategy may trade is a separate question with its own rules
  (book, section 24).
Supersedes: none. D-17 is changed by D-312.
END D-311

BEGIN D-312
D-312 — Earlier decisions that the production book changes

Decided by the operator, 2026-12-23 and 2026-12-24 (production review, chat
1). Evidence: book, section 27; R7, component 1.
Each change takes effect when the named campaign builds it. Until then the
code and the pinned results stand as they are.
1 D-17 and evaluation.md section 4: the position engine is switched on by
  scripted tests (SWI-1). Its exits are judged with each strategy (STR-12).
  The bar of evaluation.md section 4 no longer gates the switch-on. B3, B7.
2 D-78: prices are kept in units of 1/10,000 dollar; a finer price is
  recorded and flagged and never stops anything (FIL-8). B1.
3 D-106 and D-217: the engine no longer retries an exit. Engine 9 alone
  retries (PLN-4). B2, B3.
4 Amendment A-02 (backtest only): the engine may run in paper and live after
  B6 is closed.
5 One update per quote (contracts.md): the clock is a second input (ENG-5).
  B1, B3.
6 RT.KILL_SWITCH, "a killed platform holds its book"
  (phase3_flow_gating.md): CLOSE ALL closes positions; only TAKE OVER leaves
  them to a person (sections 17 and 18). B4, B6.
7 D-309 item 6 (250 usable days): too few. See D-313.
8 D-308, and D-309 items 3 and 5: see D-313.
9 The promotion thresholds in the code (promotion/evidence.py) are replaced
  by section 24. B7.
10 G40, "no god orchestrator": reopened. It is measured by ownership, not by
  imports (ARC-1, ARC-2). Closed when B4 shows that the kernel decides
  nothing.
11 Pinned reference results may move in B1 to B5, each time as a declared
  break that is predicted first (BLD-3). Each move still needs its own
  operator decision entry with the old and the new value. B6 may not move
  them.
12 The day's peak equity is no longer used: loss limits count from the start
  of the day (LIM-3). Safety exits no longer outrank strategy exits: all exits
  have one urgency (PLN-2). B2, B4.
Supersedes: D-17, D-78, D-106 and D-217 as stated, each from its campaign on.
END D-312

BEGIN D-313
D-313 — Correction of D-308 and D-309 (items 3, 5 and 6)

Decided by the operator, 2026-12-24 (production review, chats 1 and 2).
Evidence: F-R8-22 and F-R6-6 in production/; code read at 025bd0be. Read,
not measured. No run was repeated. D-308 and D-309 stay as written.
1 Cause of the missing signals of sig_inventory_revert_v1 (D-308, F-C23-4;
  D-309 items 3 and 5). It is not established. Two candidates are known:
  a the regime gate of the alpha, as D-309 item 3 says. It would be enough if
    P(normal) never passed 0.65 at a decision; that value was assumed;
  b two of its features can practically never become ready. platform.yaml
    gives quote_replenish_asymmetry and quote_hazard_rate a window of 5
    seconds and asks for a span of at least 5 seconds. The sensors drop every
    quote older than 5 seconds, so a quote exactly 5 seconds old would be
    needed (sensors/impl/quote_hazard_rate.py, update). A feature that is not
    ready keeps the gate off and the signal back (signals/horizon_engine.py),
    so this is enough by itself. No alert reports it.
2 F-C23-4 stays closed. Its cause reads "not established" instead of "gated
  off by spec". F-R8-22 carries the defect to B7.
3 D-309 item 6 is wrong. At about 7 entries a day, an IC of 0.05, two-sided
  5% and 80% power need about 3,143 independent entries, so about 450 days;
  with the test that was used (one IC per day, standard deviation about 0.45
  over days) about 640 days. With 250 days the power is about 42% with that
  test. The number of days for the next test follows RDY-2 and STR-3.
4 Unchanged: no alpha passed feasibility, campaign 14E closed without a
  switch-on, counter N stays 5. This entry says nothing about whether any
  strategy has an edge.
Supersedes: D-309 item 6; the cause stated in D-309 items 3 and 5 for
sig_inventory_revert_v1.
END D-313

BEGIN D-314
D-314 — How the lock enters the repository; older findings

Decided by the operator, 2026-12-24 (production review, chat 2).
Evidence: census PR2-0 at 025bd0be, all values matched.
1 Two steps. LOCK-1 brings the documents. LOCK-2 changes only the standing
  contract, to version 11, because the contract changes only through its own
  rung (contract version 10, lines 9-10).
2 Both are recorded in phase14e_calibration.md and LEDGER_14E.md. The new plan
  and ledger for B0 to B7 bind from the merge of LOCK-2.
3 The test counts of T-29 (5706 passed, 44 skipped, 2 xfailed) are confirmed
  by the pre capture of LOCK-1. A difference is a STOP.
4 B0, step 1, reads 55 older findings in full and gives each a campaign or
  closes it with a reason: the 48 open rows of P-14E_findings_register.csv and
  the 7 unresolved review threads of PR #323, comments 4780549748,
  4810927111, 4810927113, 4810927120, 4868120416, 4868120421 and 4903334304.
  They are not part of the 206. B1 does not start before that.
Supersedes: none.
Pre-registered prediction (LOCK-1), against the pre capture:
Changes: 37 files. New in production/ (22): the book, the handover model, the
review plan, R1 to R7, the five pages of R8, its four instructions, SHA256SUMS
over these 19, findings.csv and build-plan.md; LEDGER_PROD.md and two
captures. Changed: decisions.md 4142 -> 4324 LF; phase14e_calibration.md 76 -> 78
LF; nine older sheets, two lines each at the top; LEDGER_14E.md.
Holds: every field of the baseline capture (full 5706 passed, 44 skipped,
2 xfailed; determinism 148; parity 64 constants, changed 0; fingerprint
261f203f547c04adc3faeca4132fc3f5057deed3bcb223ff7304677e39e1ba97); prepush 5685
passed, 5 skipped, 61 deselected, 1 xfailed; -n 4 5685 passed; mypy 260 source
files; lint-imports 2 kept, 0 broken; universe 1 passed; ruff format 842 files;
counter N 5; config register sha256
05e2293c8a4e9025a04d89aa38495f09d4ffeb6eea4a6cd88e733329a82489fa; contract
version 10 and hooks unchanged.
Mechanism: documentation. The one Python file lies under docs/, where no check
and no test reads it.
END D-314

BEGIN D-315
D-315 — Claude may read a pinned source snapshot

Decided by the operator, 2026-12-23 for the review; extended to campaigns B0
to B7 on 2026-12-24 (production review, chat 2).
1 The operator exports it with git archive from one named commit into
  %USERPROFILE%\feelies-probes\. Its SHA-256 and the commit id stored in the
  zip are checked before use.
2 Claude only reads, searches, parses and hashes. Claude does not run platform
  code from it and changes nothing in it. The executor does all edits, tests
  and captures.
3 Every statement from it names the commit, file and line. For a step the
  executor prints the cited lines at the step's base before any commit. If
  they differ, the repository wins.
4 A snapshot holds no market data and no secrets. The closed window
  2026-07-23 to 2026-10-30 stays unread.
Supersedes: none. The playbook records it at its next version.
END D-315

BEGIN D-316
D-316 — main changes after each campaign

Decided by the operator, 2026-12-23 (R7, component 4, option A; REL-1).
1 Steps are merged into arch/exec, as before. After each campaign the operator
  merges arch/exec into main: full check run, all review threads answered,
  tiers 1 to 3 of the tests green as far as they exist.
2 PR #323 stays a draft until B0 closes. Then the operator merges it, and a
  new standing draft PR from arch/exec to main opens, because the check runs
  of arch/exec start through it.
3 PAPER and LIVE run only from a tagged version on main. Going back means
  running the tag before, never during a session with an open position.
Supersedes: D-309 item 7, for PR #323 only, from the close of B0.
END D-316

BEGIN D-317
D-317 — Contract version 11 for campaigns B0 to B7 (LOCK-2)

Decided by the operator, 2026-12-24 and 2026-12-25 (production review, chat 2).
Evidence: version 10, sha256
026636318903194e239d6649b0dfdac5c5e9e2db55d05e98e2ed41e91ba06162; the book;
D-310 to D-316.
1 .cursor/rules/exec-guardrail.mdc version 11 replaces version 10. It binds
  from the merge of LOCK-2. Version 10 binds LOCK-2 itself.
2 Kept unchanged: merge gates and guard of 1350 s, CI watch threshold 92.84,
  long-run method, closed window, stamps, engine independence, the limit of 3
  merged steps per chat.
3 Added for the build: PAPER and LIVE stay off until B6 is closed; no strategy
  result as a reason; no backtest of a day that is not cached; a broken version
  for every safety rule; how a finding is closed; one merge at a time across
  both tracks; pins move only in B1 to B5; new plan, ledger and gap list; main
  changes only at the close of a campaign.
4 Settled from the 14E ledger and decisions: F-C20-3 (moot, that plan is
  closed), F-C21-1 (version in the body), F-T24c-2 (draft against commit),
  F-T24s-1 (no amend; a second spec commit), F-T24w-2 (when the profile is
  refreshed), and the addition to G3 from D-278.
5 Taken over from practice: cited lines are printed before the spec commit
  (D-315); ruff before each code commit; the pre capture is held outside during
  the post capture; the hook sentinel after every update of the executor's app
  (D-272); quoting and JSON rules for PowerShell 5.1.
6 Counter N stays 5. A run of an alpha configuration that is not registered is
  a STOP, because the counter reads LEDGER_14E.md only.
Supersedes: contract version 10 (D-264, D-267).
END D-317

BEGIN D-318
D-318 — The older findings: 67, not 55; where each one goes (B0-1)

Decided by the operator, 2026-12-26 (production review, chat 2; option A, and
the list).
Evidence: P-14E_findings_register.csv; D-309; the ledgers; the source at
025bd0bec67821c005c07f0387c47467f2230808, read and not run.
1 Correction. Page R7 of the review says that the 12 entries carried into
  campaign 14E were closed by D-309 item 5. D-309 names none of them, and
  LEDGER_14E.md names none. So 60 rows of the register are open, not 48:
  BACKLOG 25, CARRIED-PAPER-LIVE 19, OPERATOR-POLICY 4 and CARRIED-14E 12. With
  the 7 review threads of PR #323 that makes 67. This holds wherever D-314 item
  4, page R7 or section 26 of the book says 48 or 55. The frozen pages stay as
  they are.
2 Each of the 67 has one line in production/older-findings.csv: 38 are placed
  in a campaign and have a row in findings.csv; 29 are closed there with a
  reason. That file is the last state of the register. The register itself
  stays as generated.
3 Two rows of the register were closed before and never updated: F-P39-1 by
  D-208, F-P51-1 by D-227.
4 New SAFETY rows: F-P23g-9 (B4), PR323-4903334304 (B3) and F-P23c-l (Later;
  ARC-7 refuses portfolio strategies in paper and live).
5 Three tooling findings of recent rungs get a row in B0: F-C24-1, F-LOCK1-1
  and F-LOCK2-1. findings.csv then has 247 rows, 77 of them SAFETY.
6 B0 gets the rung B0-10 for the hook guard. The operator alone runs push and
  merge, before and after it.
7 The threads on GitHub are answered and resolved when their row is closed, at
  the latest at the close of B0 (D-316).
Supersedes: D-314 item 4 for the number and the list of findings. B1 still does
not start before all of them are placed.
END D-318

### D-66 pre-registered prediction

```
Moves (exactly these three of the 64):
  _BASELINE_FILL_COUNT         20 → 10
  _BASELINE_NET_PNL            103.93 → 24.61
  _BASELINE_TRADE_PARITY_HASH  0601295a20b518ea4b6997cbd1aff145049570de044a0766a16b566a3ba17df3
                               → 18f6bb4ecd7b1b1aad5158077cd6ebbc3e6db27fdab2e2effaf5a74e98545bfb
Unchanged: every other constant, including _BASELINE_CONFIG_HASH (bb67b1c7…) and _BASELINE_DATA_VERSION
(cache:2364ef7fe41c27d9).
Direction: fills down, net down.
Mechanism: regime emissions fitted on 2026-03-25 RTH (50636 quotes) instead of 2026-03-26.
Any other constant moving, or any predicted value not reproduced exactly → STOP, status reverted.
```

### P-22a1 pre-registered prediction

```
64/64 parity constants unchanged.
S-09 pin tests/position_engine/test_p10_contract_surface.py _GATE_FIELDS:
  (cell_id, rail_sequence, gate, outcome, reason, form, proposed_price_cents,
   reference_ticks, reference_sequence, drawn_level_ticks)
  → the same tuple plus suppressions.
Named with that pin, not among the 64 (S0; a suppressions field changes dataclass
field names, and the manifest fingerprint hashes names):
  PINNED_PAYLOAD["GateDecision"] in tests/conformance/test_schema_drift.py
    gains suppressions in the same position.
  EXPECTED_MANIFEST_FINGERPRINT
    7a4739fe3f55821fdfaddc3d3183a0bf86de04eced612ddb0b97ca2eb7d9e8a3
    → 3ae15104be83658f18aa5ebd982c171d6487aee411654e10ce5d8bd2dc9c8c5f
Annotation widening does not move a hashed pin (the fingerprint hashes names, not
types; event_schema_hash covers NBBOQuote and Trade only).
Nothing else moves.
```

### P-22a2f pre-registered prediction

```
64/64 parity constants unchanged.
Nothing else moves.
Before the F-P13b xfail the capture baseline is RED
(test_two_alphas_hold_live_targets_on_one_symbol).
After the xfail the capture baseline is GREEN.
```

### D-167 operator declaration

```
OPERATOR DECLARATION — P-23d
I, Lei (operator), declare the legacy-oracle break under evaluation.md §2, the second exemption under D-66.
Oracle (bt_app.yaml, APP 2026-03-26): 10 fills / net 24.61 / trade hash 18f6bb4e…5bfb  ->  10 fills / net 26.61 / trade hash c95f4e5c… (the full 64-hex as recorded in E0 cd1742e92174c8919c247a1dffc0aed2872d8561).
Mechanism: the passive-drain draw is keyed on market content only. order_id and the per-order ticks_at_level are removed from the seed, so orders at the same side, level and event share one draw (comonotone). Order ids are unchanged.
Pre-registration: E0 at cd1742e92174c8919c247a1dffc0aed2872d8561, committed before the pre-capture and before the production change. Exact-match check passed at 6560d2ca486b54ce86bc2118b71ce35a8fd88a48 (CI run 36861229919 success; Bugbot success).
Interpretation: the 32-draw ensemble has essentially the same expected net under both models (old about 26.65, C about 26.63). This break replaces one realization with another. It is not an economic improvement and must not be cited as one.
Backlog note: raise the rewritten off_level property test to 64 salts (old-seed precondition-met count was 8, exactly the floor).
```

### D-181 operator declaration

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

## Findings

| Id | Date | Rung | Finding |
|---|---|---|---|
| F-P13 | 2026-09-26 | P-13 | The legacy oracle's net fell 103.93 → 24.61 under causal calibration. Any research result on the regime-gated or regime-sized backtest path before P-13 is to be re-run causally before campaign 15 relies on it. |
| F-P13b | 2026-09-26 | P-13 | test_two_alphas_hold_live_targets_on_one_symbol previously passed only through the removed same-session scan. Its fix is the D-63 live wiring (paper/live campaign). Non-gating. P-22a2f marks it xfail(strict=True) until that wiring lands. |
| F-P22a2f | 2026-09-28 | P-22a2f | The backtest router rejects a MARKET order submitted on a crossed or locked quote rather than deferring it to the next usable quote. Logged for the execution-simulator rung. Legacy APP session (bt_app.yaml, 2026-03-26): 0 of 10 orders were submitted while the quote at submit was CROSSED or LOCKED, so the reject path did not run. |
| F-P13c | 2026-09-26 | P-13 | The populate step's 2026-03-25 backtest exits 2 because 2026-03-24 is uncalibrated (D-67). Handled per B6: populate calls ingest_data, which writes the cache and does not run that backtest. |
| F-R1 | 2026-09-28 | P-22a2 | Closed by P-23b2 (PR #278). Fill-report latency is the parameter fill_report_latency_ms. None is today's immediate poll. Opened for P-23. Not fixed on the P-22a2 rung. |
| F-R2 | 2026-09-28 | P-22a2 | An aggressive fill is priced on the first quote at or after arrival, not the quote prevailing at arrival. Opened for P-23. Not fixed on this rung. |
| F-R3 | 2026-09-28 | P-22a2 | ACKNOWLEDGED is published at clock C and stamped C plus the fill latency. Opened for P-23. Not fixed on this rung. |
| F-T1a | 2026-09-29 | T-1 | PAPER mode only warns when `ib_port` is 4001 (`bootstrap.py`) and does not check managed accounts. Not fixed here. Owner: the paper campaign (D-63). |
| F-T1c | 2026-09-29 | T-1 | Captures before T-1 ran live network tests and, during RTH with the gateway up, order-placing tests. Historical baselines include those live outcomes. |
| F-S1a | 2026-09-30 | P-23a | Feed, entry, and report latencies are uncalibrated defaults. Calibrate them from paper sessions. Owner: the paper campaign (D-63). |
| F-S1b | 2026-09-30 | P-23a | Aggressive fills are published at the first quote after arrival, up to 3.1 s late. Knowledge is late but conservative. The R1 machinery is P-23b. |
| F-P23b-a | 2026-10-01 | P-23b | Closed by P-23b3 (PR #280, merge 8277290f5afc1370fddd16d09ceffbeb43bfb9ce). A resting limit that is marketable on arrival takes the arrival book. The taker slice is the submit-time fee and an empty reason. There is no liquidity-side field to set (F-P23b3-4). |
| F-P23b-c | 2026-10-01 | P-23b | HIGH. order_id derives from the global orchestrator sequence, and the passive drain RNG is seeded with order_id, so any change in earlier event counts reshuffles every later passive fill. It breaks common random numbers, sensitivity sweeps, and pre-registration. Owner: P-23d, census first, before P-23b2. P-23d moves the legacy oracle, because order_id is in the trade hash and the oracle fills are passive drains; that move requires the operator's explicit decision. |
| F-P23c-a | 2026-10-02 | P-23c1 | The lateness floor is the 20 ms visibility delay. |
| F-P23c-b | 2026-10-02 | P-23c1 | The lookahead count of 788 is the trigger stamp; feature math drops ts > T. |
| F-P23c-c | 2026-10-02 | P-23c1 | A backtest-only timer breaks I3 and is not live's IdleTick. |
| F-P23c-d | 2026-10-02 | P-23c1 | Carryover release by any symbol's NBBOQuote (orchestrator.py:5562, :4218). |
| F-P23c-e | 2026-10-02 | P-23c1 | HIGH. On the single-alpha path, an order is priced and sized from another symbol's quote (orchestrator.py:1305, :2002; the portfolio path guards at :2069). 7/10 orders in the P3c run. Latent in all single-symbol pins. Owner: P-23c2. |
| F-P23c-f | 2026-10-02 | P-23c1 | Research labels are anchored at T (scripts/sensor_feature_ic.py:327), while actuation occurs at T + closure lateness + release wait. IC overstates capturable edge. Research backlog: report IC from the actionable time. |
| F-P23c-g | 2026-10-02 | P-23c1 | No current-schema multi-symbol dataset produces orders. Every multi-symbol day is old schema 8ff53428. Coverage gap; a fetch needs operator authorisation. |
| F-P23c-h | 2026-10-02 | P-23c1 | Closure lateness depends on the universe (APP p50 294 ms alone vs 95 ms in 8 names, 2026-04-10). |
| F-P23c-i | 2026-10-02 | P-23c1 | IdleTick cadence is 1.0 s (massive_ws.py:104); a live boundary timer is fake-clock testable. |
| F-P23c-j | 2026-10-02 | P-23c1 | The census full-gate run was not on the final patch d0512145781bd88e8f1083008c2997a98eac476f427a7a7e2f33a9346477bd4f. preflight_prepush.txt at 10:31 is a green gate before that file existed. d_gate.xml at 12:19:37 fails six tests on a prototype that imported feelies.core.clock and passed clock into ProbeEngine. The exported patch, written at 12:22:21, does neither. No full-gate log is dated after it. |
| F-P23c-e | 2026-10-03 | P-23c2 | Closed by this rung. A held single-alpha signal is released only by an NBBOQuote of its own symbol, and is priced and sized from that quote. Horizon closure stays global. The portfolio path is untouched. |
| F-P23c-k | 2026-10-03 | P-23c2 | The expiry anchor is the trigger stamp (`orchestrator.py:4226`), not nominal T. A universe-dependent margin remains at expiry: the signal stays eligible for (trigger − nominal T) past a nominal-T expiry. That margin is the closure lateness and depends on the universe (F-P23c-h). Recorded. Not fixed. |
| F-P23c-l | 2026-10-03 | P-23c2 | On the portfolio path, the guard at orchestrator.py:2069 covers opening legs only while B4 is armed. Reducing legs and a disarmed gate return before the check (:2062–:2064). A refused leg is dropped while sibling legs submit. An intent whose legs are all refused is abandoned (:4046, trigger portfolio_intent_all_legs_skipped_pending). A census is required before any PORTFOLIO alpha is wired. |
| F-P23c-m | 2026-10-03 | P-23c2 | Measured actuation delays, unchanged by this rung. Oracle signal-to-order 1058/3014/3075 ms (n=10). R-FIX 460/5441/5925 ms (n=33). |
| F-D1-1 | 2026-10-03 | P-23e | CROX trade-sequence duplicate pairs; no effect on replay identity (F-P23e-3). |
| F-D1-2 | 2026-10-03 | P-23e | Closed by this rung. |
| F-D1-3 | 2026-10-03 | P-23e | Order ids move with universe width (identity track). |
| F-P23e-1 | 2026-10-03 | P-23e | The "digest" label in D-1 was not the operator config hash. The definition to use is the report field `config_hash (cfg)`: `compute_config_hash` of the resolved PlatformConfig, which is `snapshot().checksum`. |
| F-P23e-2 | 2026-10-03 | P-23e | Cold start is the opening boundary-0 fan-out, 5 ticks, ending at each symbol's first quote. |
| F-P23e-4 | 2026-10-03 | P-23e | test_g45_keep fails on any src edit until the profile is refreshed. |
| F-P23e-5 | 2026-10-03 | P-23e | `-m battery_real` at 60cfc37c collects 12 node ids, identical to the P-23c2 EXEC verification list, including test_reference_app_i2_only_pending. The count was not 11. |
| F-P23e-6 | 2026-10-03 | P-23e | HIGH, next rung. session_open is the first merged event (backtest_runner.py:197) and the horizon grid fans out from it (horizon_scheduler.py:291), so boundary timestamps depend on the universe. |
| F-P23e-7 | 2026-10-03 | P-23e | HIGH, paper campaign. Paper/live does not calibrate (run_paper.py:212, orchestrator.py:889-895). Backtest and live regime behaviour differ. |
| F-P23e-8 | 2026-10-03 | P-23e | No minimum-sample rule for a per-symbol fit. The runner includes every symbol with at least one prior-session RTH quote, up to the cap. The engine's pre-existing floor of 30 valid log-spreads still withholds a private emission below that count. |
| F-P23e-9 | 2026-10-03 | P-23e | `per_symbol_calibration` remains the constructor flag, default False, still commented out in platform.yaml. On the multi-symbol backtest path the orchestrator forces the engine attribute on before calibrate(), so the configured value does not select that fit. The flag is what calibrate() honors. It is not assigned on the single-symbol path. |
| F-P23f-1 | 2026-10-04 | P-23f | The runner's first-event override contradicted session_clock.py:5-6. Closed by this rung. |
| F-P23f-2 | 2026-10-04 | P-23f | HIGH, paper campaign. In live and paper, session_open is the boot wall clock (bootstrap.py:885), while its docstring (:878) says RTH open. A mid-session restart rebinds the grid. Identified fix: rth_open_ns(clock.now_ns()). Not changed here. |
| F-P23f-3 | 2026-10-04 | P-23f | The oracle hash moves only via order_id (orchestrator.py:2196, hashed at backtest_report.py:822). |
| F-P23f-4 | 2026-10-04 | P-23f | Variant (b) rejected. Alignment 0% and 12 gate failures. |
| F-P23f-5 | 2026-10-04 | P-23f | events.py:675 said k = 1, 2, …; the scheduler emits k = 0, 1, 2, …. The docstring is corrected on this rung. |
| F-P23f-6 | 2026-10-04 | P-23f | The static pin-name scan finds 78 names; the gate's mover list is authoritative. |
| F-P23f-7 | 2026-10-04 | P-23f | HIGH, next rung. A boundary's emitted state and stamp come from the crossing event (horizon_scheduler.py:298-311, :373). Alone, that is the symbol's own next event. In a universe, it is often another symbol's earlier event. This is the cause of the residual APP 8 / CROX 2. |
| F-P23f-8 | 2026-10-04 | P-23f | Next rung. On sparse tapes a symbol run alone emits fewer boundaries than in a universe. Horizon 30 on this head, matching the census artifacts: DIOD 776, ENSG 763, MLI 776, PCTY 778, against 780. E0 records the census report line (778, 767, 778, 779). |
| F-P23f-9 | 2026-10-04 | P-23f | Grid-phase sensitivity. Oracle net by anchor shift: −60 s −33.75; −10 s −74.99; −1 s +106.13; −100 ms to +10 ms 26.61; +100 ms 26.42; +1 s 23.18; +10 s 10.55; +60 s −33.75. Eight-name net ranges from −169.25 to +52.61. Single-day nets are not evidence of edge. |
| F-P23f-7 | 2026-10-05 | P-23g | Closed by this rung. A boundary is emitted once, in order, with content as of the boundary time. |
| F-P23f-8 | 2026-10-05 | P-23g | Closed by this rung. Every boundary skipped by a real market event is emitted in order. |
| F-P23c-k | 2026-10-05 | P-23g | Closed by this rung. Held-signal expiry reads the boundary-time field. |
| F-P23g-8 | 2026-10-05 | P-23g | Windowed features were computed on a window truncated by the emission lateness (h30 median 0.9%, max 14.6%; h120 median 0.2%, max 3.6%). |
| F-P23g-9 | 2026-10-05 | P-23g | Operator risk-policy item, with F-P23g-13. The per-alpha exposure cap of 3,125 is shared across symbols and checked before the trade (`risk_wrapper.py:145-156`). Sizing uses the full 12,500 allocation and ignores the cap. A first order of about 2.4 to 2.9 times the cap passes, and all other entries are then rejected. Not changed here. |
| F-P23g-13 | 2026-10-05 | P-23g | Same operator risk-policy item as F-P23g-9. Not changed here. |
| F-P23g-14 | 2026-10-05 | P-23g | A trade that cannot emit must not claim capture keys. |
| F-P23g-15 | 2026-10-05 | P-23g | One reduction path for window statistics. |
| F-P23g-16 | 2026-10-05 | P-23g | The level-3 hash moves by bit-level numerics on windowed-feature values. Step D: 10 values, max abs 2.4424906541753444e-15, max rel 6.294543275969185e-14, all `ofi_ewma_zscore`. |
| F-P23g-17 | 2026-10-05 | P-23g | Next rung P-23g2. The fix deep-copies every windowed deque for the symbol once per claiming event. Peak memory on the eight-name run rises 899 MB to 1,188 MB. The copy is on shared live code. Replace it with deferred eviction, now possible with one reduction path, and require bit-identical output. |
| F-P23g-2 | 2026-10-05 | P-23g | A session-close flush needs an explicit session-close event injected only for a complete session. Deferred with the timer design. |
| F-P23g-18 | 2026-10-05 | P-23g | Amendment A was written without a stop. |
| F-P23g-19 | 2026-10-05 | P-23g | Catch-up emits every skipped universe tick after later symbol indexes, so an earlier universe context can attach a later snapshot. Found by review on horizon_scheduler.py:380. Closed by D-186. |
| F-P23g-20 | 2026-10-05 | P-23g | Bugbot status was reported as skipping before the review completed. The check is read only after it completes (D-187). |
