# Changelog

Notable changes to the Agentic Development Kit. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

Public releases start at 4.1.0. Earlier versions were internal and were never published.

## [Unreleased]

## [4.1.0] - 2026-11-28 (pre-release)

First public release. Static validation and CI are in place. Live ZCode installation and real project initialization have not yet been recorded.

### Added

- ZCode marketplace shipping the `initialize-project` skill with its references and templates.
- Static package validator with mutation tests, a CI workflow, issue and pull request templates, and a release checklist.
- MIT license.

### Changed

- The recommended Elysia stack is an explicit discovery choice. A custom or delegated stack decision is supported without maintaining separate profiles.
- An approved stack and engineering contract, with native-equivalent adaptation rules across documentation, commands, Docker, tests and CI.

### Unchanged from 4.0.0

- Docker remains mandatory, together with issue and pull request standards, approval gates and evidence requirements.

## 4.0.0 — internal release candidate, not published

- Packaged the V4 initialization skill and its 21 files in a ZCode marketplace.
- Added static package validation, public installation instructions, a release checklist and a proposed license template.

[unreleased]: https://github.com/ther12k/agentic-development-kit/compare/v4.1.0...HEAD
[4.1.0]: https://github.com/ther12k/agentic-development-kit/releases/tag/v4.1.0
