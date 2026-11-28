# Brownfield adoption standards

## Documentation recovery, not regeneration

Find canonical product and architecture docs. Preserve accepted requirements and ADR history. Draft missing PRD sections from owner-approved outcomes, not merely existing code. Trace implemented behavior to evidence, and flag conflicts between docs and implementation as decisions or bugs rather than automatically changing either. Maintain as-is context/component/ERD/sequence/deployment diagrams and clearly labeled proposed target diagrams only where differences matter. Include auth and failure paths, external consumers and network/storage/trust boundaries. Validate Mermaid syntax when possible; do not report rendering without executing a renderer. Reuse existing documentation locations. Do not clone an existing PRD into a competing canonical file.

## Docker and runtime compatibility

Docker is the target standard: reproducible build, development hot reload, isolated test resources, production image smoke, explicit private networks and persistent dev storage, validated env, non-root runtime, health/readiness, no embedded credentials, controlled migrations, and run-owned cleanup. Existing containers can be adapted rather than replaced. Confirm actual runtime user, base image, architecture, ports, reverse proxy, device/worker listeners and managed services before changing. Retain production data volumes and existing service names/contracts until a deliberate migration. Production rollout/release authorization is separate. Do not expose a database, reset persistent volumes, mount the Docker socket inside app containers or run privileged containers merely to make development convenient.

## Engineering and CI

Keep the current runtime, framework, database and supported integrations. Choose upgrades only for an approved need (security/support/compatibility/value), verify in separate tasks. Preserve existing migrations and constraints; do not regenerate a baseline or rewrite history without a separately approved, tested data migration strategy. Use the actual release migration runner for verification of clean installation, upgrade of representative prior data and rerun behavior. If development relies on direct schema pushing, create a deliberate transition to reviewed migrations. Existing apps may have boot-time schema work; audit before removing it.

Use current verified commands. Provide small fast-check and full-verification entry points, independent test discovery and real integration coverage, Docker image smoke and automated scans. Add tests for changed behavior and critical regression paths first; collect evidence for previously failing cases. For lint/type debt, agree a measurable baseline and reject new debt; migrate by module or rule. Preserve existing mandatory tests and never convert a failure to an unexplained skip. Do not create placeholder tests to satisfy CI. Define explicit security exception policy and expiration.

CI must run actual checks with least privilege, frozen dependency installation, reviewed/pinned action dependencies and no production secrets in untrusted PRs. Required aggregate check must reject failed, cancelled, or unexpectedly skipped mandatory jobs. Protect workflows and verifier changes via review and restricted identities; repository files alone cannot enforce the review policy. Test safe deliberately failing cases, not just a green workflow. If existing CI is red, establish a truthful baseline, prioritize blockers and obtain explicit temporary exceptions or a staged rollout; don't mark mandatory failed checks successful. Preserve existing protections until replacements are verified. Release builds are immutable; verify and promote the same image digest, with environment-specific configuration. Enable active deploy jobs only for an approved target and credentials. Rollback image and database recovery are separate concerns.

## GitHub and agent workflow

Ask which tracker is canonical. If GitHub is used, reuse existing issues/projects/milestones and label meanings. Propose mapping/additions for type:feature, type:bug, type:task; priority:p0..p3; risk:low/medium/high; optional area:* labels. Status belongs to the existing board or fallback status labels, not both. Do not delete labels, bulk edit issues or fabricate issue IDs. Draft existing-project adoption issues with acceptance, dependencies and baseline evidence. Use existing form conventions or adapt initialize-project templates. Report sensitive vulnerabilities privately through the approved process, not in public issues.

Use short-lived task branches and PRs where compatible with existing workflow. Do not rename main/default branches or reset history as part of adoption. Prefer squash merge for small task branches if owner approves. Use closing keywords only for complete issues. PR evidence should include tested commit identity, before/after checks, known baseline failures, risk, API/data changes, regression, rollout/rollback and acceptance mapping. Require current checks and authorized review/merge. AI review is additional inspection, not independent human approval. Record remote protection availability and verification; remote actions require delegated permission. Default owner retains merge, release and production deployment authority.

Keep existing AGENTS.md and project-specific rules, reconcile contradictions with the owner, add exact commands and approval boundaries, and reuse global skills. Read/search-only reviewer should have no write/unsafe shell capabilities. Inspect installed agent config schema, never auto-trust hooks or edit user-level settings without authorization. Verify in a fresh session. Guidance and hooks are not a sandbox. Isolate credentials, environment and database privileges. Separate agent changes to enforcement from ordinary implementation review.

## Staged adoption

- Safety PR: fix only verified unsafe tooling or missing isolation; preserve baseline failure record and prove refusal and allowed paths.
- Verification PR: unify real checks, fix stale migration/test paths, preserve existing coverage; test negative gate behavior.
- Governance/docs PR: reconcile PRD/design and introduce compatible issue/PR and agent workflow, owner config separately.
- Docker/delivery PR: adapt dev/test image lifecycle, packaged behavior and release plan; verify real topology.
- Focused debt/security/feature PRs: take on individually approved tasks with regressions and compatibility tests. Order is a default; if CI requires Docker or safety requires environment changes, make those dependencies explicit.

Acceptance is per approved slice. Unresolved debt may be deferred only by explicit owner decision with rationale, scope and expiry/exit condition. Unsafe execution and falsified evidence are not acceptable exceptions.
