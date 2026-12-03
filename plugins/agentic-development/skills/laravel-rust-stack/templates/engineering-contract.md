# Laravel Rust engineering contract (fill from actual project)

Status: PROPOSED — no implied approval or executed results.

| Decision | Approved choice | Evidence / owner approval |
|---|---|---|
| Framework beta risk / upgrade policy | TBD | TBD |
| CLI / skeleton provenance | TBD | TBD |
| Rust toolchain and features | TBD | TBD |
| Node/npm/frontend tooling | TBD | TBD |
| Database product/engine and exact version; server image/digest or SQLite runtime/file target | TBD | TBD |
| Test target identity, schema/ledger, parallel isolation and owned cleanup | TBD | TBD |
| Inertia / external API / SSR | TBD | TBD |
| Authentication / tenancy | TBD | TBD |
| Queues, workflows, storage | TBD | TBD |
| Deployment environment | TBD | TBD |
| GitHub plan / allowed operations | TBD | TBD |

Link approved PRD, system context, ERD, sequences, deployment diagram, ADRs and canonical backlog. Record actual commands for dev, check, integration, migration, browser, image and verify. Link the test DB guard and owned-resource cleanup. Record official skill discovery and version-matched docs access. List mandatory CI jobs and advisory policy. Record exact verified revision and evidence; leave unavailable checks unverified. Keep unresolved decisions OPEN or explicitly DEFERRED.

## Checkpoint
Task/issue, repo, branch and workspace; tested revision; phase; completed work; remaining work; approvals; actual verification results; blockers; exact next action. Store in approved persistent location; never include secrets. Resume by validating actual state rather than repeating completed work.

## Migration-only extension

If explicit PHP→Rust mode is approved, link the [assessment](migration-assessment.md), [compatibility matrix](migration-compatibility-matrix.md), [ownership register](migration-ownership.md), [cutover runbook](migration-cutover.md) and [database identity/isolation reference](../references/migration-database-isolation.md). Record source and target framework/runtime versions, exact retained database product/version, active identity assertions, schema/ledger authority, parallel target design, cleanup ownership, and compatibility/recovery decisions. MySQL and MariaDB need separate evidence; SQLite uses run-owned files and does not require a database service. No automatic schema, frontend or engine replacement.
