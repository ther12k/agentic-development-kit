# Changelog

Notable changes to the Agentic Development Kit. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

Public releases start at 4.2.0. Earlier versions were internal and were never published.

## [Unreleased]

## [4.2.0] - unreleased

First public release. Experimental: it has not been runtime-validated, and every behavioral acceptance scenario is still NOT_RUN. It stays a pre-release until that changes.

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

[unreleased]: https://github.com/ther12k/agentic-development-kit/compare/v4.2.0...HEAD
[4.2.0]: https://github.com/ther12k/agentic-development-kit/releases/tag/v4.2.0
