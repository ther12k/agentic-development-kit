# PHP Laravel → Laravel Rust: migration lifecycle

This is a separately approved reimplementation with behavioral and data compatibility, not a syntax converter, framework upgrade command or reason to discard a working PHP app. Laravel Rust is a beta in the December 2, 2026 research snapshot. No official automatic converter or cross-language wire-format compatibility is assumed. Verify exact source and target releases. Follow the installed adoption skill for discovery, approvals, canonical issues, evidence and handoff.

## Select the mode before inspecting or changing a project

| Situation | Correct starting mode | Boundary |
|---|---|---|
| Fresh Laravel Rust application | `initialize-project` with the Laravel Rust profile | Discovery first; no scaffold until the fresh-project gates are approved. |
| Existing Laravel Rust application | `adopt-project` with the Laravel Rust profile | Preserve the existing application and native guidance; no re-scaffold. |
| Existing PHP Laravel application, ordinary adoption | `adopt-project` in the existing PHP stack | Stay in PHP. Do not infer a Rust migration from adoption, profile selection or a performance claim. |
| Existing PHP Laravel application, migration feasibility requested | `adopt-project` with this migration mode | Only an explicitly approved read-only assessment; stop at its decision gate. |

A real read-only feasibility assessment needs explicit scope and approval too. It does not authorize running application scripts, Composer hooks, Artisan, tests, installers or migrations; connecting to production; or exporting, copying or changing data. A decision to stay on PHP, defer or reject the port is a valid result.

## Approval gates

Treat each gate as a separate decision and record its exact scope. Approval of one gate never grants approval for a later one.

| Gate | May authorize | Does not authorize |
|---|---|---|
| **A0 — assessment** | The named read-only inventory and owner questions in the permitted workspace | Script/test execution, production access, data export/copy, implementation, cutover or retirement |
| **A1 — design** | A compatibility design, bounded slice proposal, risks and acceptance plan | Code changes, target scaffolding, data movement, deployment or routing changes |
| **A2 — implementation** | Code changes for the named capability in an approved isolated target workspace, with approved synthetic fixtures and checks | Exporting/copying existing application data, production access, cutover or PHP retirement |
| **A3 — data movement** | A specifically named export, import, backfill or other transfer with source, destination, data classes, operator and recovery scope | Any unspecified data, destination, environment or future cutover |
| **A4 — cutover** | The named rehearsal or production traffic/ownership transition for the approved release and capability | Legacy retirement or destructive schema contraction |
| **A5 — retirement** | Removal of named PHP routes, jobs, credentials, infrastructure or recovery assets after acceptance | Unlisted resources or automatic cleanup beyond the approved plan |

Generating independent synthetic fixtures for an approved isolated test is not a transfer of existing application data. Sanitizing, exporting, copying, backfilling or importing any existing records is data movement and requires the separate A3 approval. See the [database identity and isolation guidance](migration-database-isolation.md) before any approved database test.

## M0 — Approved read-only feasibility assessment

Capture source revision and dirty-state inventory; actual PHP/Laravel/Composer and database product/version; routes and actors; domain invariants; Eloquent casts/events/scopes; actual schema and PHP migration ledger; packages and extensions; auth/session/token/crypto boundaries without reading secret values; queues, schedulers, storage, frontend, integrations, CI, deployment and recovery. Inspect files before invoking application code or tools with hooks. Classify documented behavior, observed behavior, known defects, proposals and unknowns separately. No production queries, logs, exports, secret inspection or credential use without separate explicit scope.

Ask about the business goal, measured baseline and alternatives; users and critical workflows; supported versions; tenancy; compatibility and beta-risk tolerance; dependencies; downtime; budget; integrations; RPO/RTO; re-login tolerance; and data-retention constraints. Do not invent quantitative targets or assume Rust is faster for this workload. Compare staying on PHP (including ordinary optimization), retaining PHP while extracting a bounded service, capability-by-capability replacement and full replacement. Use the [assessment template](../templates/migration-assessment.md) and [compatibility matrix template](../templates/migration-compatibility-matrix.md). The [worked order assessment](worked-migration-assessment.md) is fictional, synthetic and NOT_RUN; it is not project evidence.

End A0 with one of `GO_TO_DESIGN`, `DEFER`, `NO_GO` or `STAY_PHP`, plus open questions and evidence limits. `GO_TO_DESIGN` is not implementation approval. Record baseline failures before any authorized change.

## M1 — Design the bounded migration

Compare these outcomes before recommending a port:

| Strategy | Use when | Principal concern |
|---|---|---|
| Keep PHP / improve it | No measured migration benefit or beta risk is unacceptable | Opportunity cost, not a technical failure |
| Retain PHP and extract a capability | A bounded service boundary has a justified independent owner | API, identity, data ownership and operational contracts |
| Parallel capability slices (proposal, not default authorization) | Complete workflows can be split with safe route, identity and data ownership | Coexistence, shared schema, writer and recovery boundaries |
| Side-by-side replacement and single cutover | A small bounded application has rehearsable downtime | Parity proof, data recovery and irreversible effects |
| Separate data service or engine | A proven domain or operational boundary requires it | Replication, reconciliation, consistency and rollback complexity |

Preserve the current database engine, business schema, identifiers, public routes, UI and behavior by default. The framework documentation lists PostgreSQL, MySQL, MariaDB and SQLite drivers in the research snapshot; this does not guarantee compatibility with a specific version, schema or package. Keep MySQL and MariaDB as separate support targets. PostgreSQL is a greenfield preference, not a migration mandate. Do not convert engines silently or combine engine conversion, UI redesign and unrelated upgrades with the port. SQLite is file-backed and does not require provisioning a database service; isolate its test files per run.

Map capability dependencies, every route (including auth and internal endpoints), readers/writers, schema authority, migration ledger, background jobs, scheduler, sessions, frontend, storage and external effects. Agree on compatibility, data movement scope, traffic ownership and rollback feasibility before selecting a route split. A workflow may span multiple routes, jobs and shared tables; route-level coexistence is not automatically safe. Use the [ownership register](../templates/migration-ownership.md) and [database isolation guidance](migration-database-isolation.md). Obtain explicit A1 design approval and then explicit A2 implementation approval before creating a Rust target or changing code.

### Illustrative coexistence only

```mermaid
flowchart TD
  U[Clients] --> R[Approved ingress route ownership]
  R --> P[PHP capabilities retained]
  R --> N[Rust capabilities approved for migration]
  P --> D[(Existing database engine)]
  N --> D
  P --> QP[PHP queue and scheduler]
  N --> QR[Rust queue and scheduler]
  O[Single approved schema authority] --> D
```

One writer per capability includes all mutation paths: HTTP, jobs, imports, scheduled commands, callbacks and admin scripts. Separate runtime roles and queue namespaces where feasible. A read-only shadow must not create sessions, send mail, mutate caches, dispatch jobs or call live third parties. If isolation cannot be demonstrated, use separately seeded synthetic databases; do not replay production writes.

## M2 — Foundation and approved slices

Create the target Rust workspace separately only after A2. Keep PHP reproducible, including lockfiles, native scripts, current image, tests and rollback artifact. Preserve PHP's migration history and schema authority unless an approved and proven handoff changes it. Keep Laravel-generated `AGENTS.md` and native framework skills in the Rust target; do not overwrite them with the PHP profile. Verify actual Rust driver features, framework docs, server version and migration-ledger behavior before selecting migration mechanics.

Establish isolated PHP and Rust baselines with independently seeded synthetic fixtures after the safety guard is approved. Prove the hardest compatibility risks first: auth/hash/cipher formats, tenant scopes, schema/ledger, transaction behavior, package gaps and queue payloads. Implement capability slices rather than line-by-line translation. Run differential contracts on separate same-engine databases; test shared-schema coexistence only as a separately scoped scenario. Use the [compatibility contracts](migration-compatibility.md), [slice issue template](../templates/migration-issue.md) and [evidence template](../templates/migration-evidence.md). A read-only slice can prove only its own bounded contracts; it does not de-risk writes, queue handoff or full cutover.

## M3 — Rehearse and cut over only with separate approval

Use the [cutover and recovery guidance](migration-cutover.md), [migration acceptance scenarios](migration-acceptance.md) and the [runbook template](../templates/migration-cutover.md). Demonstrate the exact migration ledger/schema state, backward compatibility, traffic and worker ownership, queue/webhook handoff, backup/restore, reconciliation and rollback after new writes on disposable representative data. Keep the database engine unchanged unless an engine conversion is separately designed and approved. A deployment rollback does not undo schema changes or external effects. If PHP cannot safely consume Rust-written state, traffic rollback is not ready; use only an approved forward-recovery or reconciliation procedure.

A staging rehearsal requires its own A4 scope. Production access, credentials, real-data movement and production cutover require explicit separate authorization. Missing critical parity, identity, ownership or recovery proof blocks release. A merge or implementation approval is never a cutover approval.

## M4 — Handoff and retirement

An adoption task may hand off after its approved engineering scope is accepted or remaining work is explicitly recorded; migration does not need to continue indefinitely. Report development-, merge-, cutover- and retirement-readiness separately. Migration completion requires approved parity and ownership transfer. Keep PHP, its rollback artifact and recovery access until the agreed rollback window, final reconciliation and owner review are complete. Retiring PHP routes, workers, credentials, schema or recovery assets requires A5 approval and a recorded plan. Continue ordinary development through the existing issue workflow.
