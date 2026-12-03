# Migration release, cutover and rollback

Proposed engineering procedure; not an authorized production runbook. Each environment and release needs its own approved scope. Use the [runbook template](../templates/migration-cutover.md). The migration owner, database owner, operations owner and business approver must be identified, even if one human holds several roles. Agent identity is not independent approval.

## Build and rehearse

- Preserve the verified PHP artifact, config references, current routing, exact database product/version, active endpoint/database/schema or SQLite-file identity, migration-ledger/catalog state, and worker/scheduler topology. Apply the [database identity and readiness contract](migration-database-isolation.md): a connectivity check alone is not schema readiness, and MySQL and MariaDB require separate evidence. Record exact Rust binary/image digest, assets, storage, compiled migration entrypoint and compatibility evidence. Separate schema migration from application startup. Only the approved, serialized migration runner can modify schema. Verify forward-only changes are backward compatible for the coexistence period (expand, transition/backfill, contract only after retirement approval).
- Prepare isolated rehearsal with realistic synthetic/sanitized data authorized for that environment; no copying live keys, personal records or raw logs. Run both releases against independently seeded clones for parity. For coexistence, run an additional shared test DB with separate identities and one mutation owner per capability.
- Take backup and test restore; record point-in-time coverage if applicable, reconciliation metrics, time required and approved RPO/RTO. Test not just restoring the old snapshot but preserving post-cutover writes and external effects. A restore that loses new orders/payments is not an acceptable automatic rollback.
- Select thresholds with owner: error rates, latency, auth failures, queue lag, failed jobs, business totals and data mismatches. Verify alerts, dashboards, halt authority and maximum rollout duration. No invented targets. Test ingress/routing switches, cache/session transitions, credentials and DNS/TLS behavior. Rehearse both successful and aborted transitions on disposable resources.

## Owner-authorized cutover sequence

1. Confirm exact source/target artifacts, approvals, compatible schema, backups, successful rehearsal, maintenance window and monitoring. Block on unresolved critical security or parity failures.
2. Apply only approved additive/compatible schema changes using the designated schema authority. Verify journal/catalog, prior PHP behavior and target readiness. Backfills are bounded, resumable, idempotent and checked.
3. Freeze affected writes or enforce the approved single-writer handoff. Stop enqueueing for the transferred capability, drain or park jobs, reconcile in-flight/failed/delayed work and webhook retries. Transfer scheduler ownership; fence old writers (including workers, admins and imports). Avoid duplicate notifications/payments.
4. Route the approved cohort/capability to Rust; verify identity, CSRF, storage, API, actual write/readback, queue/side-effect ownership and data reconciliation. No arbitrary live write probes; use approved canary accounts/actions and record their cleanup.
5. Expand traffic only after observed metrics satisfy the agreed thresholds. Stop if unknown behavior appears. Reconcile before declaring success. Retain PHP route fallback only where schema/data and ownership make it safe.
6. Observe agreed rollback window. Decommission old workers/credentials/routes only after separate retirement approval, final reconciliation and recovery evidence. Contract schema changes are separate high-risk issues, never automatic after traffic cutover.

```mermaid
flowchart TD
  A[Exact artifacts and compatibility proof] --> B[Approved rehearsal and restore proof]
  B --> C{Owner cutover approval}
  C -->|No| H[Keep PHP authority]
  C -->|Yes| D[Compatible schema and ownership handoff]
  D --> E[Limited Rust traffic]
  E --> F{Metrics and reconciliation acceptable}
  F -->|Yes| G[Expand and observe rollback window]
  F -->|No| R[Stop writes and evaluate recovery]
  R --> J{PHP can safely consume new writes?}
  J -->|Yes| K[Reconcile and restore PHP ownership and traffic]
  J -->|No| L[Approved forward recovery or data reconciliation]
  G --> M{Separate retirement approval}
  M -->|Yes| N[Retire legacy then contract schema if approved]
  M -->|No| O[Keep recovery assets and monitor]
```

## Rollback rules

Traffic rollback, identity rollback, worker/scheduler rollback, schema rollback and data recovery are different operations. Stop/fence the affected writer before switching ownership. Drain or account for new writes and queued jobs. Check whether PHP can read Rust-written data, new hashes/ciphertext, statuses and timestamps, and whether schema changes remain compatible. If yes, rehearse routing back to PHP and verify no duplicate effects. If not, stop and use the approved forward-recovery/transform strategy; do not blindly run down migrations or overwrite data from a stale backup. Escalate irreversible external effects to a business-approved compensation procedure. Store actual commands, exit codes, source/target versions, decisions and recovery evidence; never include secrets.
