# Capability ownership and transition register

Proposed source and target artifacts: TBD. Ingress, identity authority, schema authority and operational owner: TBD. No live routing or data access authorized by this register.

| Capability / resource | Current owner | Allowed readers / writers | Target owner | Handoff prerequisite | Recovery owner / compatibility | Status |
|---|---|---|---|---|---|---|
| Authentication and session namespace | PHP (example) | TBD | TBD | Approved identity and session tests | TBD | PROPOSED |
| Business table / mutation workflow | TBD | TBD | TBD | Data and authorization parity | TBD | PROPOSED |
| Migration ledger / schema | TBD | Separate migration identity | TBD | Baseline and upgrade proof | TBD | PROPOSED |
| Queue, delayed jobs, scheduler | TBD | TBD | TBD | Drain/park and ownership fence | TBD | PROPOSED |
| Storage, cache, webhooks | TBD | TBD | TBD | Namespace, signature and retry proof | TBD | PROPOSED |

List every mutation entrypoint including HTTP, background jobs, imports, console/admin commands and callbacks. Default to one authoritative writer per capability. A shared database is not shared write authority. Include route-to-capability mapping, cross-capability transaction dependencies, least-privilege roles, worker identities and explicit transition steps. Record any approved exception with conflict handling, reconciliation, idempotency and rollback tests. No uncontrolled dual writes.
