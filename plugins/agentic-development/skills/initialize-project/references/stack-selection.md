# Opinionated stack selection and adaptation

Use during discovery, technical design, Gate 2 and acceptance. One methodology, one recommended web stack, no maintained library-version profiles or executable scaffold. The default is a recommendation only. Docker-first development, isolated verification, production packaging, honest evidence and controlled changes are non-negotiable. Do not assume every web product needs a separate API, SQL database, authentication or SPA. Where an outcome is genuinely inapplicable, document why and obtain owner approval before excluding its check.

## Ask early, once

In the first discovery group (unless the user already supplied the answer), ask:

> Our recommended web stack is Bun + Elysia + Vite + React + TypeScript + PostgreSQL, with Docker. Would you prefer (A) use that stack, (B) keep part of it and customize the rest, (C) use your own stack, or (D) recommend a suitable stack after we clarify the product? Docker remains standard in every case.

If A, treat this as approval of the broad preference, not of package versions, auth, tenancy, dependencies, infrastructure or spending. If B or C, collect the intended substitutions, existing skills/constraints and reasons; ask only about ambiguities that matter. If D, complete enough product discovery to compare 2–3 plausible options with the default, costs, deployment constraints, security, maintainability, compatibility and team experience. Propose one and ask for a decision. If user explicitly delegates, record the bounded delegation and chosen rationale, then seek approval of the complete engineering contract at Gate 2. No answer means OPEN, not A. Do not install or scaffold while choice is unresolved.

## Recommended defaults (not pins)

| Concern | Default recommendation | When to revisit |
|---|---|---|
| Runtime/package manager | Bun | Runtime/platform incompatibility, required tooling |
| Backend | Elysia | Framework constraints, ecosystem, existing expertise |
| Web | Vite + React + TypeScript | SEO, SSR/SSG, framework or UI requirements |
| Persistence | PostgreSQL + Drizzle | Product has no persistent data, another store needed, existing DB |
| API contracts | Runtime schemas + Eden or generated OpenAPI client | API consumers, inference/compatibility, protocol |
| Server state | TanStack Query | Selected framework has sufficient built-in data APIs |
| UI | Tailwind + shadcn/ui | Approved design system or frontend framework |
| Quality | Strict TS, ESLint/Prettier | Language-appropriate strict/static/format tools |
| Tests | Bun test, real PostgreSQL integration, Playwright | Language/framework-specific test runner, browser needs |
| Architecture | Modular monolith, one app image initially | Independent scaling, deployment, runtime or security boundaries |
| Work management | GitHub Issues, optional Projects, task branches/PRs | Existing approved canonical tracker |
| CI/release | GitHub Actions, approved container registry (GHCR suggested) | Repository provider, organization policy, deployment target |
| Containers | Docker/Compose for dev, test and production packaging | Mandatory; adapt topology, no host runtime dependency by default |

Check current official documentation and package metadata for selected runtime, frameworks, driver, ORM, client, build and testing tools. Prefer maintained stable versions and compatible combinations. No version assumptions from the skill. Verify actual execution only after authorized installs and disposable environment access. Do not imply a researched version matrix is already proven. Lock approved versions using appropriate native lockfiles and immutable build inputs; no unrelated upgrades.

## Project engineering contract (required design output)

Record the decision ID, status, approval/delegation evidence and tradeoffs in the decision log. Put the following actual contract in system-design.md or an explicitly linked engineering document; use the existing template. It is the source of truth for AGENTS.md, README, commands, test and CI setup.

| Concern | Approved choice / version constraint | Reason and official source | Verification / evidence |
|---|---|---|---|
| Runtime(s), package manager, lock/install command | | | NOT_RUN |
| Frontend/rendering, backend, API/validation | | | NOT_RUN |
| Persistence, driver, migration and least-privilege strategy (if applicable) | | | NOT_RUN |
| Module/package layout and import boundaries | | | NOT_RUN |
| UI, accessibility, security and auth approach | | | NOT_RUN |
| Static checks, unit/integration/browser/package suites and explicit discovery | | | NOT_RUN |
| Docker services, build artifacts, setup/check/verify commands | | | NOT_RUN |
| CI provider, mandatory jobs, required merge check and owner controls | | | NOT_RUN |
| Dependency updates, scanners, registry, release plan | | | NOT_RUN |

Record the exact approved applicability of DB/migration/API checks and language-specific controls; keep relevant safety, runtime and browser checks. A no-database app does not need to install PostgreSQL merely to pass CI. Do not omit real persistence tests for a data-bearing app. Distinguish genuinely not applicable checks from missing prerequisites or unfinished work. An applicable required job cannot be skipped for convenience. Do not change the gate silently.

## Alternate stack adaptation

Translate all default examples into native equivalents. Use the chosen framework's actual layout, dependency locks, frozen/immutable install mechanism, validated configuration, language static-analysis, tests, native migration approach and Docker commands. Do not add Bun, Vite, Drizzle, Eden, React or PostgreSQL if they are not part of the approved design. Preserve the outcomes in engineering-delivery.md: clean setup, isolated resources, enforced boundaries, runtime validation, deterministic tests, secure CI, production image smoke, dependency and secret scanning, required merge gate and authorized release. If GitHub is not selected, map issue/PR/review/required-check semantics to the approved equivalent and record differences; GitHub templates need not be copied to unrelated platforms.

Cross-check PRD, architecture/diagrams, version matrix, actual dependencies, README, AGENTS.md, Compose/Dockerfile, CI job graph and test evidence against this contract before Gate 3. If a selected combination proves incompatible, stop and propose a minimal revision for approval; do not silently swap core technology. Store decisions in the project so other agents use the approved stack instead of rerunning discovery.

## Illustrative behavior (not product facts)

- User: “Use our Elysia stack.” Agent: acknowledge preference; clarify product decisions and verify versions later; no repeat stack survey.
- User: “Use Laravel and PostgreSQL.” Agent: use approved PHP/Laravel conventions and native test/install/migration commands; no Bun/Elysia requirements, same Docker and governance outcomes.
- User: “I don't know, choose for me.” Agent: ask enough product questions, recommend with tradeoffs, record bounded delegation if granted, obtain Gate 2 approval.
- User skips stack question. Agent: continue nondependent discovery, keep stack OPEN; no scaffolding or assumed consent.
