# Discovery and specification contract

Read during phases 1–2. Use the document templates. Discovery is a dialogue, not an exhaustive survey. Ask related questions in small groups and explain decisions with irreversible or high-cost consequences.

## Interview agenda (adapt to the product)

| Area | Questions and decisions |
|---|---|
| Problem and outcomes | What problem, for whom, why now? Current workflow? Success measures? MVP vs explicit non-goals? |
| Actors and workflows | Who initiates, approves, administers, observes? Primary journey, exception, cancellation, retry? Which business rules are firm? |
| Data and access | Single/multi-tenant? Ownership, cross-tenant users? Roles and resource-level authorization? Sensitive data, retention, export/deletion, audit? |
| UX | Devices, design references, main navigation, accessibility, languages, loading/error/empty states, network reliability? |
| Integrations | Identity provider, API/webhook clients, notification, device, offline/realtime, retry/idempotency and contracts? |
| Operations | Expected load, data growth, hosting/budget, environments, availability/recovery needs, secrets, data residency/compliance? |
| Collaboration | GitHub owner/repo/visibility/plan, Issues vs existing tracker, Projects, contributor/reviewer identities, merge rights, release authority? |

Avoid asking user to choose technical jargon blindly. E.g. if future tenant isolation is needed, explain why shared schema with tenant ownership, schema-per-tenant or database-per-tenant differ; recommend one given the evidence; ask the user to confirm the business boundary and delegate safe implementation choices. Do not assume every project needs auth, tenants, RBAC, queues, i18n, or PostGIS. Never infer that access from a UI means server authorization.

## Stack preference

Read `stack-selection.md`. Ask once during early discovery unless the user has already stated a preference. Separate preference from approved engineering choices and versions; resolve before Gate 2. Use current authoritative sources and record a stack-specific engineering contract.

## Decision log

Use stable `DEC-###` IDs. Each entry has question, alternatives, recommendation, rationale, status (CONFIRMED/RECOMMENDED/OPEN/DEFERRED/DELEGATED), impact, approver/evidence reference, and revisit trigger if applicable. Delegation is explicit and bounded. Do not silently convert recommended decisions into confirmed. Defer non-blocking decisions rather than ask unnecessary questions. Require confirmation for materially changed prior decisions.

## PRD and acceptance

Use `REQ-###` and `AC-###-#` (or a consistent alternative) for requirements and observable acceptance. Include actors, preconditions, happy paths, negative cases and accessibility/data/privacy needs. Include non-functional requirements with approved measurements or marked TBD. Avoid inventing target latency, uptime, user counts or dates. Use Given/When/Then where helpful; do not write unit-test implementation details into the PRD. Keep user outcomes, business rules, and technical decisions distinct.

## Technical design

- Context diagram (actors/external systems/trust boundary), logical application architecture (modules/contracts), ERD (cardinality/keys/constraints/ownership), sequences (primary and risky interactions incl. auth/validation/errors), and deployment diagram for dev, test/CI and proposed production (network, TLS, secrets, storage, migration, external dependencies). Include Mermaid source and actually validate render/syntax; no placeholder production resources presented as provisioned.
- Record API contract strategy, resource authorization, database constraints, transaction boundaries, concurrency, idempotency where relevant, configuration/logging, health, data migrations, deployment and recovery. Explain alternatives and tradeoffs. Use ADRs only for consequential choices (e.g. tenancy or identity model). Keep design as living docs; detailed future features can be deferred.
- UI/UX: screens, user flows, interaction behavior, design tokens, accessible controls, responsive layouts, empty/error/loading states. Wireframe risky workflows and seek feedback; do not treat mockup as proof of functionality.

## Roadmap

Create milestones based on dependencies and value. Each milestone has outcome, requirement IDs, acceptance gate, dependencies and candidate issues. Create only near-term ready work plus clearly identified later epics; avoid hundreds of speculative tickets. The canonical issue tracker carries actual status and assignment, not a duplicated roadmap checklist. A milestone is not a fabricated delivery date. Separate discovery, foundation, first vertical slice, remaining MVP, release readiness.

## Review before Gate 2

Reviewer sees original user-approved requirements and design. Ask: are there contradictions? Missing exception cases? Tenant/security leaks? Unnecessary infrastructure? Unproven technology compatibility? Missing deployment ownership? Are diagrams and constraints consistent? Report severity, evidence, impact and smallest correction. Record owner resolution of material findings. Review is advisory, never an approval on the owner's behalf.
