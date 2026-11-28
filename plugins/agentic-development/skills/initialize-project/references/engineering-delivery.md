# Engineering, Docker, CI/CD and supply-chain contract

Read before Gate 2 and implementation. These are required outcomes, not fixed library code. Check current official docs and actual package metadata. Select supported stable toolchain; document compatibility checks and constraints (including Node if any tools require it), commit lockfile, use frozen install; deliberate updates via reviewed PRs. No hardcoded release candidates or speculative dependencies. The examples below describe the recommended Bun/Elysia/Vite/React/PostgreSQL stack, not additional mandatory technologies. First read `stack-selection.md` and the approved project engineering contract. For alternate stacks, use native equivalents for runtime, framework, data store, commands, static checks and test tools. Never install an unselected tool merely to match an example. Apply the same safety and evidence outcomes. Only omit truly inapplicable checks by explicit approved applicability decision, not because a prerequisite is missing.

## Architecture and code quality

Recommended default for the Elysia stack (adapt for selected stack): server app factory (no listener/import side effects), runtime entry, env validation, database client and feature modules; React app/features/shared UI; browser-safe shared contracts. Strict TypeScript (including explicit browser/server config and `noUncheckedIndexedAccess` where suitable), lint/format and import boundary checks; narrowly allow type-only API entry for Eden if verified. Use runtime request/response schemas, consistent sanitized errors/request IDs, structured redacted logs, body/time limits appropriate to use, graceful shutdown. API routes return correct status/JSON, not fallback SPA HTML. Use same-origin browser `/api` through dev proxy and prod routing, no secrets in VITE_*; address cookie/CSRF/origin policy if using auth. Use maintained identity solution if needed, resource-level authorization and negative access tests, not UI-only roles. No feature infrastructure (Redis/queues/services/i18n etc.) absent requirement. Frontend accessibility, loading/error/empty states and UI conventions; keep server state distinct from local state. Avoid blanket anys/ignores and hidden test failures.

## Docker is the reference execution environment

Required: versioned Dockerfile, Compose dev, distinct isolated verification Compose/profile/project, `.dockerignore`, `.gitignore`, safe `.env.example`, production build and smoke. A clean host should need Git, Docker/Compose and documented shell/platform prerequisites, not a specific installed application runtime or database. Optional native commands are convenience only. Document service names, ports, architecture and prerequisites with exact commands from actual implementation.

- Dev: hot reload with documented bind mount/volume strategy, Compose networking (`api` service DNS rather than `localhost` inside web container), host ingress bound locally unless explicit need, persistent dev DB storage; database not publicly exposed. Readiness checks/timeouts and retry strategy; start/stop logs and clean setup. Avoid root-owned host files where practical. Do not mount Docker socket in app containers, run privileged containers or alter host networking without approval. Docker daemon access can be host-equivalent; isolate the coding environment independently.
- Tests: distinct Compose project/run identity, isolated networks, fresh disposable DB/volumes, unique ports or internal networking, synthetic fixtures; test target explicit, no fallback to dev/production URL. Cleanup only owned resources; no global prune/down -v against dev. Unit checks must not require DB. Control concurrent runs and migration races.
- Production: multi-stage build, reviewed base images and digest pinning with planned updates, minimal non-root runtime, no dev tools/test fixtures/secrets in image, deterministic SPA/API packaging, bounded readiness/liveness checks and graceful shutdown. Use build secret mechanisms only if needed; not ARG/ENV for credentials. Separate one-shot migration process and runtime credentials. Don't require container DB in production when managed DB better meets requirements. Deployment plan describes resource limits, ingress/TLS, private networks, secrets, storage, backup and recovery. Do not claim health check restarts a container automatically; verify actual platform semantics.

Example host command contract for the recommended stack (illustrative names; generate actual working scripts for the approved stack):

```
docker compose up --build
docker compose down               # no persistent volume deletion
docker compose logs -f
docker compose run --rm app bun run check
./scripts/verify.sh               # isolated full verification and scoped cleanup
```

For the recommended stack, inside reference container: `bun run setup`, `dev`, `check`, `test:integration`, `test:e2e`, `build`, `verify`, `db:generate`, `db:migrate`; add internal scripts only as needed. Define setup precisely: env checks, safe install/build, approved migrations/seed; never silently reset DB. Avoid nested Docker access by app container; host CI/orchestrator invokes Compose/build. The top-level verify entry should actually exercise all mandatory checks in the reference environment; document differences with quick checks. Use exit propagation and resource cleanup that doesn't mask original failures.

## Persistence and migrations (PostgreSQL default)

Where persistent data is required, use the approved real data store and native migration mechanism. The following details apply to PostgreSQL; preserve equivalent controls for other databases. Use real DB, role separation (runtime no schema owner/superuser; migration authorized DDL; test admin only isolated cluster), reviewed SQL + migration metadata and same history-aware migration command in dev/test/release. No schema push on shared/release environments. Protect destructive commands using explicit environment/ownership/target validation plus actual privileges, not suffix alone. Prefer no generic reset script. Assert constraints, transactions, concurrency and ownership as needed. Test clean install, migration rerun and future prior-version/data upgrade when prior release exists. Avoid migration-at-boot races. Plan forward repair/backward compatibility; image rollback does not recover deleted data. Test backup restoration before shipping data-bearing production systems.

## Test and CI gates

Independent unit, integration, applicable migration, browser (Playwright recommended), production-image smoke suites; explicit discovery patterns and no global DB preload on unit tests. Real API + approved data store integration where applicable (read/write/validation/constraint/failure) with safe fixtures; exercise frontend with real API/DB when real feature available, and production image itself. Test-only fixture routes must not ship. Foundation can validate packaged static/UI, health and actual API/data path where applicable; do not invent product acceptance tests before feature exists. Add first real vertical slice end-to-end test at its task. Test zero collected and missing prerequisites; failures, cancellations, unexpected skips cannot report success. Report retries/flakes; no silent suppression.

Required PR checks (can be parallel jobs, same scripts as local; adapt tool names and approve applicability explicitly before creating the job graph):

| Check | Evidence |
|---|---|
| Static + unit | Frozen install, formatting/lint/strict typechecks/import boundaries and named suites |
| Integration + migration | Disposable approved database if applicable, actual migration path, persistence, error cases, constraints |
| Browser | Matching browser runner dependencies; critical paths, accessible error states, sanitized traces |
| Image | Build production image and run smoke against real dependencies |
| Security | Secret scan, dependency scan, relevant static security analysis and image scan; policy and reviewed exceptions |
| ci-required | Always-run aggregate demands success of each mandatory job |

For GitHub Actions (or approved equivalent controls on another CI provider): trigger required workflow on PRs targeting main and relevant main pushes (and `merge_group` if merge queue enabled). Avoid required workflow path filters; optional expensive checks can be conditional only outside mandatory gate. Use unique stable job names. Use explicit minimal token permissions and verified workflow dependency lock mechanism if supported, otherwise full-length verified action commit SHAs. No untrusted code in privileged `pull_request_target`; no PR production secrets; avoid untrusted jobs on persistent privileged runners. Validate workflow syntax against current GitHub semantics. Define timeouts and concurrency; ensure cancelled runs are not green. No hidden continue-on-error, empty suites or unconditional pass. Include actual artifact links tied to run/SHA.

Illustrative aggregate excerpt (not an entire workflow; job IDs must match actual mandatory jobs):

```yaml
jobs:
  # other mandatory jobs omitted intentionally
  ci-required:
    name: ci-required
    if: ${{ always() }}
    needs: [static, integration, browser, image, security]
    runs-on: ubuntu-latest
    permissions: {}
    steps:
      - name: Require every mandatory job to succeed
        env:
          STATIC: ${{ needs.static.result }}
          INTEGRATION: ${{ needs.integration.result }}
          BROWSER: ${{ needs.browser.result }}
          IMAGE: ${{ needs.image.result }}
          SECURITY: ${{ needs.security.result }}
        shell: bash
        run: |
          set -euo pipefail
          for result in "$STATIC" "$INTEGRATION" "$BROWSER" "$IMAGE" "$SECURITY"; do
            if [ "$result" != success ]; then
              printf 'Mandatory job did not succeed: %s\n' "$result" >&2
              exit 1
            fi
          done
```

In this excerpt integration includes migrations. List every real mandatory job in `needs` and test aggregate behavior for skipped/failed/cancelled jobs. An aggregate cannot rescue a workflow that never starts; verify triggers, required check name/source, candidate SHA and actual ruleset. A workflow that deliberately lies about individual steps still needs code-owner controls. Remote protection separate from local CI config. See GitHub workflow reference.

## Dependency and security lifecycle

Use reviewed dependency updates via supported Dependabot/Renovate (verify lockfile/ecosystem support), actions and base image updates, secret scanning (e.g. Gitleaks), dependency/image scanning (e.g. Trivy), code security analysis appropriate to stack (CodeQL/Semgrep or alternative; verify availability). Pin tools/inputs where practical; track scan database freshness and tool failure. Establish an approved policy for blocking vulnerabilities (severity, exploitability, reachability, fix availability); never silently ignore findings or scanner failure. Exceptions specify finding, rationale, mitigation, approver, expiration/review date. Scan artifacts for secrets/PII, use retention/access limits; do not send code/customer data to unapproved external scanners. Re-scan on schedule and after vulnerability updates as relevant. Review third-party sources/license and runtime dependencies. No mandatory tool proliferation; choose one suitable tool per need.

## CD and release policy

Design now; enable active release/deploy only with owner approval and real target. Keep PR workflows free of publish/deploy rights. On authorized release, build from accepted revision with frozen inputs, run image checks, generate SBOM and supported build provenance/attestations, publish immutable digest to approved registry (e.g. GHCR). Record digest, source SHA, test/scan run, release version. Stage and promote **the same digest** to production; never rebuild on prod host. Approval, environment isolation, short-lived/OIDC credentials where available, deployment serialization/concurrency, separate migration identity, controlled backup/migration, verify actual deployed digest, smoke/readiness and monitoring. Rollback plan must account for DB compatibility and recovery. Re-scan artifacts if vulnerability info changes. No active placeholder deployment workflow, fake credentials, or invented hosting setup. Before first prod release verify backup/restore, alerting/runbook, data/security and owner acceptance. For no staging, explicitly approve risk and alternative validation; no claims of staged verification.
