# Feelies production review: R8 proof-review of version 1.0

Requested by the operator on 2026-12-23. Method APPROVED by the operator on 2026-12-24, with option A. The LOCK step waits
for the result.
Book: claude/feelies-production-book.md. Instructions to the reviewers, word for word:
claude/feelies-production-review-R8-instructions.md. Round 1 done 2026-12-24: version 1.0 does not pass. Result and
repair plan: claude/feelies-production-review-R8-round1.md.

## Why it is needed
- The playbook asks for a fresh review that has not seen earlier findings before a design is locked (stage 1, exit
  gate; rule 14). Claude asked for the lock without proposing it. That was a mistake.
- The contracts are spread over R2 to R7, and later parts change earlier ones. Example: R2, component 1, rule 7 is
  amended in R5, component 3. Someone who reads only R2 would build the old rule.
- The author reads what was meant, not what is written.

## Found on a first re-read (not a full review)
P-1. R5, component 2 contradicts itself. "Error in a strategy's code" and "costs far above plan" lead to NO ENTRIES for
  that strategy, "its position is closed". In the ladder, NO ENTRIES lets positions run to their normal exits.
  Closing is CLOSE ALL.
P-2. R7, component 3: the behaviour of IBKR that the stop at the broker rests on is tested only in PAPER, after B5 and
  B6 are built on it. The recording before B5 could test it first.
P-3. R7, component 3: B4 must force every stop, but some triggers (third crash, difference with the broker) do not exist
  until B5 and B6. The gate needs to say which are only simulated in B4 and proven for real later.
None is settled here. They are kept apart from the reviewers, to see whether they find them.

## Method (APPROVED 2026-12-24)

Step 1, one book. Claude writes all approved rules into one document in their final wording: rule id, owner, text,
numbers, campaign, proof. No findings, no history, no reasons. It replaces R2 to R7 as the text to build from; those
stay as the record of why.

Step 2, four separate reviewers. None sees the others' results, this page or the list of findings.

| Reviewer | Reads | Looks for |
|---|---|---|
| 1 Completeness | the book and R2 to R7 | approved rules that were lost, changed or not amended |
| 2 Contradiction | the book only | rules that conflict, terms with two meanings, questions without an owner, numbers that do not fit |
| 3 Bad days | the book only | walks about 20 failure cases minute by minute; every point where the book gives no answer or two |
| 4 Code | the book and the source snapshot | where the code breaks a rule; not told what was found before |

Reviewer 4 also gives a rough measure of what R1 to R6 missed: the more of its findings are already on the list of 174,
the fewer are likely to be missing. It is an indication only, because both reviews are done by similar models.

Step 3, sorting. Claude checks each point against the source and marks it: real, already covered, or wrong, with the
reason. Nothing is dropped silently. Real points are grouped: SAFETY, changes an interface, wording.

Step 4, repair. The operator decides on each SAFETY or interface point, one component per turn. Wording is corrected
in one list. The result is version 1.1.

Step 5, stop rule. A second round reads only what changed and what it touches. The review is finished when a round brings
no new SAFETY or interface point. If a third round would be needed, the operator decides whether the design itself is
the problem.

## Rules
- Approved decisions are not reopened because a reviewer would prefer another option. Only a contradiction, a gap or a
  wrong fact counts.
- No strategy result is used. The closed window stays closed.
- Read only. No code is changed or run.

## What this review cannot show
How IBKR and Massive really behave, whether the build follows the book, and errors that all reviewers share.

## Who the reviewers are (option A chosen by the operator, 2026-12-24)
- Option A: four separate agents started from this chat.
- Option B: fresh chats that the operator opens, one per reviewer, with a prompt from Claude.
