# Worked PHP→Rust assessment — fictional, synthetic, NOT_RUN

> **SYNTHETIC EXAMPLE ONLY. NOT_RUN.** `Fable Supply`, its routes, schema, package inventory, versions, records, decisions and owners below are invented to illustrate an M0 read-only assessment. No repository, database, service, secret, personal record or real system was inspected. No command, test, script, migration, data export, copy, implementation, route change or deployment was run. Every compatibility and readiness claim remains unverified; this is not evidence or approval.

This example is limited to one proposed read-only order-detail capability on the same database engine. It does not describe a complete migration or authorize access to an existing company's source or data. The source and target are fictional, and the example remains **NOT_RUN** throughout.

## M0 summary

| Field | Fictional assessment entry | Status |
|---|---|---|
| Application | Fable Supply, a small B2B order portal | SYNTHETIC |
| PHP source | PHP 8.3 and Laravel 11.x proposed for the example; exact lockfile and installed package versions not captured | NOT_VERIFIED |
| Current database | MySQL 8.0.36 proposed for the example; exact product, patch, image and connection not observed | NOT_VERIFIED |
| Target | Laravel Rust beta with a MySQL driver feature to be confirmed against one exact locked release and server version | NOT_VERIFIED |
| Slice | Read order details only; no Rust writes, schema changes, job ownership or data copy | PROPOSED |
| Assessment permission | Illustration only; no owner or permission exists | NOT_GRANTED |
| Initial disposition | **DEFER implementation; staying on PHP remains a valid outcome.** No benefit, compatibility or readiness evidence has been established. | PROPOSED, NOT_APPROVED |

The only possible next decision after a real assessment would be explicit approval to prepare a design for this bounded slice. That would not authorize implementation, real-data movement, cutover or retirement. The separate approval gates are described in the [migration lifecycle](migration.md).

## Fictional endpoint and behavior contract

The sample route and behavior below are hypotheses to verify against source routes, middleware, policies and tests. They are not observed facts.

| Contract item | Fictional proposed behavior |
|---|---|
| Method and path | `GET /api/v1/orders/{order}` |
| Authentication | Laravel Sanctum bearer token; no token value is included. The token's hashing, lookup, abilities, expiry and revocation behavior must be verified from the exact source version. |
| Route parameter | Positive decimal order ID fitting the source database's unsigned 64-bit identifier; invalid or inaccessible values do not reveal another tenant's order. |
| Authorization | Authenticated active user may read an order only when `orders.account_id` equals the user's account. A different account receives the same `404` shape as a missing order. |
| Side effects | No order mutation, payment call, email, job dispatch, cache write or third-party call. The implementation must prove this; the word “GET” alone is not proof. |
| Success | `200 application/json`, returning stable order fields and items in a documented order. |
| Unauthenticated | `401` with the source API's documented error envelope. Exact body and headers are NOT_VERIFIED. |
| Missing or other-account order | `404` with the same public response shape. Exact body and headers are NOT_VERIFIED. |

Illustrative response shape (all values synthetic):

```json
{
  "data": {
    "id": 48102,
    "number": "SO-2026-004812",
    "status": "paid",
    "currency": "USD",
    "total": "42.50",
    "created_at": "2026-11-18T14:05:06Z",
    "items": [
      {
        "sku": "MUG-BLUE",
        "quantity": 2,
        "unit_price": "21.25"
      }
    ]
  }
}
```

The decimal-as-string representation, date normalization, item ordering, error envelope, status codes and hidden tenant behavior are proposed contract points, not assumed Laravel defaults. Capture the actual source behavior and agree on any change before implementation.

## Fictional data and dependency inventory

| Area | Invented source detail | Target question / evidence required | Status |
|---|---|---|---|
| Orders | `orders`: unsigned bigint ID, account ID, number, status, three-letter currency, `DECIMAL(12,2)` total, `DATETIME(6)` creation time, nullable soft-delete time | Confirm actual nullability, indexes, collation, status representation, soft-delete scope, timestamp/time-zone conversion and order-number uniqueness on the exact MySQL schema. | NOT_RUN |
| Items | `order_items`: unsigned bigint ID, order ID, SKU, unsigned quantity, `DECIMAL(12,2)` unit price | Confirm relationship behavior, line ordering, rounding, cascade rules and whether totals are stored or calculated. | NOT_RUN |
| Identity | `users` includes user ID, account ID and active state; Sanctum token records are PHP-owned | Determine whether to verify the exact legacy token format in Rust using read-only access or retain a reviewed identity boundary. No raw token/hash or key is copied into a fixture. | NOT_RUN |
| Authorization | PHP route applies authentication and an account ownership policy | Prove denial for unauthenticated, inactive and cross-account actors. Do not trust a caller-supplied account or forwarded identity header. | NOT_RUN |
| PHP packages | `laravel/sanctum` and the framework's database integration are proposed examples; exact `composer.lock`, PHP extensions and package hooks are unknown | Inspect versions and hooks before any approved execution. Identify whether any package owns scopes, serialization, hidden fields or side effects used by this route. | NOT_RUN |
| Rust dependencies | Exact Laravel Rust release, MySQL driver feature, client version and native auth support have not been selected | Verify exact framework docs and locked dependency graph. Similar names do not prove token or API compatibility. | NOT_RUN |
| Other systems | Order writes may involve payment, email and jobs, but this read-only route is proposed not to invoke them | Trace source observers, middleware, query scopes, cache and service-provider behavior to prove no side effects. | NOT_RUN |

## Ownership and same-engine test design

| Capability or resource | Current fictional owner | Proposed owner for this slice | Gate before any handoff |
|---|---|---|---|
| Ingress and route | PHP application team owns the route; ingress operator is a separate role, currently unknown | PHP remains route owner until a separate traffic decision; ingress operator and rollback operator must be named independently | Verify route mapping, monitoring and a reversible route procedure; no routing change in M0. |
| Authentication and token lifecycle | PHP | Remains PHP-owned; Rust verification strategy is OPEN | Prove legacy token lookup, abilities, expiry, revocation, account identity and safe failure. A reviewed identity boundary or tested exact token compatibility is required. |
| Order and item writes | PHP HTTP routes, jobs and imports | PHP remains sole writer | Enumerate every mutation path; Rust database role has no DML or DDL authority for this read-only slice. |
| Schema and migration ledger | PHP's approved migration runner | PHP remains sole schema authority | Inspect actual MySQL catalog and both framework ledgers; no Rust schema migration or fabricated baseline is proposed. |
| Rust order reads | Not present | Proposed read-only query only | Use an independently seeded disposable MySQL database and scoped read-only role. A production or staging connection is outside this assessment. |
| Queue, payment, email and cache | PHP and their existing integrations | No Rust ownership | Prove the read route cannot dispatch jobs or call live providers; do not shadow production traffic. |

If a later implementation is separately approved, PHP and Rust parity runs should use **independent disposable MySQL databases on the same exact MySQL product/version**, seeded with equivalent synthetic state. Verify actual server product, version, endpoint, database and authenticated account before framework boot; identify schema and migration-ledger objects from the live disposable catalog. The Rust runtime identity for this read-only slice should have only the SELECT access required for the route, including any approved identity boundary, and no schema privileges.

Use separate per-run databases and accounts for parallel tests on a dedicated disposable MySQL server. Prove two runs cannot observe each other's synthetic markers and that one run's cleanup cannot remove the other. Retain the original MySQL engine; do not substitute MariaDB or convert to PostgreSQL. The exact version's driver support and schema behavior are still unknown. Follow [database identity and isolation guidance](migration-database-isolation.md). No service or test database was provisioned for this example.

## Go / no-go prerequisites

This fictional M0 remains **DEFER**: no source evidence or target release was inspected. A real assessment could recommend **GO_TO_DESIGN** only after the review-only criteria below are evidenced and an owner explicitly approves that next design phase. It cannot grant implementation, data-movement or cutover permission.

| Review-only M0 criterion for GO_TO_DESIGN | Required evidence | Current status |
|---|---|---|
| Business case | Measured reason for considering Rust, comparison with staying/improving PHP, cost/skills/operational tradeoffs and explicit beta-risk decision | NOT_RUN |
| Source baseline | Exact PHP/Laravel/Composer revision and dirty-state record; actual route/auth/policy; schema, MySQL product/version and PHP ledger; known baseline failures | NOT_RUN |
| Bounded capability | Route, response, actor/tenant rules and dependencies are identifiable; scope excludes writes, engine conversion and unrelated redesign | NOT_RUN |
| Candidate support | Current source-version and target release docs have been checked for the exact MySQL product/version and driver; remaining unknowns are explicit and no unsupported dependency is hidden | NOT_RUN |
| Owner decision | Owner chooses `GO_TO_DESIGN`, `DEFER`, `NO_GO` or `STAY_PHP` for the next named phase only | NOT_GRANTED |

A later, explicitly approved **A2 implementation pilot candidate** would need its own disposable synthetic same-engine test plan. Before starting that pilot, name the PHP service owner, Rust slice owner, schema authority, identity authority, test-target provisioner, ingress operator and rollback operator; keep ingress and application ownership distinct. The pilot's execution acceptance would require all of the following, but none is evidence for M0 and none was run here.

| Conditional isolated synthetic-slice acceptance | Required evidence before declaring that slice accepted | Current status |
|---|---|---|
| Authentication and tenant isolation | Synthetic success, expired/revoked/insufficient-ability and cross-account denial; proven token boundary; no secret values | NOT_RUN |
| Data and response semantics | Decimal, null, date/time, soft-delete, stable-order, relationship, status and error-envelope comparisons | NOT_RUN |
| Read-only guarantee | Scoped grants and side-effect tracing show no DML, DDL, cache mutation, job dispatch, email or third-party call | NOT_RUN |
| Schema and readiness | Active-connection identity assertion, expected MySQL catalog/ledger state, schema-readiness contract and PHP as the only schema authority | NOT_RUN |
| Test isolation | Separate same-version MySQL targets; wrong-target refusal before boot/mutation; two parallel runs; success/failure cleanup confined to exact owned databases | NOT_RUN |
| Limited recovery proof | No data/schema write in the slice; tested return to PHP inside the isolated pilot; named route and rollback operators; thresholds and stop conditions | NOT_RUN |
| Approval | Explicit A2 approval for this slice, workspace, synthetic fixtures and checks; no production or existing-data access | NOT_GRANTED |

**No-go or defer** if the business case is absent, the route cannot be bounded, the exact MySQL/driver/version candidate is unsupported or unknown, token or tenant behavior has no safe design, any write or external effect is discovered, or target identity and isolation cannot be demonstrated. **Staying on PHP is an acceptable outcome**, not a failed assessment. A successful synthetic slice would not establish production readiness or authorize data movement or cutover.

## Rollback prerequisites for this read-only slice

The low-change rollback proposal depends on proving that Rust made no database writes, schema changes, token/session changes, queue work, cache mutations or external calls. Before any later authorized route switch, retain the exact PHP artifact and route, verify it can still serve the same contract, record how ingress returns the route to PHP, set owner-approved monitoring and stop thresholds, and rehearse the switch on disposable synthetic data. If any side effect or incompatible dependency is found, the simple route-back is invalid; resolve it with an approved recovery design first.

This assessment does not authorize a live routing switch, production read access, real-data export, schema migration, implementation, deployment or retirement. A production cutover and any later retirement require their own approvals, acceptance evidence, owner and recovery plan under the [cutover guidance](migration-cutover.md).

## Example evidence ledger

No evidence was collected. The entries below make that explicit rather than implying that the hypothetical contract passed.

| Evidence item | Status | Notes |
|---|---|---|
| PHP route and authorization inspected | NOT_RUN | Hypothetical only |
| MySQL source identity and catalog inspected | NOT_RUN | No connection made |
| Rust driver/version support checked | NOT_RUN | No target release selected |
| Differential response/data checks | NOT_RUN | No application or fixture executed |
| Parallel isolation and owned cleanup | NOT_RUN | No database or service provisioned |
| Auth, tenant denial and read-only proof | NOT_RUN | No tests executed |
| Cutover rehearsal or rollback | NOT_RUN | No routing or runtime change made |
| Data movement or retirement | NOT_AUTHORIZED | Separate approvals required |

For a real M0, use the [assessment template](../templates/migration-assessment.md), [compatibility matrix template](../templates/migration-compatibility-matrix.md), [ownership register](../templates/migration-ownership.md) and [evidence template](../templates/migration-evidence.md). Do not copy this synthetic example into a real project's evidence as an observed fact.
