# GitHub and agent task lifecycle

Default for a small team using GitHub Issues and Actions. Adapt to confirmed repo visibility, plan, team, and permission constraints. If an alternate repository or issue platform is approved, translate the workflow, issue contract, labels/status, evidence, review and merge protection to supported equivalents. Do not configure GitHub resources just to match this reference. This is the workflow contract to persist in `docs/engineering/workflow.md` (or equivalent) with actual project choices; root AGENTS.md must link to it. Do not use this initialization skill for every ticket.

## 1. Ownership, remote setup and bootstrap

Confirm repository owner/name, visibility, licensing (do not invent a license), tracker, eligible reviewers, GitHub plan/features, and credential scope. Keep owner/admin credentials out of coding sessions. The agent may create labels, issues, push task branches and open PRs only when that exact scope has been delegated. Default: owner controls merge, repository settings, secrets, releases and deploys. A CLI logged in as the owner is not least privilege. Prefer a restricted identity and permitted remote operations; otherwise owner performs remote actions after reviewing local diffs and drafts. Do not print token values or secret-bearing URLs.

For an empty remote repository, obtain owner approval for a minimal default-branch baseline; set protective rules before granting agent write access wherever possible. Required check registration may need an initial workflow run and existing check source. Owner controls this bootstrap exception, reviews the foundation PR, activates/checks the required gate as soon as available, and records any period without enforcement. Do not claim protection merely from YAML. Existing repos: inspect and reconcile, never reset settings or mass-delete labels/issues. Verify the rule applies to actual agent identity. If plan/permissions do not support a required control, document the limitation, propose a safe alternative (owner-mediated writes or upgraded plan), get an explicit decision; do not call it equivalent enforcement.

## 2. Sources of truth

| Artifact | Source |
|---|---|
| Product outcomes and requirement IDs | Approved PRD in Git |
| Architecture and decisions | Architecture docs and ADRs |
| Work item, scope, priority, assignee | GitHub issue |
| Live work status | GitHub Projects if selected; otherwise open/closed plus status labels |
| Change, evidence, review | PR at a specific head SHA / tested merge candidate |
| Integrated version | Protected default branch |
| Released version | Release and immutable image digest; deployment record |

Milestones express outcomes, not fictional deadlines. Roadmap references milestones and requirement IDs, not duplicate live issue status. Do not mark requirements implemented solely from closed issues. Use PR/test evidence. If another tracker is approved, keep it canonical and link PRs; avoid syncing two writable task queues.

## 3. Issue types and triage

Copy/adapt `templates/github/ISSUE_TEMPLATE/` into `.github/ISSUE_TEMPLATE/`. Create corresponding labels before expecting forms to apply them. Forms are a convenience, not an API enforcement gate; validate agent-created issues separately.

- **Feature** (`type:feature`): user problem/outcome, linked requirement, actor, workflow, acceptance criteria, scope/non-goals, dependencies and risks.
- **Bug** (`type:bug`): expected/actual, reproducible steps, environment/revision, impact/frequency, sanitized evidence, regression acceptance. Investigate before deciding a cause; don't invent reproduction.
- **Engineering task** (`type:task`): refactor, maintenance, docs, security remediation with non-sensitive details, or time-boxed investigation; reason, deliverable, constraints, completion evidence. A research task produces a decision/evidence, not necessarily production code.

Use private vulnerability reporting or an owner-confirmed secure reporting channel. Do not include tokens, customer data, private exploit details, or raw sensitive traces in normal issues. Create SECURITY.md only with actual supported contact/reporting path. Never publish placeholder addresses.

**Ready gate:** one coherent outcome, scope and non-goals, verifiable acceptance, dependencies resolved or explicitly ordered, risk assessed, requirements link where relevant, and authorization to begin. Bug discovery can be a separate investigation issue if reproduction is unknown. Unconfirmed risk/priority must remain unclassified or explicitly open, not silently marked low. Do not set a user as assignee without authority. Do not let the agent unilaterally turn an unapproved idea into committed scope.

## 4. Label taxonomy

Reference data: `templates/github/labels.json`. It is a catalog for explicit, idempotent creation/updating of labels, not an automatic GitHub config. Review a dry-run diff before remote writes. Never delete unrelated labels or rename labels silently.

| Family | Values | Rule |
|---|---|---|
| type | feature, bug, task | One primary type per issue (PR may inherit). |
| priority | p0, p1, p2, p3 | At most one; P0 critical active outage/urgent impact, P1 high, P2 normal, P3 low. Owner/triage approves; urgency is not implementation risk. |
| risk | low, medium, high | One for ready work. Low copy/style; medium normal feature; high auth/tenant/data loss/security/production/control changes. Reassess on scope changes. |
| area | UI, API, DB, infra, docs | Optional, multiple allowed; create others when genuinely useful. |
| status | backlog, ready, in-progress, review, blocked | Use only when no canonical Projects status board. One open status; no done label needed for closed issue. |

GitHub Projects status values: Backlog, Ready, In Progress, Review, Blocked, Done. If using Projects, don't apply status labels. Done = accepted change integrated (or explicitly accepted research result), not necessarily deployed. Closed as not planned/duplicate is not delivered; use close reason or clear note and separate disposition rather than misreporting Done. Blocked work must say why, who/what can unblock it and next action. Do not apply `risk:low` or `priority:p2` by default just because intake is incomplete. Avoid agent/model-specific labels and label explosion; disclose agent use in PR if required instead.

## 5. Branch and commit workflow

Default short-lived issue branches from latest accepted `main`: `feat/24-inventory-create`, `fix/35-empty-list`, `chore/41-ci`. Names are illustrative; use actual issue IDs. Prefer one task per PR; split large tasks into separately verifiable slices. Mark dependent PRs and order merges. Separate worktrees, DBs, Compose project names and port allocation for concurrent agents. Avoid concurrent schema/auth edits without coordination. Never reset/clean/rebase another person's worktree, force-push or delete unrelated branches without authorization.

Before work: read root AGENTS.md, requirement/decision references, issue and existing implementation; inspect clean/dirty status, current base, active work and constraints. Plan proportional to risk. Keep commits coherent and use conventional-style titles (`feat: ...`, `fix: ...`, `chore: ...`) if approved. No requirement to add a commit per tool operation. No commits of secrets, caches, test PII, or generated evidence bloat. Draft PRs may be opened early to surface progress; status Review only when ready and evidence is available.

## 6. Pull request contract

Use `templates/github/pull_request_template.md` with actual issue links and risk. Use `Closes #N` only if merging to default branch completes that issue; use `Refs #N` for partial work. GitHub interprets closing keywords on default-branch PRs. Link requirement and acceptance IDs, scope/non-goals, migration/security/UX impact, actual executed checks with exit results, CI run and tested SHA, screenshots/trace for relevant UI, missing checks, rollback/recovery and reviewer findings. Evidence tied to old diff is stale after meaningful changes; rerun affected checks and review final candidate. Avoid reporting local pass as remote CI success. No fake screenshots or AI-review approvals.

### Risk-based review

| Risk | Planning and verification | Approval |
|---|---|---|
| Low | Brief plan, focused checks, required CI; review when useful | Owner-approved normal merge policy |
| Medium | Issue contract, relevant integration/browser cases, read-only review recommended | Normal authorized review/merge |
| High | Explicit plan and owner scope approval, negative/security/migration tests, fresh independent review | Explicit human review/merge, no automatic bypass |

High risk includes changes to CI, tests that enforce acceptance, auth, permissions, tenancy, secret handling, sensitive exports, data-destructive migrations and deployment controls. Reviewer receives requirement + diff + test evidence, identifies severity, path/line, failure scenario, evidence, correction. Main agent runs tests and addresses findings. Separate model/context improves independence but is not human approval. Block material findings; if owner accepts non-blocking risk, record rationale. No agent uses same identity to approve its own PR as independent review. User approval of task scope is not PR approval.

## 7. Merge and protection policy

Default squash merge small task branches into protected default branch, preserve issue/PR links and meaningful title; allow alternatives only if justified. Delete merged task branch if authorized. No direct push to main, force push, branch deletion, admin/bypass merge, self-approval or fabricated check. Agent prepares PR and requests review; owner/authorized separate identity merges. Auto-merge is optional only for explicitly approved low-risk policy with enforced required checks/review; not default and not for high-risk or bootstrap exceptions. No PR merged while required jobs are failed, cancelled, unexpectedly skipped, stale or unresolved material findings remain.

Owner configure and verify:
- Require PR and stable `ci-required` check (actual name/source confirmed); require expected trusted check source where supported. Use strict up-to-date checks or merge queue (if queue, CI handles `merge_group`). Test deliberate failure and stale candidate. No blanket path filters on required workflow. Restrict force pushes/deletion/bypass roles; include admin/no-bypass when feasible; verify agent cannot bypass.
- Require suitable human approvals and resolved conversations where available. For a team, protect enforcement files with actual CODEOWNERS/review requirements and stale approval dismissal or appropriate latest-push review. For solo maintainer, don't demand an impossible second reviewer; use an owner-mediated merge identity and recorded owner review. AI comments aren't required human approvals. If GitHub can't enforce policy on current plan, document and resolve limitation with owner.
- Review changes to `.github/`, ownership, AGENTS.md, `.zcode/`, verification scripts, test/lint configuration, migration history, auth/security/deploy files. Consider protected organization-level required workflows if available. A repo workflow can be changed by a contributor; check name alone is not a trust boundary.
- Minimal workflow permissions; separate release/deploy identities, protected environments, no production credentials in PR jobs. Restrict third-party action sources and prefer verified immutable action dependencies.

After merge: verify issue status, record accepted change, link follow-up issues rather than hide incomplete scope. Confirm actual CI on merged revision. Deployment is a different operation and state. Do not close issue early for merely written code or a draft PR. No production deploy from an unapproved feature branch.
