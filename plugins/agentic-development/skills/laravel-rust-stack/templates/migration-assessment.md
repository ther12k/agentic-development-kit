# Migration assessment — draft / approval required

Task/issue: TBD · Owner: TBD · Date: TBD

Source PHP repository, revision and dirty-state record: TBD
Target Rust workspace/revision (not created until approved): TBD
PHP/Laravel/Composer versions and exact database product/version: TBD
Target candidate framework/driver/toolchains and beta acceptance: TBD

## Why migrate?
Business goal, measured baseline/bottleneck, expected outcome, costs, alternatives (including staying on PHP), proposed outcome `GO_TO_DESIGN`, `DEFER`, `NO_GO` or `STAY_PHP` (the same outcomes as the [migration lifecycle](../references/migration.md); a recommendation is not an approval record). Do not assume Rust is faster for this workload. Separate framework benchmark claims from application measurements.

## Inventory
| Area | Actual source evidence | Target gap / consequence | Status |
|---|---|---|---|
| Routes, domain workflows, roles, tenancy | TBD | TBD | UNKNOWN |
| Models, schema, migrations, data invariants | TBD | TBD | UNKNOWN |
| Sessions, tokens, hashes, encrypted fields | TBD | TBD | UNKNOWN |
| Composer packages and PHP extensions | TBD | TBD | UNKNOWN |
| Frontend, storage and third parties | TBD | TBD | UNKNOWN |
| Jobs, scheduler, callbacks, side effects | TBD | TBD | UNKNOWN |
| CI, deployment, backup/recovery | TBD | TBD | UNKNOWN |

Link compatibility matrix, ownership register, as-built diagrams, existing PRD and baseline evidence. Classify observed fact, suspected defect, reproduced failure, proposal or unknown. Document product parity scope and separate behavior changes. Do not duplicate the existing PRD or backlog.

## Decisions and next action
| Decision ID | Question and tradeoff | Blocks phase? | Status / approved choice |
|---|---|---|---|
| DEC-___ | Beta risk and migration strategy | M1 | OPEN |
| DEC-___ | Existing DB engine retention / separate conversion | M1 | OPEN |
| DEC-___ | Identity and session transition | Affected capability | OPEN |
| DEC-___ | RPO, RTO, downtime, rollback window | Cutover design | OPEN |

Approval record (mark each independently; no approval is inferred): A0 read-only assessment; A1 design; A2 named implementation slice; A3 named data export/copy/import/backfill; A4 staging rehearsal; A4 production cutover; A5 named legacy retirement. Status/owner/scope/evidence for each: TBD. Next authorized action: TBD. Blocker: TBD.
