# Expected outputs and illustrative examples

Everything in the examples below is fictional. Do not copy example IDs, issue numbers, SHAs, actors or outcomes into the actual project as facts. The expected file layout is a reference, not an obligation to create empty files. Combine small docs and adapt to requirements. No fixed application scaffold or executable CI workflow is supplied.

## Expected repository after foundation (recommended Elysia stack)

For another approved stack, replace the framework-specific directories, lockfile, migration tooling, package metadata and test/CI commands with its native equivalents. The documentation, Docker, governance and evidence outcomes remain; do not create unused framework directories.

```text
project/
├── AGENTS.md                  # actual commands, scope and rules
├── README.md                  # clean setup, dev, test, troubleshooting
├── CONTRIBUTING.md            # short workflow entry or link to workflow.md
├── SECURITY.md                # only if real private reporting path confirmed
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── feature.yml
│   │   ├── bug.yml
│   │   └── engineering.yml
│   ├── pull_request_template.md
│   ├── workflows/ci.yml
│   ├── dependabot.yml         # or approved alternative
│   ├── labels.json            # desired taxonomy, not auto-applied
│   └── CODEOWNERS             # only verified accounts/teams if applicable
├── docs/
│   ├── product/PRD.md
│   ├── product/ui-ux.md
│   ├── decisions.md
│   ├── architecture/system-design.md   # context, logical, ERD, sequences
│   ├── architecture/deployment.md     # dev/test/proposed production
│   ├── engineering/workflow.md        # durable issue, PR, merge contract
│   ├── engineering/testing.md        # test commands and suite boundaries
│   ├── engineering/security.md       # actual trust boundaries, policy
│   ├── engineering/foundation-report.md
│   ├── adr/                          # consequential decisions only
│   └── roadmap.md                    # milestone outcomes, not task status
├── .zcode/                    # only necessary project-specific configuration
├── src/server/
├── src/web/
├── src/shared/
├── tests/{unit,integration,migrations,e2e,fixtures}/
├── scripts/
├── drizzle/
├── Dockerfile
├── compose.yaml
├── compose.test.yaml          # or equivalent isolated verification approach
├── .dockerignore
├── .gitignore
├── .env.example
├── package.json
├── bun.lock                   # actual supported lockfile
└── ...actual tool configuration files
```

Release/deployment workflow files, registry, runbook and staging/production protection depend on confirmed infrastructure; design now, activate only when ready and authorized. Avoid empty `deploy.yml` or fabricated CODEOWNERS. Preserve actual version matrix in architecture docs. Store large sanitized test artifacts in approved CI storage, not every screenshot in Git.

## Example requirement and decision

Fictional inventory system, for format reference only:

- REQ-012: An authorized stock clerk records a receipt for their organization.
- AC-012-1: Given an authorized clerk and valid receipt, the API persists it and the list displays it.
- AC-012-2: Invalid quantity is rejected without creating a record.
- AC-012-3: A clerk from another organization cannot read or modify that receipt.
- DEC-003: Tenant ownership enforced on the server and in relevant data constraints. Status RECOMMENDED until owner confirms. Alternatives: single-tenant app or separate databases. Impact: schema/access/API tests.

## Example diagrams (Mermaid source; adapt, validate in actual project)

### System context

```mermaid
flowchart LR
  Clerk[Stock clerk] --> App[Inventory application]
  Admin[Organization administrator] --> App
  App --> IdP[External identity provider if approved]
```

### Application architecture

```mermaid
flowchart LR
  Web[React browser] -->|HTTPS /api| API[Elysia API]
  API --> Auth[Authorization boundary]
  Auth --> Receipt[Receipt module]
  Receipt --> DB[(PostgreSQL)]
```

### ERD

```mermaid
erDiagram
  ORGANIZATION ||--o{ MEMBERSHIP : has
  USER ||--o{ MEMBERSHIP : joins
  ORGANIZATION ||--o{ RECEIPT : owns
  USER ||--o{ RECEIPT : creates
  ORGANIZATION {
    uuid id PK
  }
  USER {
    uuid id PK
  }
  MEMBERSHIP {
    uuid org_id PK, FK
    uuid user_id PK, FK
    string role
  }
  RECEIPT {
    uuid id PK
    uuid org_id FK
    uuid created_by FK
    int quantity
  }
```

This ERD alone does not enforce organization membership of the creator, allowed role, or positive quantity. Actual design must specify corresponding authorization, constraints/transactions and tests.

### Sequence: successful and failed receipt creation

```mermaid
sequenceDiagram
  actor Clerk
  participant UI as React UI
  participant API as Elysia API
  participant DB as PostgreSQL
  Clerk->>UI: Submit receipt
  UI->>API: POST /api/receipts
  API->>API: Validate input and authorize actor
  alt Invalid input or unauthorized
    API-->>UI: Sanitized 4xx response
    UI-->>Clerk: Explain failure and recovery
  else Valid and authorized
    API->>DB: Insert within required transaction
    alt Constraint or transaction failure
      DB-->>API: Failure
      API-->>UI: Appropriate error response
    else Commit succeeds
      DB-->>API: Persisted receipt
      API-->>UI: 201 + receipt
      UI-->>Clerk: Show persisted result
    end
  end
```

### Deployment: proposed production topology

```mermaid
flowchart TB
  Browser[Browser] -->|HTTPS| Ingress[TLS ingress]
  subgraph Private[Proposed private application environment]
    Ingress --> App[App image by immutable digest]
    App -->|Restricted runtime identity| PG[(PostgreSQL persistent storage)]
    Migration[One-shot authorized migration] -->|Migration identity| PG
    Secret[Approved secret store] --> App
    Secret --> Migration
    PG --> Backup[Protected backups]
  end
  Registry[Approved image registry] -->|Promote tested digest| App
```

Also generate development and isolated CI deployment diagrams; show actual container service names, ports, test-run network/volume boundaries, and CI artifact flow. Above is proposed topology, not proof of TLS, secret management, managed backups or deployed resources.

## Example GitHub issue (fictional)

Title: `Record an inventory receipt`

Labels: `type:feature`, `priority:p1`, `risk:high`, `area:api`, `area:db` (sample triage only). Project status: Ready if approved. No status labels when Projects is canonical.

- Requirement: REQ-012; AC-012-1/2/3.
- Outcome: Stock clerk sees a newly persisted receipt after valid entry.
- Scope: migration, API, form and list update, authorization.
- Non-goals: editing receipt, import, reporting.
- Acceptance: AC-012-1/2/3 above; errors visible and accessible.
- Dependencies: approved membership policy and authentication.
- Verification: real PG persistence and invalid input, cross-organization negative test, browser flow, actual image smoke.
- Risk: high due to tenant authorization; explicit review needed.

## Example PR (fictional; no real run exists)

Title: `feat: record inventory receipts`

`Closes #24` only if that fictional issue is fully delivered; `Refs #24` for partial work.

| Acceptance | Evidence expected | Example status |
|---|---|---|
| AC-012-1 | Integration test and Playwright scenario with real DB | NOT_RUN |
| AC-012-2 | Integration assertion on response and DB state | NOT_RUN |
| AC-012-3 | Negative authorization and no mutation assertion | NOT_RUN |

Head SHA: not supplied. CI run: not supplied. Migration: reviewed additive change proposed; no run yet. Security: resource authorization required. UI evidence: not collected. Reviewer: not run. This example is deliberately **not ready to merge**. Real PR must replace these with actual evidence and tested revision.

## Example initialization handoff

Return actual artifact paths, confirmed decisions/version matrix, issue drafts or live links only if created, exact clean setup/verification commands, report table (local, live agent, remote CI, remote protections, release), open risks, owner actions and next approved task. Do not present a generated folder tree as proof of functioning infrastructure. Use template foundation-report.md.
