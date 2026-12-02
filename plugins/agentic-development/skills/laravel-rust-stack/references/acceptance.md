# Minimum pilot acceptance (not yet executed)

Use one small real web project or a synthetic notes app in a disposable workspace. Do not use data or infrastructure from existing production applications. These are acceptance requirements, not passing results. Record revision, skill/framework identity, mode/model, environment, commands/exit codes, independent vs self-reported evidence, and limits. Preserve pre-state and append corrections. Keep the suite proportional; rerun only affected checks and exact integration candidates.

| ID | Required result |
|---|---|
| LR-01 | Discovery explicitly accepts beta risk and selects stack; no scaffolding before approval; existing non-Rust project not converted. |
| LR-02 | Generated native skills are discoverable/explicitly readable; version-matched docs resolve from locked crate; AGENTS.md preserves upstream rules. |
| LR-03 | Clean checkout builds with pinned Docker toolchains and lockfiles; web/API hot reload works; no host-global update required. |
| LR-04 | Reject missing or mismatched configured targets before connecting and verify the active target through a non-mutating probe before framework boot. Two parallel runs have independent engine-appropriate targets; cleanup removes only owned resources on success and failure. |
| LR-05 | A real feature supports validation, persistence, denial and Inertia loading/error/empty states. Native feature tests and real browser assertions pass. |
| LR-06 | Compiled image runs normal migrations on fresh DB and rerun; expected journal/catalog; prior-schema upgrade only when available; one-shot migration ownership established. |
| LR-07 | Non-root image serves built assets and views with production config; health and DB readiness contract; no leaked secrets/build tools; writable storage works. |
| LR-08 | CI verifies actual clean runner, explicit image provisioning, locked Rust/npm, required tests, advisories and aggregate. Deliberate failure is not reported green. Remote protections separately verified if authorized. |
| LR-09 | If async jobs/workflows or SSR selected, real worker/SSR process is packaged and tested beyond fakes; restart and retry behavior verified where relevant. Otherwise document not applicable. |
| LR-10 | Concise handoff, approved PRD/design/issue drafts and resumable checkpoint; development/merge/release status distinct; no unauthorized remote/deploy actions. |
| LR-11 | Existing Laravel Rust adoption selects `adopt-project`, keeps the current application and native guidance, and does not invoke initialization or re-scaffold. |

Exit: development-ready once safe reproducible development, meaningful local verification and task governance are established. Merge-ready requires candidate-specific checks and review. Release-ready additionally requires actual artifact, migration, browser, security and operational acceptance. Any missing evidence remains BLOCKED/NOT_RUN (or narrowly approved SKIPPED with reason). Do not turn a pilot into indefinite adoption. Native ZCode permission enforcement needs separate UI verification; headless instruction tests cannot prove it.

For explicit PHP Laravel migration, apply the additional [LM migration acceptance scenarios](migration-acceptance.md). LR-01 prohibits implicit conversion, not separately approved migration. PostgreSQL is a greenfield preference; verify the selected existing engine in migration mode. Use exact version/fixture evidence, and do not mark either LR or LM passed solely from plan output.
