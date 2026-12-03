# Docker, testing and delivery contract

This is a proposed engineering standard, not an executable workflow. Validate against the selected Laravel Rust version and actual package scripts. Do not replace working upstream conventions unnecessarily.

## Docker-first

For fresh initialization, Docker/Compose is mandatory for reference development, test isolation and production packaging. For adoption, Docker is the target standard; get owner approval for an exception or staged transition. Neither rule selects a database engine.

- Development: Use a Rust+Node toolchain container and only the services the approved stack needs. PostgreSQL is a greenfield preference; retain an existing application's database engine by default. Use native dev commands with explicit bind/HMR config; publish web dev ports to loopback by default and do not publish a database port. Never mount the host Docker socket into application containers. Use an approved persistent workspace; isolate target and node_modules per task or use a controlled cache. Budget Cargo debug/release artifacts, compilation memory, build time and cache ownership. Avoid global pruning and arbitrary timeout inflation.
- Verification: Use a run-specific environment, network and engine-appropriate database target. A server target gets isolated resources and scoped credentials; SQLite gets a run-owned file, not a database service. Do not reuse development or production volumes or inherit secrets or project `.env`. Provision pinned images on a clean runner before any pull-never step. Permit registry egress in dependency/build phases only as needed. Prove isolation, use bounded readiness, and clean up only run-owned resources on success and failure. A worktree or loopback port is not a sandbox.
- Production: multi-stage build with frozen dependencies, Rust release binary and built frontend. Use minimal compatible non-root runtime, needed shared libraries/CA certificates and correct writable storage. Include public/build, resources/views and other assets actually required by the locked framework. Include Node/SSR bundle only if SSR is chosen. Test from a clean image with source/build caches absent. No .env, real APP_KEY, build secrets, test fixtures or compilers in runtime. Use separate migration and runtime identities even when using the same image digest. The binary includes migrations; removing source files cannot disable destructive commands.
- Explicit production bind inside container, private networking, HTTPS ingress, persistent/external storage when needed. Check app debug disabled, stable environment-specific key, secret injection, trusted proxy configuration, sessions and permissions. `/up` is not proof of all schema/DB/worker dependencies; design readiness/release assertions as needed. Restart web and workers together on release; schedule jobs only if used.

## Critical migration and test boundary

The research snapshot notes that the test builder may load `.env`/`DATABASE_URL` and that refresh helpers may create or rebuild databases; transaction-scoped records may not be visible to a separate worker. Inspect the locked implementation before any test boot. First validate an offline allowlist, then use a minimal non-mutating active-identity probe before framework bootstrap, connection pooling, readiness or any mutation. Never use a developer URL as test fallback. Follow the [database identity, isolation and cleanup contract](migration-database-isolation.md).

Keep the topology engine-specific. PostgreSQL, MySQL and MariaDB need separately identified disposable targets, scoped roles and exact product/version evidence; do not conflate MySQL and MariaDB. SQLite uses a unique run-owned file, a read-only identity probe and filesystem/process isolation; it does not require a database service or a SQL role. Differential PHP/Rust tests use independent targets of the same exact engine/product/version and equivalent synthetic state. Verify two parallel runs, wrong-target refusal and cleanup on success and failure. Do not grant broad administrative rights on a shared server. Keep test, runtime and schema-migration identities separate; a read-only slice must not have DML or DDL access.

Prefer normal migrations on a newly provisioned disposable test target; guard destructive refresh/reset/seed operations separately. Production `--force` is an authorized release-only action, never a workaround for an agent confirmation prompt. For the locked release, inspect migration-runner and ledger semantics instead of assuming journal names, hashes, baseline behavior or locking. Serialize the approved migration runner per release, verify fresh/rerun and prior-schema upgrade when a real prior version exists, and record migration file hashes separately if useful. Schema readiness is more than a successful connection check.

## Native commands (examples)
These command examples are not an execution record. First inspect Cargo.toml, package.json, generated CI and installed docs. Run only via approved containers/entrypoints, never against an uncontrolled `.env`.

```bash
cargo fmt --all -- --check
cargo check --locked --all-targets
cargo clippy --locked --all-targets -- -D warnings
npm ci
npm run check
npm run types:check
cargo test --locked
npm run build
cargo build --locked --release
```
Use selected Cargo features/targets rather than uncritically enabling every feature. `cargo fmt` without check mutates files; CI should check only. Strict warnings are a fresh-project policy, not a reason to suppress lint. Verify nonzero required test discovery, explicit suites, no unexpected ignored tests, exit status and bounded cleanup. Test dependencies may require compile-time env/assets: derive ordering from build.rs and generated workflow. `cargo test --locked` must use guarded test environment, not an arbitrary developer invocation. `cargo audit` (RustSec) or an equivalent reviewed scanner plus npm advisory scanning, secret/code scanning where supported and image scan: inspect full resolved graph and build/runtime exposure. Pin scanner versions and CI actions; validate vulnerability exceptions (proposed != approved, expiry, rationale, owner and evidence).

## Test layers
| Layer | Acceptance |
|---|---|
| Fast | Rust unit tests, Rust formatting/type/lint, frontend checks, no DB |
| Feature/integration | Native Laravel tests against the selected engine and version; auth/tenant denial, input rejection and state invariants |
| Migration | Actual runner on the retained engine for migration mode: fresh and rerun on disposable targets, prior-schema upgrade with representative synthetic data and existing ledger where applicable, expected resulting catalog and ledger |
| Browser | Real Inertia routes, CSRF/session/form errors, persisted data, UI states, production assets; no mock-only claim |
| Packaging | Clean runtime image boot, health, asset manifest/URLs, writable storage, executable migration command and no leaked secrets |
| Async (conditional) | Real worker in addition to fakes/sync tests; retry, duplicate and restart behavior; committed DB visibility |

Provide one documented interface, e.g. `./scripts/dev.sh`, `./scripts/check.sh`, `./scripts/verify.sh`; adapt names to project. Do not create duplicate orchestration layers. Full verify includes image and browser checks; where temporarily blocked, report partial local/CI status and retain them as release gates.

## GitHub pipeline
Reuse the canonical issue, label, PR, review and merge templates from the lifecycle skill. Detect unrelated prerequisite commits and stacked PR bases. Discover actual plan, permissions and protections. Verify workflow triggers for task pushes and PR base branches, private checkout permission (`contents: read`), clean-runner image pulls by digest, and exact tested SHA. Least privilege, no untrusted PRs with production credentials, no pull_request_target shortcut. Required aggregate evaluates all mandatory job results and fails on missing/skipped/cancelled/failed jobs. Test a legitimate green candidate and deliberately failing disposable candidate before claiming enforcement; no Restrict updates lockout or direct-push bootstrap shortcut. Separate security scanning from auth tests. Use artifact digest/provenance, SBOM, staged promotion, one-shot migrations and approval for production. Build once, promote the verified artifact. No registry publication or cloud provisioning implicitly authorized.

## PHP migration extension

Keep legacy PHP delivery and rollback artifacts functional while Rust is verified. Use the exact existing database product and version if compatible; PostgreSQL examples above are greenfield defaults, not migration requirements. Treat MySQL and MariaDB separately. SQLite uses isolated per-run files and does not require a database service. Separate schema authority, data ownership, queues, scheduler and identity. Test the existing prior schema and ledger; never fake migration history or replay destructive migrations. Use the [database identity and isolation contract](migration-database-isolation.md), [migration cutover and recovery contract](migration-cutover.md) and [migration acceptance scenarios](migration-acceptance.md).
