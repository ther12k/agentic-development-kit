# Existing project adoption — [project]

Revision / dirty-state identity: [record]
Inspected scope and exclusions: [record]
Owner decisions and approvals: [record actual scope]
Execution environment: [redacted, disposable]

## Current state

| Area | Finding with evidence label | Evidence | Preserve / adapt |
|---|---|---|---|
| [area] | [finding + Reproduced failure / Suspected defect / Observed source fact / Decision for the owner / Missing information] | [path/line or run] | [decision] |

## Baseline checks

| Check | Command / run / revision | Expected / observed | Status | Limitation |
|---|---|---|---|---|
| [check] | [actual, no secrets] | [assertion] | NOT_RUN | [why] |

## Documentation reconciliation

| Canonical doc | Observed discrepancy | Owner decision / status | Planned edit |
|---|---|---|---|
| [PRD/ERD/sequence/deploy/etc.] | [intent vs evidence] | OPEN | [proposal] |

## Decisions

| ID | Question / options | Recommendation / rationale | Owner answer | Status |
|---|---|---|---|---|
| DEC-[id] | [decision] | [tradeoff] | [actual] | OPEN |

## Gap register and issue drafts

| ID | Evidence / failure scenario with label | Priority | Change risk | KEEP/ADAPT/ADD/RETIRE_AFTER_PROOF/DEFER | Dependency / acceptance | Issue |
|---|---|---|---|---|---|---|
| GAP-[id] | [evidence] | [p0-p3] | [low-high] | [action] | [criteria] | DRAFT |

## Proposed rollout

For each small PR: scope, non-goals, dependencies, compatibility, regression checks, rollout and recovery. Separate safety fixes, CI, documentation/governance, Docker/delivery, and debt changes as appropriate. Document dependency-driven ordering. No automatic production release.

## Owner actions and approvals

- [ ] Approve safe baseline resources and commands, including their declared side effects and teardown.
- [ ] Resolve blocking decisions and approve first implementation slice.
- [ ] Confirm allowed Git/remote actions and protected merge policy.
- [ ] Accept known debt with owner, expiry or exit condition.

## Acceptance report (update after implementation)

| Gate | Status | Evidence / owner action |
|---|---|---|
| Local baseline and regression verification | NOT_RUN | |
| Docker/test isolation and actual migration path | NOT_RUN | |
| Packaged image smoke and relevant client compatibility | NOT_RUN | |
| Local agent configuration and permissions | NOT_VERIFIED | |
| Remote CI and branch protection | NOT_VERIFIED | |
| Release/deployment readiness | NOT_RUN | |

Use PASS/FAIL/BLOCKED/NOT_RUN/approved SKIPPED for executed-check records; use NOT_VERIFIED/MANUAL_REQUIRED for controls without proof. Conclude adoption READY / NOT_READY / BLOCKED for agreed scope. If bounded feature development is authorized despite debt, state limitations explicitly. Do not equate adoption with production readiness.
