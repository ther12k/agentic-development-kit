# Laravel Rust stack profile — experimental, design revision 2

Companion to Agentic Development Kit, not a replacement for its lifecycle skills or Laravel's official generated skills. Supports fresh Rust initialization, existing Rust adoption and explicitly requested PHP Laravel→Rust migration. No fixed application scaffold, hooks or executable installers.

## Install

Extract so `~/.zcode/skills/laravel-rust-stack/SKILL.md` exists (or use `<project>/.zcode/skills/laravel-rust-stack/`). Keep all references/templates. Refresh skills and start a new task; verify actual skill identity. Select the lifecycle skill and `$laravel-rust-stack` if multi-selection is supported; otherwise explicitly ask to load both. Use Plan mode and Ask before changes. Verify `.agents/skills` discovery for upstream native guidance. No duplicate local/marketplace skill copies.

## Invocation examples

**Fresh:** Initialize a fresh Docker-first application using initialize-project and laravel-rust-stack. Ask discovery questions and confirm Laravel Rust beta risk before scaffolding.

**Existing Rust:** Adopt this Laravel Rust project using adopt-project and laravel-rust-stack. Preserve current architecture and behavior; start read-only.

**PHP migration assessment:** Only when explicitly requested, assess this existing PHP Laravel project using adopt-project and laravel-rust-stack. Keep ordinary PHP adoption in PHP. Preserve the existing database engine, schema, IDs, routes, auth, UI and integrations by default. Perform only the approved read-only feasibility assessment, compare staying on PHP against staged migration, and stop at the first decision gate. Assessment does not authorize tests, scripts, installers, data movement, implementation, cutover or retirement.

## Migration resources

[Lifecycle](references/migration.md) · [Database identity and isolation](references/migration-database-isolation.md) · [Compatibility](references/migration-compatibility.md) · [Cutover/recovery](references/migration-cutover.md) · [Acceptance](references/migration-acceptance.md) · [Synthetic worked assessment (NOT_RUN)](references/worked-migration-assessment.md)

Templates: [assessment](templates/migration-assessment.md), [matrix](templates/migration-compatibility-matrix.md), [ownership](templates/migration-ownership.md), [slice issue](templates/migration-issue.md), [evidence](templates/migration-evidence.md), [runbook](templates/migration-cutover.md).

## Maintainer handoff

Integrate into the latest kit without changing Elysia defaults or replacing the official Laravel guidance. Verify bundled paths in the installed plugin. Extend static package checks and targeted behavior scenarios. Publication/version, remote writes and merge require owner approval. Do not include private source, data or keys. All new migration scenarios remain NOT_RUN; no compatibility, conversion or production readiness guarantee.
