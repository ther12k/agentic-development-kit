---
name: laravel-rust-stack
description: Explicit Laravel Rust stack profile for fresh projects, existing Rust projects, or separately authorized migration from PHP Laravel. Verify version compatibility, native skills, Docker, database isolation, behavioral parity, cutover and recovery. Never infer migration consent from adoption.
---
# Laravel Rust technology profile — experimental (design revision 2)

This profile supplements the installed Agentic Development Kit lifecycle skills. It does not grant permissions or replace Laravel's native framework guidance. Do not duplicate discovery, task trackers or generic governance. If a required companion skill/reference cannot be loaded, report the blocker and ask before substituting a workflow.

## 1. Select the operating mode explicitly

| Mode | Companion | Initial action |
|---|---|---|
| Fresh Laravel Rust app | `initialize-project` | Discovery, no scaffold before approval |
| Existing Laravel Rust app | `adopt-project` | Preserve the existing project; do not re-scaffold |
| Existing PHP Laravel, ordinary adoption | `adopt-project` | Keep working in PHP; no Rust migration unless explicitly requested |
| Existing PHP Laravel, requested Rust feasibility assessment | `adopt-project` | Perform only the separately approved read-only assessment |

An existing PHP repository is not an empty Rust workspace. Adoption, framework selection, or loading this skill does not authorize a port. If intent is unclear, ask. Do not migrate any existing project implicitly, regardless of its stack. A read-only assessment itself requires explicit scope and approval; it does not authorize executing legacy scripts, tests, installers, migrations, or accessing production. A decision to stay on PHP is valid.

## 2. Load only relevant references

Read [framework](references/framework.md), [delivery](references/delivery.md), and [acceptance](references/acceptance.md) for Rust work. For PHP→Rust, also read the [migration lifecycle](references/migration.md), [compatibility contracts](references/migration-compatibility.md), [database identity and isolation guidance](references/migration-database-isolation.md), [cutover and recovery](references/migration-cutover.md), and [migration acceptance](references/migration-acceptance.md). Use the [synthetic worked assessment](references/worked-migration-assessment.md) as an example only; it is explicitly unexecuted and is not project evidence. Resolve paths from this skill's own directory. Use the installed companion's task and approval rules. Do not inspect private caches or session databases to find references.

## 3. Shared preflight and engineering contract

- Verify workspace identity, Git status, source/target revisions, disk/memory, concurrent workloads, allowed network and credentials. Preserve dirty worktrees. Use persistent isolated task workspaces and run-owned disposable resources. A worktree, container or loopback URL is not proof of isolation.
- Verify exact current upstream CLI/skeleton, framework maturity, database support, toolchains, lockfiles, image digests and native skill discovery. Use version-matched docs. Inspect executable installers, build scripts, macros, and package hooks before approved execution. No implicit host/global changes.
- Use [engineering contract](templates/engineering-contract.md). Ask only unresolved consequential questions. Record decisions as confirmed, proposed, open, deferred or delegated. Silence is not consent. Separate planned from executed evidence.
- For greenfield, PostgreSQL and native Inertia frontend are preferences, not automatic requirements. Preserve native AGENTS.md and .agents/skills. Build only an approved vertical slice, with PRD/design, GitHub governance, Docker and actual verification.
- For existing Rust, follow adoption, not re-scaffolding. For either mode, verify explicit test-only database credentials before any test boot or migration.

## 4. PHP Laravel migration mode

1. **M0 assessment (read-only, separately approved):** inventory actual PHP/Laravel/Composer versions, routes, permissions, Eloquent behavior, engine/version/schema and migration ledger, packages, jobs, sessions, files, frontend, integrations and operations. Capture current behavior and baseline gaps from the explicitly permitted scope. No test, script, installer, migration, data export/copy, or production access is implied. Use the [assessment template](templates/migration-assessment.md), [compatibility matrix](templates/migration-compatibility-matrix.md), and [synthetic worked assessment](references/worked-migration-assessment.md). End with GO_TO_DESIGN, DEFER, NO_GO or STAY_PHP; none approves implementation.
2. **M1 design and implementation approval:** agree on parity scope, coexistence strategy, source of truth and migration ownership, exact database-engine retention and version, auth/session transition, side-effect ownership, availability/recovery targets, milestones and stopping conditions. Use the [ownership register](templates/migration-ownership.md). Preserve existing engine, schema, IDs, data, URLs and business behavior by default; do not combine engine conversion, frontend redesign or unrelated upgrades with the port. Design approval alone does not authorize implementation: obtain separate explicit approval for a target workspace, code changes and named capability slice.
3. **M2 proof and slices:** establish isolated PHP and Rust baselines with independently generated synthetic fixtures only after test safety and implementation scope are approved; prove the hardest compatibility risks first. Implement approved capability slices, not line-by-line PHP translation. One authoritative writer per capability by default; no uncontrolled dual writes or competing workers/schedulers. Use the [database identity and isolation contract](references/migration-database-isolation.md) for PostgreSQL, MySQL, MariaDB or SQLite. Any export, copy, import or backfill of existing application data—even if described as test preparation—requires separate explicit A3 authorization. Run differential contracts, migration/data reconciliation, authorization and packaged-binary verification only within their approved scope. Use the [slice issue template](templates/migration-issue.md) and [evidence template](templates/migration-evidence.md). Never treat matching method names as compatibility proof.
4. **M3 rehearsal and cutover:** demonstrate ledger handoff, forward compatibility, traffic ownership, queue and webhook handoff, rollback after new writes, backup/restore and recovery on disposable representative data. Use the [cutover runbook template](templates/migration-cutover.md). Missing critical parity or recovery proof blocks release. Staging rehearsal and production cutover each require explicit, separate authorization; production credentials, real-data movement, routing changes and cutover are not implied by implementation approval.
5. **M4 handoff and retirement:** close the adoption/migration project when approved scope is accepted or unresolved work is explicitly handed off; no indefinite audit. Keep legacy PHP until the approved rollback window, reconciliation and owner retirement approval are satisfied. Retirement requires separate explicit approval. Report development-, merge-, cutover- and retirement-readiness separately. Continue via normal issue-driven development.

## 5. Execution and evidence boundaries

Immutable before-state, append-only corrections, exact tested source and merge-candidate revisions, actual exit codes, expected/discovered test inventory, ownership and teardown evidence. Distinguish observed facts, suspected defects, reproduced failures and proposals. A compiler or green CI alone is not parity or release proof. A proposed advisory exception is not approved.

At most two unsuccessful attempts for the same suspected cause without new evidence; a distinct evidenced cause may justify another scoped attempt only within approval, safety, cost and resource limits. Stop for material safety failure or required human action. Record a durable resumable checkpoint. Do not access production, reset persistent databases, expose secret values, change global tools, prune shared caches, push/merge/deploy or change external resources without appropriate authorization.
