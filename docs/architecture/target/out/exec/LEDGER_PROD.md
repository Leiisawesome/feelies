# Production build ledger, campaigns B0 to B7

Entries start at B0-1. LOCK-1 and LOCK-2 are recorded in LEDGER_14E.md under
contract version 10. Plan: docs/architecture/target/production/build-plan.md.
Fields of an entry: see the contract, section "Every step". Append only. One
"## <rung> <title>" heading per rung, with a committed pre and post capture; the
stamp continues the entry. No entry is changed after its merge except by its stamp.
