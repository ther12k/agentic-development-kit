# Migration slice issue — [capability]

Requirement IDs / matrix IDs: TBD
Type, priority, risk, area, dependencies: TBD (reuse canonical toolkit labels)
Outcome: preserve the approved behavior of [capability] in Rust.
PHP baseline and target branch: TBD
Scope/non-goals: TBD; no unrelated dependency upgrades, engine change, redesign or production cutover.

## Acceptance criteria
- Baseline behavior recorded, known failures separated from regressions.
- Relevant API/UI, role/tenant denial and persistence contracts verified.
- Existing identifiers, schema and side effects remain compatible; intentional changes separately approved.
- Migration/queue/storage/identity ownership and recovery path documented when affected.
- Exact candidate CI and independent review evidence captured; no test skipped silently.

## Implementation and safety
Dependencies and task workspace: TBD. Source of truth and writer owner: TBD. Proposed changes and negative tests: TBD. Required approvals: TBD. Resource ownership and teardown: TBD.

## Handoff
Link evidence and compatibility matrix updates in PR. Use `Closes #...` only if the issue is actually completed by merge; partial work uses `Refs #...`. Do not infer release authorization from merge approval. If interrupted, store the current checkpoint and concrete blocker.
