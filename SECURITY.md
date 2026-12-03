# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 4.3.0 (unreleased candidate) | :white_check_mark: |
| 4.2.1 (unreleased candidate) | :white_check_mark: |
| 4.2.0 (distributed through the marketplace) | :white_check_mark: |
| anything older | :x: |

Only the latest maintained release receives security fixes.

**4.3.0 and 4.2.1 are experimental and unreleased; 4.2.0 is the version in use.** Both pass static validation, which CI repeats on every change. Their runtime evidence is limited to headless skill runs on synthetic projects, recorded in [ACCEPTANCE.md](ACCEPTANCE.md); nothing has been tested through the ZCode interface or its permission modes. Treat both as unproven until the release notes say otherwise.

## What this package contains

The `agentic-development` plugin ships instruction text and templates only, including the generated `laravel-rust-stack` profile. That profile is copied byte for byte from the pinned commit in `vendor/laravel-rust-stack.lock.json` and carries its MIT license and attribution in `LARAVEL-RUST-LICENSE`. Report a problem with the profile here if it concerns how the copy is packaged or selected; report problems in the standalone source to [ther12k/laravel-rust-agentic-development](https://github.com/ther12k/laravel-rust-agentic-development). It has no executable hooks, MCP servers or install scripts, and nothing runs when you install it.

Once you invoke the `initialize-project` skill, it directs your agent to run tools in your environment: file edits, package installs, Docker, and Git and GitHub commands within the permissions you grant. Your ZCode permission mode and your own review are the actual controls. The skill tells the agent to ask before destructive operations, remote writes, publishing, merges and deployments. An instruction is not a sandbox.

## Reporting a vulnerability

Report privately through GitHub private vulnerability reporting:

**https://github.com/ther12k/agentic-development-kit/security/advisories/new**

Do not open a public issue or discussion for a suspected vulnerability.

This is a solo-maintained project. Reports are acknowledged as soon as the maintainer can get to them, and no fixed response time is promised. Coordinated disclosure is welcome if you need an embargo.

Helpful details:

- The plugin version, or the commit that contains the problem.
- The file and passage, for example a line of the skill or a template.
- What an agent did or could do when following it, with a minimal reproduction.
- Which ZCode version and permission mode you were using, if you observed it live.

## Scope

In scope:

- Skill text that directs an agent to take destructive or unauthorized actions without asking, or that weakens the user's permission controls.
- Templates or references that lead generated projects to expose secrets, run privileged containers, or publish credentials.
- Malicious or compromised content in a published plugin version, the marketplace manifest or a workflow.
- Validator gaps that let one of the above pass validation.

Out of scope:

- Behavior of third-party tools, packages or models the skill asks the agent to use. Report those to their maintainers, unless the skill's instructions are the cause.
- A project generated with the skill, unless the cause is in this repository.
- An agent ignoring explicit instructions on your machine without a reproducible cause in the skill text.
