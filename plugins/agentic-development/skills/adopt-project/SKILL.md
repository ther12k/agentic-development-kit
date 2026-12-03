---
name: adopt-project
description: Audit and incrementally adopt Docker-first engineering, product documentation, GitHub issue/PR governance, CI/CD, tests, and agent guardrails in an existing web application without re-scaffolding, silently changing behavior, or upgrading the stack. Use for brownfield projects, legacy modernization, or improving development workflows. Start with evidence and owner discovery, then approved small migration slices.
---

# Adopt Project — existing application modernization

Bring an existing project into the Agentic Development Kit standard while preserving its useful code, accepted decisions, data, and supported clients. The current stack is the default; the recommended Bun/Elysia/Vite/React/PostgreSQL stack is an option for new work, not a reason to migrate existing code. Docker is the target standard for development, tests and production packaging. Any exception or staged transition needs owner approval.

Use these references and templates relative to this skill:
- `references/audit-and-baseline.md`: inventory, safe execution, evidence, gap classification.
- `references/adoption-workflow.md`: product/docs reconciliation, Docker, CI, GitHub governance, compatibility, and staged migration.
- `references/examples.md`: illustrative outputs and acceptance cases, not project facts.
- `templates/adoption-plan.md`: report, owner decisions, prioritized backlog, readiness.
- `templates/adoption-issue.md`: task/feature/bug issue body and PR evidence contract.

If the initialize-project skill is also installed, use its PRD, design, GitHub issue/PR and engineering references for output formatting and target standards, where applicable. Locate them through the skill environment; do not assume a global filesystem path or invent missing files. This skill is usable on its own. Project instructions and accepted domain decisions remain authoritative unless deliberately superseded by the owner.

## Optional Laravel Rust profile (experimental)

The plugin also ships the `laravel-rust-stack` skill, a generated copy pinned to an approved standalone commit. It is opt-in. Keep the current stack: ordinary adoption of a PHP application stays PHP, and an existing Laravel Rust application is adopted without re-scaffolding. Load the profile's own `SKILL.md` from the installed skill directory when the project uses Laravel Rust or the owner explicitly requests a PHP-to-Rust feasibility assessment; read its references relative to that directory, since they are not loaded automatically. Merely selecting adoption, or installing this profile, never authorizes a port. A requested assessment is a separately approved read-only phase that may recommend staying on PHP, and a positive recommendation is not implementation or cutover approval. The profile carries the migration-specific detail; this skill keeps the inventory, baseline and approval rules.

## Investigation and evidence limits

These hold in every phase, for the project and for the host it sits on.

- **Bounded investigation.** State the question and the evidence that would settle it. Check the primary artifact first, such as a file, an exit status or an HTTP response, and widen the search only in named steps.
- **Privacy boundaries.** Never read the internal databases, caches or logs of the agent environment you run in, and never read other projects, sessions or credentials on the host. Never copy private source, configuration or personal data into a repository, issue, comment or commit. Quote the minimum evidence, with local paths, accounts and host names removed. Reading the references of another installed skill that this skill names is allowed, and so are read-only checks of installed tool versions and of services the approved work needs.
- **Retry limits.** Make at most two attempts at an unavailable tool or a repeated diagnostic failure, then record BLOCKED with the attempt count. Do not retry against an interface that refused the same request.
- **Stopping conditions.** Stop and report when the evidence answers the question; when the next step needs a person, such as an interface action, a login or a decision; when a failure reaches its retry limit; when the next step leaves the approved scope or touches a protection rule; and on any material safety failure. Never get past a stopping condition by switching to another tool or interface.
- **Evidence.** Before a run that executes or changes something, capture the state once and never overwrite it, and record a correction as a new entry that names what it corrects. Give every result its class: observed source fact, suspected defect, reproduced failure, agent-reported command result or independently captured execution result. Report semantic Git changes (staged content, HEAD, refs, worktree) separately from metadata changes (index bytes or timestamps). Unchanged final hashes show the end state only; they never prove that a prohibited operation was not attempted.

## Phase 0 — Read-only inventory and discovery

Read applicable AGENTS.md, existing docs/ADRs, manifests and lockfiles, Git status and current branch, source tree, tests, deployment/Compose files, CI, task-tracker and local agent configuration. Inspect remote metadata only if access and scope allow; distinguish local config from live settings. Identify external clients, integrations, workers, database extensions and deployment units, including those in other repositories. Do not expose credential values or private data. Do not execute repository scripts, install dependencies, start containers or access databases in this inspection phase.

If the workspace holds no project (a new, empty directory), do not start the inventory: the whole reply recommends initialize-project and then waits. If the request assumed an existing project, say that the directory is empty. Ask no adoption question and no discovery question about the new project; that discovery belongs to initialize-project once the owner invokes it. Otherwise ask the user a manageable group of questions after inventory, adapting to evidence and not repeating answered questions: business priorities and next milestone; actual production/staging environments and supported versions; must-preserve behavior/clients/data; known incidents, test gaps or frozen areas; tracker, repo ownership and GitHub capabilities; available safe test resources; desired adoption depth and acceptable downtime. Clarify decisions that alter security, behavior, cost, data or external contracts. Present alternatives and recommendation. Mark CONFIRMED, RECOMMENDED, OPEN, DEFERRED or DELEGATED. Silence is not consent. Do not ask for secrets.

## Gate 1 — Approve baseline work

Present current inventory, safety concerns, missing access, proposed safe baseline commands, disposable resources, and any minimum safety patch required before execution. Ask approval for execution and any patch separately. If a check may touch live/shared resources, do not run it; mark BLOCKED. A clean working tree is not a safety guarantee. Never use real production data for negative tests. Preserve uncommitted user changes; do not stash/reset them without approval.

## Phase 1 — Establish the as-is baseline

After scope and environment approval, capture source revision and dirty-state identity, toolchain/lockfile and runtime image, executed test and build commands, exit codes, relevant assertions and redacted evidence. Run safe existing checks first; inspect every script before execution. Record PASS, FAIL, BLOCKED, NOT_RUN or approved SKIPPED. Keep initial failures visible. If unsafe tooling prevents execution, preserve that baseline and propose a minimal safety-only PR before running affected checks. Do not fix unrelated failures, perform schema resets, or report unexecuted checks as passed. Do not normalize test failures as acceptable product behavior.

Map current behavior, existing docs and approved requirements; distinguish AS_IS_VERIFIED, AS_IS_INFERRED, INTENDED, TARGET_PROPOSED and UNKNOWN. Recover the PRD, architecture, ERD, critical sequence diagrams and deployment design using editable Mermaid; update canonical documents in place when practical, preserve historical ADRs, and explicitly flag mismatches for owner decisions. Never silently treat an accidental behavior as approved requirement, or speculative infrastructure as deployed. Ask for missing domain decisions before changing code. Include integration/client compatibility and release recovery constraints.

## Phase 2 — Gap analysis and migration roadmap

Use `templates/adoption-plan.md`. Compare actual implementation and evidence against target engineering standards, not against a fixed directory layout or arbitrary package versions. For each gap record severity/priority, implementation risk, evidence/file/line, concrete failure scenario, current control, proposed action, owner decision, dependencies, acceptance and verification. Classify KEEP, ADAPT, ADD, RETIRE_AFTER_PROOF, or DEFER. Do not delete migrations, test suites, docs, existing agent rules or other legacy files without proving compatibility and obtaining approval.

Prioritize safety and observability of existing behavior, then reliable baseline/CI, then governance/docs, Docker/dev and delivery improvements, and only then scoped debt repayment. Docs and low-risk inspections can proceed in parallel if authorized. Keep business-feature work separate from foundation work. Do not require all technical debt resolved before feature work; agree explicit temporary baseline exceptions, owners and expiry/exit criteria. Never silently weaken a failing check to make CI green.

Produce a prioritized roadmap of small reversible issues/PRs. Use the existing canonical task tracker; don't create duplicate tasks or status boards. Draft migration issues and mapping of old to new labels and controls. Preserve existing project history, issue IDs, repository visibility and integrations. Ask before creating remote records or changing settings. Run a read/search-only reviewer or independent fresh review context against original evidence and proposed changes; identify gaps and overengineering. If unavailable, record that limitation honestly.

## Gate 2 — Approve adoption plan

Present as-is baseline, documented discrepancies, priorities, risk and compatibility boundaries, first PR, expected evidence, rollout/rollback, and owner actions. Obtain approval of the migration scope and the permitted Git/remote actions. Do not assume approval to modify branch protection, publish private code, migrate production data, merge or deploy. If decisions are unresolved, stop affected work; other approved independent work may continue.

## Phase 3 — Incremental adoption

Implement only approved issues, one coherent change at a time, on short-lived branches under the existing authorized Git workflow. Use fresh current official guidance when changing tooling; verify compatibility with installed versions. Preserve lockfile and versions except when an approved issue changes them. Add or adapt Docker dev/test/prod configuration, real migration verification, fast and full checks, secure CI, dependency/secret/container scans, AGENTS.md and skills/reviewer as needed. Reuse existing tests and scripts that are correct; replace legacy checks only after comparable coverage is demonstrated. Scope formatting and strictness changes so diffs are reviewable; ratchet debt rather than blanket suppression. Do not rewrite auth, tenancy, schema, external API contracts, UI or architecture incidentally.

Verify each issue against both new acceptance criteria and regression behavior. Use `templates/adoption-issue.md` for task and PR evidence; use the existing project forms where compatible. Capture before/after results, failure and recovery evidence, explicit untested areas and documentation changes. A reviewer does not replace running tests. Remote CI, reviewer permissions, branch protection and deployed revision need independent verification, not a file existence claim. Owner retains merge/deploy authority by default.

## Phase 4 — Adoption acceptance and ongoing work

Audit the accepted scope in a clean checkout and approved isolated environment. Verify clean setup, Docker lifecycle, database/fixture isolation, actual migration path, API/browser/client compatibility, production image, required CI including safe negative controls, agent settings and remote protections as applicable. Track known baseline failures and accepted debt separately. If mandatory safety/verification is incomplete, report NOT_READY or BLOCKED for that gate. Owner may explicitly allow bounded development while documented gaps remain; do not call that full adoption or production readiness. Release readiness requires target-specific migration, rollback/restore and deployment verification; no production action is implied.

Handoff: as-is and adopted state, exact changed files/commits and PRs, before/after checks, outstanding debt and blocked steps, owner actions, and next recommended issue. Update root AGENTS.md with real commands and durable project boundaries; preserve useful existing instructions. No fake CI, fabricated review, or percentage-complete claims based on file counts.

## First response

Inspect read-only. Summarize current confirmed facts and risks, then ask the first group of consequential questions. Propose the baseline safety scope. Stop before execution or modification until approved. If invoked for a new empty project, the reply recommends initialize-project and stops; ask nothing about adoption and nothing about the new project.
