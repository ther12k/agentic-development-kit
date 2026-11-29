# Foundation audit and handoff

Use a fresh read-only reviewer and actual execution by the authorized main agent. Review original acceptance criteria, not only the implementation summary. No runtime execution on production or persistent development DB for negative tests. Use isolated copies/worktrees and unique test resources; clean up only owned resources. Record tested revision plus dirty-diff identity if uncommitted, commands/exit codes, run IDs, sanitized artifact links, reviewer findings and limits. Report each finding as reproduced, with its command and exit status, or as suspected; never present the latter as the former, and say which results only the author has run.

## Audit matrix

Adapt checks to the approved engineering contract. A check may be excluded from the mandatory job graph only when it is genuinely inapplicable and the owner approves the decision before implementation; record the rationale. Missing infrastructure or failed execution is not inapplicability.

| Area | Required proof | Negative test or inspection |
|---|---|---|
| Discovery | approved scope, decisions, PRD, consistent diagrams | unresolved blocking decisions identified |
| Stack alignment | approved choice, compatibility matrix, commands, dependencies, CI and docs agree | no unapproved default-stack tools or stale commands in alternate stack |
| Setup | clean checkout, documented Docker startup, hot reload, clean stop preserving dev data | missing config fails with useful redacted error |
| Static checks | format, lint, strict browser/server typechecks | deliberate applicable static-check violation and forbidden dependency/import rejected |
| Test suites | independent discovery, actual unit/integration/browser runs | failing assertion, zero expected tests and unexpected skip fail gate |
| DB | scoped identities, disposable DB, actual migration install/rerun, representative persistence (if applicable) | missing test URL, unsafe/unowned target refused before destructive execution; runtime role cannot perform DDL |
| Packaging | built production image, smoke against actual dependencies, correct selected application routing, non-root/no leaked secrets | bad dependency/readiness failure, test fixtures not exposed in prod |
| CI | real PR job outputs, exact tested revision, required aggregate | intentionally failed/skipped job does not yield aggregate success; cancellation not accepted |
| Remote GitHub | applied rules, expected check source, restricted credentials, review policy | demonstrate failure blocks merge via disposable test PR/rules inspection; never weaken production rules for test |
| GitHub artifacts | issue forms recognized, labels present, actual workflow docs, PR contract | validate labels match forms, blocked issue not considered Ready |
| ZCode | root rules loaded, selected skill, reviewer allowlist, actual approved settings | reviewer cannot write; no uncontrolled global hooks; if hooks used, test allowed/denied/error cases safely |
| Release | design exists, live actions only if approved | distinguish unprovisioned staging/prod, never publish/deploy for audit |

Test guardrail refusal with controlled synthetic resources, not real unauthorized systems. Do not force-push or attempt a protected branch write to a live repository solely for an audit; use disposable equivalent repo/authorized controlled test or inspection and mark limits. Confirm required aggregate and settings on actual repository, not merely a clone. A reviewer tool allowlist must be verified using actual installed version. If read-only reviewer unavailable, fresh context is weaker; state limitation and request owner decision.

## Result states

PASS = actually executed/inspected as appropriate and evidence satisfies acceptance; FAIL = check failed; BLOCKED = prerequisite or approval absent; NOT_RUN = unexecuted; SKIPPED = explicitly approved not-applicable exception with rationale (not an alternative to mandatory required checks). For remote configuration awaiting owner action use BLOCKED/MANUAL_REQUIRED or NOT_RUN/NOT_VERIFIED. Distinguish local foundation ready, remote merge readiness and release readiness. Full readiness requires all mandatory acceptance and actual protections verified; no claims of production readiness from local green. A separately scoped owner-approved local-only continuation may be allowed, but report remote enforcement missing and do not integrate/deploy remotely.

## Final readiness decision

Use `templates/docs/foundation-report.md`. Report exact implemented files, evidence, critical/high findings, unresolved approvals, missing infrastructure, decisions made under delegation and owner next steps. Gate 3 is explicit owner acceptance; stop at handoff. If a real feature is still absent, record that foundation testing does not establish product correctness. Begin feature work only under approved issue contract.
