# Changelog

Notable changes to the Agentic Development Kit. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

Version 4.2.0 was the first version distributed, through the marketplace only. Earlier versions were internal and were never distributed. Version 4.3.0 is an unreleased candidate that adds the generated Laravel Rust profile.

## [Unreleased]

## [4.3.0] - unreleased candidate

Adds an optional, experimental `laravel-rust-stack` profile, imported byte for byte from a pinned standalone commit. Elysia remains the recommended default; nothing selects Laravel Rust implicitly.

### Added

- `laravel-rust-stack` as a third, opt-in plugin skill, generated from `ther12k/laravel-rust-agentic-development` at `7f4d048633fa1eb4eda47eaa02d9c5b504f23590` (`skills/laravel-rust-stack/`) and never edited in this repository.
- `vendor/laravel-rust-stack.lock.json`, a deterministic provenance lock naming the repository, full commit, source and destination paths, Kit version, and every vendored path with its byte length and SHA-256, including the distributed license.
- `plugins/agentic-development/LARAVEL-RUST-LICENSE`, carrying the MIT license and copyright attribution of the pinned standalone source.
- `scripts/import_laravel_rust.py`, which regenerates the copy from the pin's Git objects, verifies it offline against the lock, and separately authenticates it against the pinned upstream objects. Generation and lock output refuse symlinked ancestors and destinations outside the intended Kit roots before deleting or writing anything, and the authenticity check requires the complete actual inventory to match the approved one, so an extra, missing or coordinated file fails.
- A short opt-in profile section in both lifecycle skills: no implicit selection, current stack preserved, no re-scaffolding for existing Laravel Rust, ordinary PHP adoption staying PHP, and a separately approved read-only migration assessment whose recommendation is not implementation or cutover approval.

### Changed

- The static validator registers the third skill without relaxing the checks on `initialize-project` or `adopt-project`, and now verifies the generated copy against its lock, the distributed license against the repository license, and the README against the pinned commit.
- CI also runs the upstream authenticity check, bounded to two minutes and failing closed when the pin is unavailable, together with new regressions for tampering and unsafe paths.
- Version metadata in the catalog and manifest moves to `4.3.0`.

### Notes

- Package validation and regeneration prove packaging integrity only. No installed invocation, framework execution or migration compatibility is claimed, and the existing acceptance scenarios for the profile remain NOT_RUN.

## [4.2.1] - unreleased candidate

Unreleased until it is integrated. Corrects `adopt-project` behavior and evidence rules found when 4.2.0 was exercised in headless skill runs. Those runs loaded the skill outside the ZCode interface; the `$` picker and the permission modes are still untested.

### Fixed

- `adopt-project` ends its workflow on a new, empty project: the reply recommends `initialize-project` and asks nothing, neither about adoption nor about the new project (AD-09, whose conditions now say so explicitly).

### Changed

- `adopt-project` labels every finding as a reproduced failure, a suspected defect, an observed source fact, a decision for the owner or missing information, and keeps that label in the plan and in issues (AD-16).
- Both skills carry the same short "Investigation and evidence limits" section in `SKILL.md`: bounded investigation, privacy boundaries, a two-attempt retry limit, stopping conditions, and immutable pre-run evidence with named evidence classes. Until now these rules existed only for work on this repository (#5).
- `adopt-project` requires a baseline proposal to run writing checks in a disposable copy, use run-unique resource names and ephemeral or reserved ports, and declare every side effect and teardown before approval (AD-17).

### Added

- Acceptance scenarios AD-16 and AD-17.
- Results in `ACCEPTANCE.md` for the scenarios that were run headlessly; the rest are still NOT_RUN.

## [4.2.0] - distributed through the marketplace, no tagged release

First version distributed, through the marketplace only: there is no Git tag and no GitHub Release for it. Experimental. Its runtime evidence comes from headless skill runs on synthetic projects, recorded in `ACCEPTANCE.md`; nothing has been tested through the ZCode interface or its permission modes.

### Added

- `initialize-project` skill for a fresh web project: interactive discovery, PRD, architecture, GitHub workflow, and a Docker-first engineering foundation built for the approved stack.
- `adopt-project` skill for an existing web application: a read-only inventory, an as-is baseline, a gap register and a roadmap of small, approved adoption slices. It keeps the current stack and sends empty projects to `initialize-project`.
- Static package validator with mutation tests, a CI workflow, issue and pull request templates, and a release checklist.
- Behavioral acceptance scenarios in `ACCEPTANCE.md`.
- Security policy, community governance files and an issue chooser.
- MIT license.

### Changed

- The recommended Elysia stack is an explicit discovery choice in `initialize-project`. A custom or delegated stack decision is supported without maintaining separate profiles.
- An approved stack and engineering contract, with native-equivalent adaptation rules across documentation, commands, Docker, tests and CI.

### Unchanged from 4.0.0

- Docker remains mandatory, together with issue and pull request standards, approval gates and evidence requirements.

## 4.1.0 — internal release candidate, not published

- Packaged the `initialize-project` skill and its 21 files in a ZCode marketplace, with static package validation, installation instructions, a release checklist and the MIT license.
- This tree is the first commit on `main`. It has no release of its own.

## 4.0.0 — internal release candidate, not published

- Packaged the V4 initialization skill and its 21 files in a ZCode marketplace.
- Added static package validation, public installation instructions, a release checklist and a proposed license template.

[unreleased]: https://github.com/ther12k/agentic-development-kit/compare/v4.3.0...HEAD
[4.3.0]: https://github.com/ther12k/agentic-development-kit/releases/tag/v4.3.0
[4.2.1]: https://github.com/ther12k/agentic-development-kit/releases/tag/v4.2.1
[4.2.0]: https://github.com/ther12k/agentic-development-kit/commit/42d2af36b3218dd71996bb477c275d21b8abdd1d "The 4.2.0 marketplace entry on main; there is no tag"
