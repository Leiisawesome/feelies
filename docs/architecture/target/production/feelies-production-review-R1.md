# Feelies production review: R1 as-built map

Source: snapshot of arch/exec 025bd0bec67821c005c07f0387c47467f2230808 (git archive, zip sha256
DFA0206A8B3DFE684FEDDCC7E5B09C3FB4A0E8D8B56780EB2ECD55E5ACAE920B; the commit id stored in the zip
matches). Read by Claude, 2026-12-23. Nothing was executed from the snapshot.
VERIFIED = read in the code at this commit. INFERRED = Claude's reading. Paths are under
src/feelies/ unless shown otherwise.

## Component 1: engines and events (accepted 2026-12-23)

Operator decision, 2026-12-23 (option A): engine logic held in the kernel is recorded as a gap, and
R2 to R5 design the cut. Target rule: engines decide, the kernel only sequences.

### Engine to code (package mapping INFERRED from the contract sheets)

| Engine | Code | Note |
|---|---|---|
| 1 Market data | ingestion, part of storage | |
| 2 State and features | sensors, features | features is outside the engine independence check |
| 3 Regime | services | state update and publishing run in the kernel |
| 4 Alpha | signals | |
| 5 Governance | alpha, promotion | promotion is outside the check |
| 6 Portfolio construction | composition | |
| 7 Accounting | portfolio | fill reconciliation runs in the kernel |
| 8 Risk | risk | escalation and emergency flatten run in the kernel |
| 9 Execution decision | execution (policy half) | edge-cost gate, routing, reversal run in the kernel |
| 10 Execution simulation and routing | execution (mechanics half), broker | shares a package with engine 9 |
| 11 Observability | monitoring | |
| 12 Research and forensics | forensics, research | research is outside the check |
| 13 Position | position | |
| none | kernel, core, bus, bootstrap, harness, storage, cli | |

Independence check: pyproject.toml, contract id "engines", 13 packages.

### Findings

F-R1-1 (VERIFIED) The kernel still holds engine logic.
- kernel/orchestrator.py is 6119 lines: a 3001-line class plus 65 module-level functions
  (2684 lines). 55 of those functions take the orchestrator itself as their first argument.
- Examples: _update_regime (955, engine 3), _reconcile_fills (489, engine 7), _escalate_risk
  (2687) and _emergency_flatten_all (2598, engine 8), _edge_clears_round_trip_cost (1845) and
  _execute_reverse (2311, engine 9).
- History: Wave D moved 2545 lines out (5622 to 3077 lines, LEDGER.md END STATE at S-34f). The
  five-tier campaign then returned bodies to the kernel to meet the import rules
  (phase8_tiers.md, WHY THIS OWNER near 855: "Honest owner is kernel").
- INFERRED: moving bodies that take the whole orchestrator does not create ownership. A real cut
  needs each engine to receive data and return a result.

F-R1-2 (VERIFIED) The kernel is the source of most events.
- 27 event types. The kernel stamps 12 of them (core/sequence_authority.py), including
  RegimeState, RegimeHazardSpike, PositionUpdate, SlicePositionUpdate, OrderRequest and RiskVerdict.
- 35 of 54 publish calls are in the orchestrator.

F-R1-3 (VERIFIED) The boundary tests do not cover the kernel.
- core/forbidden_reads.py states that kernel, bootstrap and features are not engines, so a read
  made there for an engine has no cell. Zero engine-to-engine imports is true, but it does not
  show that engines own their work.

F-R1-4 (VERIFIED) Engines 9 and 10 share the execution package. The import check cannot separate
trade policy from fill mechanics. Input to R2.

F-R1-5 (VERIFIED) core holds behaviour, not only contracts: for example BudgetBasedSizer (8),
SignalPositionTranslator and MinimumCostExecutionPolicy (9), RegimeGate (4), LotLedger (7).

F-R1-6 (VERIFIED) No shipped alpha declares exit_policy; only a test fixture does. The position
engine is built only when a loaded alpha declares it, or by an explicit test flag
(bootstrap.py 362-364). In every shipped configuration it does not exist at run time.

F-R1-7 (VERIFIED) There is no live mode. OperatingMode has BACKTEST and PAPER only
(core/platform_config.py 88). ExecutionMode.LIVE is a label nothing uses.

F-R1-8 (VERIFIED) SAFETY. PAPER with ib_port 4001, the usual live Interactive Brokers port, only
logs a warning and continues (bootstrap.py 331-335). The broker adapter contains no account check.
Whether orders would reach a live account depends on the gateway's own login. Destination R5.

F-R1-9 (VERIFIED) SAFETY. The feed-gap check still treats any jump in the vendor sequence number as
a gap (ingestion/massive_normalizer.py 840-875). With degrade_on_data_gap on (default) that
flattens the symbol and moves the platform to DEGRADED, which needs an operator command to leave
(orchestrator.py 1220-1237). The feed study says these numbers are not consecutive per symbol.
Whether the live feed's numbers behave like the REST numbers is not measured. Destination R4.

### Records corrected by this reading
- "No durable journal of submitted orders" is out of date: storage/submitted_order_journal.py
  exists, writes one fsync per record, and is installed in PAPER (bootstrap.py 1121-1133).
- "Paper and live modes exist" is wrong for live (F-R1-7).

### Carried to later components
- Component 2: core and engine packages often have files with the same name; check for facts with
  two writers. The trade journal is in memory in every mode (bootstrap.py 545).
- Component 2 is done, see below.
- Component 3: nine OrderRequest build sites (seven in the kernel) and five authors of forced
  exits (stop, hazard, exit composer, deferral cap, position engine).
- Component 3: _on_bus_derisk_requirement publishes the OrderRequest before it checks for
  duplicates, pending exits and size (orchestrator.py 5890 on), so the event stream can show orders
  that were never sent or were sent smaller.

## Component 2: facts and their writers (accepted 2026-12-23)

| Fact | Writer | Copies or readers | Verdict |
|---|---|---|---|
| Position | kernel only (_reconcile_fills, _distribute_fill_to_strategies) | symbol book, strategy books, lot ledger, position-engine cell; the broker's own position is never read | four copies, equality not enforced |
| Marks | kernel feeds the book, MarkRail feeds the rail, from the same quote and the same quality rule | book (Decimal), rail (cents), stop controller computes its own mid | two marks by design, a third by accident |
| Fees and cost | simulator or broker router, on OrderAck | alpha disclosure, platform estimate, fill | the same fields mean different things by mode |
| Session close | TradingSessionBounds | deferral cap and backtest prep use a fixed 16:00 | two answers on half-days |
| Halt | one engine 1 store, conflict raises | kernel reads | sound |
| Regime | kernel, one engine | one published cache for signals, risk and sizing | sound, two side reads |
| Equity | configuration | copied into kernel, risk and risk wrapper; never read from the broker | assumed, not measured |

### Findings

F-R1-10 SAFETY. A partial fill followed by a cancel is lost in PAPER.
- VERIFIED in code: broker/ib/router.py drops every "Submitted" status as already acknowledged,
  before it looks at the filled quantity (the ACKNOWLEDGED return). On "Cancelled" it builds an ack
  with status CANCELLED and the filled quantity. The kernel then ignores any fill on a CANCELLED ack
  and only alerts (orchestrator.py, _reconcile_fills, fill_payload_inconsistent_with_ack_status).
- Source, IBKR Campus article on order states (read 2026-12-23): its status list has no
  "PartiallyFilled"; progress is in the filled field; shares filled before a cancel stay filled;
  fills should be taken from execDetails.
- The router tests use a "PartiallyFilled" status and a cancel with zero filled, so they pass.
- Effect (INFERRED): the account holds shares the platform does not know about. Passive orders that
  are cancelled are the normal way to reach this. Destination R2 and R4.

F-R1-11 SAFETY (VERIFIED). The broker's truth is never read. broker/ib/connection.py implements
nextValidId, orderStatus and error only: no positions, open orders, executions or commissions.
- After a restart the platform starts flat whatever the account holds (INFERRED from the above).
- The gate RT.BOOK_VERIFIED is declared (core/gate_registry.py 405) but nothing evaluates it.
  Destination R4.

F-R1-12 (VERIFIED). Fees mean different things in backtest and paper.
- Paper fills carry fees 0 and cost_bps 0 (router.py sets neither). Equity, drawdown and the
  realized-cost alert therefore ignore commission.
- Simulated fees also include modelled charges no broker bills: adverse selection on passive fills
  (execution/cost_model.py) and the extra stop slippage (execution/market_fill.py, fee_half_spread).
- Simulated market fills cross at the ask or bid, so the spread is in the price. Corrected in R2: a
  minimum spread cost of 0.3 bps is then charged again as a fee (F-R2-10).
- Destination R2: separate price, billed fees and modelled charges.

F-R1-13 (VERIFIED path, not executed). Safety flattens are booked to a strategy that does not exist.
- _emergency_flatten_all uses strategy_id "emergency_flatten"; _force_flatten_symbol_on_degrade uses
  "degrade_flatten". Their reasons are not in _RISK_FORCED_EXIT_REASONS, so _order_owns_one_slice
  returns True and the fill is booked to that name.
- The symbol book goes flat. The real strategy's book stays open and a phantom opposite position
  appears. The position engine is not told, so its cell stays open. EXTERNAL:SAFETY is in the
  contract (contracts.md 476) and absent from position/engine.py. Destination R3 and R5.

F-R1-14 (VERIFIED path). _distribute_fill_to_strategies, used for symbol-level stop, hazard and
session exits, updates strategy books without publishing SlicePositionUpdate. Any owned slice it
reduces is unknown to the position engine. Platform stops are refused when an alpha declares
exit_policy, which limits but does not remove the exposure (another alpha's hazard exit on the same
symbol, INFERRED). Destination R3.

F-R1-15 (VERIFIED). The symbol book and the strategy books are updated separately. A mismatch is only
logged, in one branch.

F-R1-16 (VERIFIED). Mark staleness is recorded and never used. No decision reads is_mark_stale; only
wrappers forward it. RT.MARK_FRESHNESS is declared but nothing evaluates it. Staleness is set by a
bad quote, never by silence, so a quiet feed keeps a fresh-looking mark. The rail does carry quote
age, but only the position engine and entry admission use the rail. Destination R4 and R5.

F-R1-17 (VERIFIED). On a half-day the deferral cap's session backstop is three hours late:
risk/deferral_cap.py 445 calls core/session_clock.rth_close_ns, fixed at 16:00. The stop controller
and position engine use the correct bounds.

F-R1-18 (VERIFIED). The impact formula exists twice, in core/cost_model._within_l1_premium and
execution/market_fill.base_impact_premium, kept equal by comment. The impact settings are also given
to the kernel and the router separately. Destination R2.

F-R1-19 (VERIFIED). The platform stop triggers on the mid (risk/stop_exit.py 248), while the book
values positions at the side they could exit on.

### Target rule (APPROVED by the operator, 2026-12-23)
One fill record per execution, append-only and durable. The symbol book, strategy books, lots and
position-engine cells are all derived from it and must reconcile to it. The broker's position is
checked against it at start, on reconnect and on a schedule.

## Component 3: decisions (accepted 2026-12-23)

### The seven ways an order is sent (VERIFIED, kernel/orchestrator.py)

| Path | Risk check | Session, halt, short-sale | Cost gate | Existing orders | Size limited to the position | Booked to the real strategy |
|---|---|---|---|---|---|---|
| Signal order (_process_tick_inner) | signal and order | yes, entries | yes, entries | blocked if one is pending | exits yes | yes |
| Reversal (_execute_reverse) | each leg | yes, on the whole reversal | two gates on the entry | cancelled first | yes | yes |
| Portfolio order (_flush_pending_sized_intents) | each leg | yes, entries | yes, entries | dropped if one is pending | no, trades to target | yes |
| Forced exit (_on_bus_derisk_requirement) | asked, overridden if it reduces | no | no | cancelled first | yes | depends on reason, F-R1-14 |
| Passive exit falling back to market (_submit_working_exit_fallback) | none | no | no | not checked | no | no, "__working_exit_fallback__" |
| Bad-data flatten (_force_flatten_symbol_on_degrade) | none | no | no | not checked | uses current position | no, "degrade_flatten" |
| Emergency flatten (_emergency_flatten_all) | none | no | no | not cancelled | uses current position | no, "emergency_flatten" |

### Who can end a position
Signal FLAT, reversal, trim; platform stop and trail; session flatten (stop controller, and the
deferral cap); hazard spike and hard age; safety and decoupling exits (exit composer); position
engine (adverse, horizon, invalidation, favorable); bad data; drawdown emergency. For a slice owned
by the position engine the design allows only engine 13 and safety exits.

### Findings

F-R1-20 SAFETY (VERIFIED path). After the platform stops in PAPER it stops listening to the broker.
- _run_pipeline ends as soon as the state is not a trading mode. The kill switch, a drawdown
  lockdown and bad data all cause that. Shutdown polls once for late fills and only warns about
  orders still pending; it does not cancel them.
- Flatten orders are sent just before the loop ends, and broker fills arrive later, so their result
  can be missed (INFERRED).
- Leaving the position open after the kill switch is a declared design choice
  (phase3_flow_gating.md, RT.KILL_SWITCH: "a killed platform holds its book and requires an
  operator"). Leaving orders working and fills unread is not covered by that declaration.
- The script's own teardown adds no protection (F-R1-38). Destination R4 and R5.

F-R1-21 SAFETY (VERIFIED). The emergency flatten does not cancel resting orders, although its own
description says it does. The bad-data flatten does not either. A resting entry can fill afterwards
and reopen the position. Destination R5.

F-R1-22 SAFETY (VERIFIED). The drawdown limit is tested only when a new signal or order is checked.
Quotes update the peak equity but never test the limit. A losing position with no new signal does not
trip it; the platform stop (1%, on by default) is the only cover. Destination R5.

F-R1-23 (VERIFIED). Backtest and paper react differently to the same drawdown breach. BACKTEST_MODE
cannot enter RISK_LOCKDOWN (kernel/macro.py), so the backtest refuses the order and carries on, while
paper flattens everything and stops. Declared in macro.py, but it means a backtest does not show what
paper would do. Destination R2 and R5.

F-R1-24 (VERIFIED). Signal decisions use the symbol's total position, not the strategy's own.
- The planner receives self._positions.get(symbol). An exit is sized to the whole symbol position.
- The ownership filter lets a FLAT signal through even when that strategy holds nothing, except in one
  gate-close case (core/composition_protocol.py 50-75).
- With two strategies on one symbol, one can close the other's position, including one owned by the
  position engine, and the trade is booked to the wrong one.
- Position-engine exits are limited by the symbol total (_forced_exit_closable_quantity: its reasons
  are not in _SLICE_SCOPED_FORCED_EXIT_REASONS), so an opposite holding by another strategy can block
  the exit. No effect with one strategy per symbol. Destination R3.

F-R1-25 (VERIFIED path). The market fallback for an unfilled passive exit is not limited to the current
position. Together with F-R1-10 it could sell shares that were already sold (INFERRED). Destination R2.

F-R1-26 (VERIFIED). A latency breach sets a reduce-only flag that nothing reads. The kill switch is
activated instead, which stops everything. The gate's declared response is "stop opening; keep
closing". Latency is observed only outside backtest. Destination R5.

F-R1-27 (VERIFIED). Entry size uses the configured starting equity; risk limits use current equity.
The default per-symbol cap is 50,000 shares on a 50,000 dollar account, so it does not bind.
Destination R5.

### Sound
- Entries on the signal and portfolio paths share one admission rule and one cost gate.
- Risk refusals cannot block an exit, and the override is explicit.
- Forced exits cancel first, then re-check size against the current position.

### Rules (APPROVED by the operator, 2026-12-23)
1. One order gateway. Every order, whatever caused it, is tracked, booked to the real strategy,
   limited to the position when it is an exit, cancels conflicting orders first, and is published only
   when sent. Cost and admission gates apply to entries only.
2. Stage S2 runs one strategy per symbol, refused at build otherwise. Contracts are still written per
   strategy so the limit can be lifted later.

## Component 4: the four traces (accepted 2026-12-23)

Read, not executed. Trace D was completed from a second export of scripts and tools at the same
commit (zip sha256 C1599751F4D0A4D6468704ED4CB813CF863D212CA85BD51DE9DF7A3AE46FF2BE, commit id
matches).

| Step | Backtest | Paper | Same? |
|---|---|---|---|
| A. Order accepted | simulator accepts at once | router reports accepted as soon as the order is queued, before the broker answers | looks the same, means less in paper |
| A. Market fill | after 50 ms, priced on the quote in force on arrival | broker, any time later | yes, by design |
| A. Closing-auction order | held for the closing print | sent as an ordinary market order | NO |
| B. Resting order not filled | cancelled by the simulator after a set number of quotes | nothing cancels it; it rests all day | NO |
| B. Partial fill | reported as partial | not reported until the order fills or ends | NO |
| B. Cancel | instant and certain | a request; the order can still fill | NO |
| B. Partial fill, then cancel | partial booked, then cancel | partial lost (F-R1-10) | NO |
| C. Stop while another exit works | old order gone at once, then the stop is sent | the stop is sent without waiting for the cancel | NO |
| C. Stop rejected | not sent again | not sent again | same defect |
| D. Market data lost | cannot happen | no checks run until quotes return, then flatten and stop | NO |
| D. Broker link lost | cannot happen | a warning; the platform keeps trading | NO |
| D. Restart | not modelled | order ids remembered, positions and orders not | NO |

### Findings

F-R1-28 SAFETY (VERIFIED). A rejected forced exit is never retried by four of the five exit authors.
Stop, hazard, exit composer and deferral cap record the exit as pending before it is sent, and clear
that only when the position changes (stop_exit.py 303-306, and the same pattern in the others). None
of them listens for a reject. The simulator rejects exits that arrive on a crossed, locked or empty
quote, so backtests are affected too. The position engine does re-arm (D-217). Destination R3.

F-R1-29 (VERIFIED). The rule that ends a resting order lives in the simulator only
(passive_limit_router.py, max_resting_ticks). Paper accepts the setting and nothing uses it. A paper
entry can fill hours later, and meanwhile it blocks new entries on that symbol. Destination R2.

F-R1-30 SAFETY (VERIFIED). Cancels are treated as final. _cancel_resting_for_symbol returns at once
and the next order is sent. In paper both can fill, so an exit can oversell into a new position
(INFERRED). The simulator cannot show this, because its cancels have no delay. Destination R2.

F-R1-31 (VERIFIED). Closing-auction orders are not supported by the broker router. _build_ib_order
never reads is_moc, so the order goes out as a plain day market order. Destination R2.

F-R1-32 SAFETY. Any broker message with an unlisted code on an order is treated as a reject, and the
order is forgotten (router.py, _fill_to_ack). VERIFIED in code. The broker also uses that callback for
warnings (general knowledge, to confirm in R4). If so, a live order's later fills would be dropped
without an alert.

F-R1-33 SAFETY (VERIFIED). Every exit check runs only when market data arrives. If the feed goes quiet
or drops, stops, time limits and the session flatten do not run. The 1-second idle tick only collects
fills. Destination R4.

F-R1-34 SAFETY (VERIFIED). Losing the broker link raises a warning only. Trading continues, and orders
are reported as accepted because that report is local. The adapter does not reconnect by itself.
Destination R4.

F-R1-35 (VERIFIED). Threads are mixed in paper. Broker alerts are published onto the event bus from
the broker's thread, while the main loop uses the same bus. The feed thread also changes symbol
health while the main loop is still handling older queued quotes. Destination R4.

F-R1-36 (VERIFIED). Paper anchors the horizon grid to the start time, not 09:30, unless
session_open_ns is set (bootstrap.py, _ensure_session_open_ns_for_paper; its own comment says the RTH
open). Backtest anchors to 09:30. The same signal can be evaluated at different moments.
Destination R2 or R4.

F-R1-37 (VERIFIED). Passive fill assumptions: the queue ahead is always 200 shares whatever size is
shown; once it has traded, each quote has a 50% chance to fill; a queue fill always fills the whole
remaining order, whatever volume traded. No source is given for the numbers. Destination R2.

### Settled
- The passive fill-timing conflict is closed. Quotes and trades that occur before the order is live
  are skipped (passive_limit_router.py, on_trade and _check_resting_orders). The optimistic-timing
  bug in the project notes does not exist at this commit.
- Mode checks are confined to the build step and a short list enforced by test_mode_seam.py. The
  August count of 24 no longer applies. The remaining difference in behaviour comes from the two
  routers and from RISK_LOCKDOWN (F-R1-23).

### Trace D, completed from scripts/run_paper.py

F-R1-38 SAFETY (VERIFIED). Ending a paper session does not protect an open position. When the main
loop ends for any reason, the session collects the fills already reported, stops the feed and
disconnects (run_paper.py; orchestrator.py 3893, shutdown). Shutdown does not flatten, does not
cancel working orders and does not report open positions. Unresolved orders raise only a WARNING
alert (pending_orders_at_shutdown). Some stops do send flatten orders first (drawdown lockdown, bad
data; component 3), but the session then disconnects without waiting for them to fill. After those
stops the script still logs "PAPER session complete" and returns exit code 0, because the loop ends
without an error. Destination R4 and R5.

F-R1-39 (VERIFIED). A paper session leaves no record that could be replayed or recovered. The event
log is in memory. Signals, acks, fills and timing are optional files, held in memory and written only
at the end, so a crash loses them. Market data, order requests and alerts are never written.
Destination R4 and R6.

F-R1-40 (VERIFIED). The regime engine is never calibrated in paper. run_paper.py calls
build_platform(config) without prior-session quotes, and calibration is then skipped
(orchestrator.py, _calibrate_regime_engine). Gates that depend on the regime stay closed, so an alpha
that uses them will not trade in paper. Already carried as F-P23e-7. Destination R4.

### Rules (APPROVED by the operator, 2026-12-23)
1. The simulator is only a venue. Any rule that decides something (when to end a resting order, when
   to retry, when to refuse) belongs to the platform and runs in both modes.
2. The simulator must be able to produce the broker's difficult cases on demand: delayed answers, a
   fill during a cancel, a partial fill then cancel, rejects, silence and disconnects. Both venues
   must pass the same test set.

## Component 5: code against the contracts (accepted 2026-12-23; R1 closed)

Contracts read: phase2_contracts.md (12 sheets, F.1 to F.9), phase5_gaps.md, and the position engine
contracts, amendments, plan and findings register.

| Contract | Built? | Evidence |
|---|---|---|
| F.1 One universe, fixed for the session | partly | UniverseSnapshot in alpha/registry.py; no hash in code |
| F.2 Symbol identity over time | no | only gate text in gate_registry.py |
| F.3 Session and halt state | mostly | one halt store; two session clocks remain (F-R1-17) |
| F.4 Broker reconciliation | no | no ReconciliationReport anywhere; F-R1-11 |
| F.5 Exception rules | partly | KernelFault in core/exception_taxonomy.py; not the full set of classes in the contract |
| F.7 Event schema versions | yes | __schema_version__ checked on read |
| F.8 One horizon grid | partly | HorizonGrid in sensors/horizon_scheduler.py; paper anchors it differently (F-R1-36) |
| F.9 Risk-model source | no owner | recorded as unresolved in phase2_contracts.md |
| Durable order record | yes | F-R1 component 1 correction |
| Durable event log | no | memory_event_log.py: all events are lost on exit |
| Durable kill switch | no | F-R1-41 |
| Position engine, stages A to E | yes | plan rows P-10 to P-62 done; reference engine and mutants |
| Position engine, consolidation (campaign 5) | not started | all older exit authors remain |
| Position engine, paper and live | refused by design | execution/backend.py 107 |

### Findings

F-R1-41 SAFETY (VERIFIED). The kill switch does not survive a restart. The only implementation is
InMemoryKillSwitch. The engine 11 sheet says the kill switch and the operator record must not reset on
restart. Restarting the process clears it without the audited reset. Destination R5.

F-R1-42 (VERIFIED). Some tests have names stronger than what they check.
- test_x9_kill_switch_activation_is_durable checks an in-memory list.
- test_reconciliation.py checks the order-id journal, not a comparison with the broker's positions.
- The broker router tests use a status the broker does not list (F-R1-10).
Destination R6.

F-R1-43 (VERIFIED). 25 of the 37 runtime gates in core/gate_registry.py are never recorded anywhere
else in the code. Some are enforced without being recorded (fill eligibility is). Others, such as
BOOK_VERIFIED and MARK_FRESHNESS, are not enforced at all. The registry cannot tell the two apart.
Destination R5 and R6.

F-R1-44 (VERIFIED). The position engine matches its design, with two gaps:
- it never closes a cell as EXTERNAL:SAFETY or EXTERNAL:OTHER, though the contract lists both
  (contracts.md 476; engine.py has only SIGN_FLIP), so the rule "safety exits outrank the engine and
  close the cell" (A-08) is not implemented;
- its parameters are arbitrary by its own label (README, "Parameters in this campaign").
Destination R3.

F-R1-45 (VERIFIED). Gap G40, "no god orchestrator", is recorded as closed. What the closing check
measures is imports between engine packages. The responsibilities the gap named are still in the
kernel (F-R1-1). Destination R7: reopen under a check that measures ownership.

## R1 summary: six themes

| Theme | Main findings | Phase |
|---|---|---|
| The platform's position can differ from the broker's | 10, 11, 13, 14, 15, 25, 30, 32 | R2, R4 |
| Exits can fail silently | 20, 21, 22, 28, 33, 38 | R3, R5 |
| Backtest and paper behave differently | 12, 23, 29, 31, 36, 37, 40 | R2 |
| Failure and restart are not handled | 9, 34, 35, 39, 41 | R4, R5 |
| Ownership is on paper, not in code | 1, 2, 3, 4, 5, 18, 24, 45 | R2 to R5 |
| Checks promise more than they prove | 16, 26, 42, 43 | R5, R6 |

Not placed in a theme: 6, 7, 8, 17, 19, 27, 44.
Sound and worth keeping: honest price for market fills; passive fill timing; one regime reader; one
halt store; shared entry admission; risk cannot block an exit; the order journal; the position
engine's tests; mode checks confined to a short list.

Limits of R1: read, not run. Effects marked INFERRED have not been reproduced. The review did not
cover signal logic, sensors or portfolio optimisation beyond their boundaries.
