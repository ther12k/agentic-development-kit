# Contributing

Issues and pull requests are welcome. This document covers what changes fit the kit, how to validate them, and what a maintainer checks before merging.

## Where to post

| You have a… | Go to |
| --- | --- |
| Reproducible bug | [Issues: Skill bug](https://github.com/ther12k/agentic-development-kit/issues/new?template=bug.md) |
| Feature request | [Issues: Enhancement](https://github.com/ther12k/agentic-development-kit/issues/new?template=enhancement.md) |
| Documentation, CI or maintenance work | [Issues: Engineering task](https://github.com/ther12k/agentic-development-kit/issues/new?template=task.md) |
| Usage question, idea, or something you built | [Discussions](https://github.com/ther12k/agentic-development-kit/discussions) |
| Security concern | [Private reporting](https://github.com/ther12k/agentic-development-kit/security/advisories/new), as described in [SECURITY.md](SECURITY.md) |

Issues are the canonical tracker for actionable development work. Discussions are for conversation. An idea becomes an issue when a maintainer accepts it as actionable, so please do not open both for the same thing.

## What fits

Welcome:

- Corrections to skill text, references and templates that keep the methodology intact.
- New or improved templates that follow the existing conventions.
- Validator, CI and documentation improvements.
- Companion skills that follow the same discovery, approval and evidence rules. Propose them in an issue first, register them in `scripts/validate.py` (`EXPECTED_SKILL_FILES`), and document them in the README and `CHANGELOG.md`. The validator enforces both.

Out of scope without a separately approved design:

- Fixed application dependencies or version pins, executable hooks, MCP servers, install scripts, privileged operations, or automatic changes to remote systems.
- Changes that weaken interactive discovery, permission boundaries, or the requirement to verify current documentation.

## Set up

```sh
git clone https://github.com/ther12k/agentic-development-kit.git
cd agentic-development-kit
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r scripts/requirements.txt
```

Python 3.9 or later is required.

## Validate

```sh
.venv/bin/python scripts/validate.py       # static checks for the whole package
.venv/bin/python scripts/test_validate.py  # proves the validator rejects broken packages
```

Both run in CI on every pull request, and the `validate-package` check is required to merge.

A pass means the package is structurally sound, not that it behaves correctly in ZCode. If your change affects how a skill behaves, run the matching scenarios in [ACCEPTANCE.md](ACCEPTANCE.md) and record the results with the ZCode version and what you observed. Never report a check as passed that you did not run.

## How agents investigate

Investigations, including runtime acceptance runs, follow the limits in [INVESTIGATIONS.md](INVESTIGATIONS.md): bounded searches, retry limits, privacy boundaries, explicit stopping conditions, and the evidence classes that every report names. Start there before an agent searches beyond the thing under test.

## Making a change

1. Open or comment on an issue first, so work is not duplicated.
2. Create a short-lived branch from `main`, for example `docs/install-steps`, `fix/validator-yaml` or `feat/stack-reference`.
3. Make the change. Keep the skill's phases, gates and standing constraints intact, and read its `SKILL.md` before touching it: [initialize-project](plugins/agentic-development/skills/initialize-project/SKILL.md) or [adopt-project](plugins/agentic-development/skills/adopt-project/SKILL.md).
4. If the change is distributed to users, meaning anything under `plugins/`, bump the version in both `marketplace.json` and `plugins/agentic-development/.zcode-plugin/plugin.json` in the same change, and add an entry under `Unreleased` in [CHANGELOG.md](CHANGELOG.md). Repository-only changes need no version bump.
5. Run both validation commands.
6. Open a pull request against `main` and fill in the template with the commands you ran and their actual results.

Use conventional commit titles such as `feat:`, `fix:`, `docs:` and `chore:`. Pull requests are squash-merged and the title becomes the commit subject.

## Skill changes are security-sensitive

The skill is instruction text that directs an agent with access to someone's machine and GitHub account. Changes to what the agent may do without asking, to CI, to the validator or to the plugin manifest are reviewed with that in mind. See [SECURITY.md](SECURITY.md).

## AI-assisted contributions

This project is built with agents, and agent-authored pull requests are welcome. The human author remains responsible for every line: review the full diff, run the checks yourself, disclose AI assistance in the pull request, and do not paste generated evidence that you have not verified.

## Labels

Issues and pull requests use the labels declared in [`.github/labels.json`](.github/labels.json).

| Family | Values | Rule |
| --- | --- | --- |
| `type:` | `feature`, `bug`, `task` | One per issue. The issue templates apply it automatically. |
| `priority:` | `p1`, `p2`, `p3` | At most one, set by the maintainer during triage. |
| `risk:` | `low`, `medium`, `high` | One before work starts. High covers skill instructions, CI and trust boundaries. |
| `area:` | `skill`, `docs`, `ci` | Optional, and several are allowed. |
| Triage | `good first issue`, `help wanted`, `duplicate` | GitHub defaults that are kept. |

## Conduct and security

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md). Vulnerabilities are reported privately as described in [SECURITY.md](SECURITY.md).
