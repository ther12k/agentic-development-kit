# Compatibility matrix — fill from source and verified target

Use one row per observable capability, not per PHP file. Link [compatibility guidance](../references/migration-compatibility.md). All sample entries below are placeholders, not tested results.

| ID | Capability and requirement | PHP source / actual behavior | Rust candidate / approach | Risk | Evidence / expected result | Decision / status |
|---|---|---|---|---|---|---|
| MC-001 | User authentication | TBD | Verify legacy hashes, session transition | High | Success, denial, re-login and rollback compatibility | UNKNOWN |
| MC-002 | Existing database constraints | TBD | Preserve engine and schema | High | Prior-schema upgrade, rerun, data invariants | UNKNOWN |
| MC-003 | Business workflow | TBD | Native action/handler | TBD | Differential API/UI and database assertions | UNKNOWN |
| MC-004 | Background job | TBD | Retain PHP or native Rust job | TBD | Drain/retry/idempotency/recovery | UNKNOWN |
| MC-005 | Frontend interaction | TBD | Retain or approved parity rebuild | TBD | Real browser and accessibility | UNKNOWN |

Disposition: RETAIN_PHP / PORT / ADAPT / REPLACE / RETIRE_WITH_APPROVAL / DEFER. Verification: PASS / FAIL / BLOCKED / NOT_RUN / NOT_APPLICABLE. Never use disposition as a test status. Record direction of compatibility (old→new, new→old), environment, exact artifacts and unresolved decision IDs. Differences must be explicitly accepted, not normalized away. Include unsupported packages and fallback plan.
