# Cutover and recovery runbook — NOT AUTHORIZED

Capability, environment, owner/approvers: TBD
PHP rollback artifact, Rust target digest and schema/ledger versions: TBD
Window, RPO, RTO, rollback window and monitoring thresholds: TBD
Backup/restore/rehearsal evidence: TBD

| Gate | Required proof | Owner | Status |
|---|---|---|---|
| Product and security parity | Linked acceptance matrix | TBD | NOT_RUN |
| Compatible schema and data | Prior upgrade, rerun, new-write compatibility | TBD | NOT_RUN |
| Writer, queue and scheduler handoff | Drain/fence, no duplicate effects | TBD | NOT_RUN |
| Packaged artifacts and monitoring | Exact digests, smoke, alert and threshold checks | TBD | NOT_RUN |
| Recovery rehearsal | Failed cutover after writes; records preserved | TBD | NOT_RUN |
| Production approval | Separate explicit authorization | TBD | OPEN |

## Steps and stop conditions
Fill exact approved commands, responsible actor, preconditions, assertion, timeout and recovery action for each step. Follow [cutover reference](../references/migration-cutover.md). Sequence: verify artifacts and backups; apply compatible schema; fence writes; drain/park jobs; switch approved traffic; verify data/identity/side effects; observe; expand. Stop on unmet threshold or unexplained mismatch. No secrets or actual production command execution in this template.

## Recovery paths
- Before Rust writes: restore PHP routing/ownership after verification.
- After Rust writes: fence writer, reconcile new records and effects; switch back only if PHP can safely consume new state. Otherwise execute the approved forward recovery or data transformation. Never blindly restore the old snapshot.
- Schema and data recovery: separate explicit plan, verify restore and preserve post-cutover data to approved RPO/RTO.
- Retirement: separate signoff after rollback window, outstanding jobs and final reconciliation; contract migrations only when safe.

Actual cutover record: NOT_RUN. Retirement approval: OPEN.
