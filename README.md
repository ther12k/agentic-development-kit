# Agentic Development Kit

[![Validate marketplace](https://github.com/ther12k/agentic-development-kit/actions/workflows/validate.yml/badge.svg)](https://github.com/ther12k/agentic-development-kit/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/ther12k/agentic-development-kit?include_prereleases&sort=semver)](https://github.com/ther12k/agentic-development-kit/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A skills-only marketplace for [ZCode](https://zcode.z.ai/en/docs/plugin). It initializes new projects through a repeatable engineering methodology instead of a frozen application starter.

> **Status: pre-release.** Version 4.1.0 passes static validation, and CI repeats those checks on every change. Live installation in ZCode and real project initialization have not yet been recorded.

## The idea

A starter template freezes today's dependencies and skips the product questions. This kit does the opposite. When you invoke the skill, the agent interviews you about the product, writes the PRD and the architecture, asks for approval at each gate, and only then builds a Docker-first engineering foundation from tools it has checked against current documentation.

The skill is a methodology, not a scaffold. Package versions are researched per project, and nothing in the kit presets them.

## What you get

After a completed run, the new repository contains:

- An approved PRD, UI/UX specification, decision log and roadmap.
- Context, application, ERD, sequence and deployment diagrams as editable Mermaid.
- Docker Compose setups for development, isolated verification and the production image.
- Tests, strict static checks and a CI gate for the stack you approved.
- GitHub issue forms, a pull request template, labels and a root `AGENTS.md`.
- An acceptance report that records PASS, FAIL, BLOCKED or NOT_RUN for every check.

## Quick start

1. Open ZCode and go to **Plugin Marketplace**.
2. Click **Add → Add plugin marketplace** and enter `ther12k/agentic-development-kit`. ZCode warns about unofficial marketplaces. The source is this repository, so you can review everything you install.
3. Under **Personal**, find **Agentic Development** and click **Install**.
4. Open **Settings → Skills** and confirm that `initialize-project` is listed and enabled.
5. Start a new task. Type `$` and pick `initialize-project`. The `/` menu also lists it under Skills.
6. Send a request like this:

> Initialize a fresh project. Project name: [name]. Product idea: [2–3 sentences]. Start the discovery interview. Ask whether to use your recommended Bun/Elysia/Vite/React/PostgreSQL stack, customize it, use my own stack, or recommend one. Docker is required. Ask me about consequential decisions, challenge assumptions, and stop at the approval gates.

For the first run, keep the default **Ask before changes** permission mode and turn on **Plan mode**.

**What the first reply should look like.** A short list of confirmed facts, open unknowns, and the first three to six discovery questions, including the stack question. It does not create files, install packages or touch GitHub. If it starts building instead, stop it and [open a bug report](https://github.com/ther12k/agentic-development-kit/issues/new?template=bug.md).

## How a run is structured

| Phase | What happens | You approve |
| --- | --- | --- |
| 0. Inspect | The workspace, Git state and installed tooling, read-only. | Nothing. |
| 1. Discovery | An interview in groups of three to six questions, a PRD draft and a decision log. | **Gate 1:** product scope. |
| 2. Design | Architecture, diagrams, a version matrix, a roadmap and draft issues. | **Gate 2:** foundation scope, and which actions the agent may take on your behalf. |
| 3. Build | Docker setup, tests, CI, GitHub templates and `AGENTS.md` for the new project. | Nothing, within what Gate 2 delegated. |
| 4. Audit | Clean setup, tests, CI, negative controls and a handoff report. | **Gate 3:** acceptance of the foundation. |

Silence is never approval. At a gate the agent stops and waits for an explicit answer.

## Stack

The skill recommends one web stack and adapts to whatever you approve.

| Concern | Recommendation |
| --- | --- |
| Runtime and package manager | Bun |
| Backend | Elysia |
| Frontend | Vite, React, TypeScript |
| Database | PostgreSQL with Drizzle |
| API contracts | Runtime schemas with Eden, or a generated OpenAPI client |
| Server state | TanStack Query |
| UI | Tailwind with shadcn/ui |
| Tests | Bun test, real PostgreSQL integration, Playwright |
| Architecture | Modular monolith, one application image |
| CI and release | GitHub Actions, GHCR |

Early in discovery the skill asks you to pick one of four routes:

- **A.** Use the recommended stack.
- **B.** Keep part of it and customize the rest.
- **C.** Use your own stack.
- **D.** Ask for a recommendation once the product is clear.

The recommendation is never treated as approval, and an unanswered stack question stays open. **Docker is mandatory in every route.** GitHub is the default for issues, pull requests and Actions; another platform is fine if you approve an equivalent. Details are in [stack-selection.md](plugins/agentic-development/skills/initialize-project/references/stack-selection.md).

## Manual installation

The marketplace is the recommended route. To install the skill without it, copy the whole `plugins/agentic-development/skills/initialize-project` directory to `~/.zcode/skills/initialize-project/` for all projects or `<project>/.zcode/skills/initialize-project/` for one project. Back up any existing skill with the same name before replacing it. Then click **Refresh** on the **Settings → Skills** page and start a new task. Do not keep both the plugin and a manual copy installed, because only one skill with a given name loads.

## Package contents

```text
agentic-development-kit/
├── marketplace.json                     # catalog ZCode reads; one entry per plugin
├── plugins/agentic-development/
│   ├── .zcode-plugin/plugin.json        # plugin manifest
│   └── skills/initialize-project/
│       ├── SKILL.md                     # phases, gates and standing constraints
│       ├── references/                  # discovery, stack, engineering, GitHub, acceptance
│       └── templates/                   # document, issue, PR and AGENTS.md templates
├── scripts/                             # validator, its tests, label tool
└── .github/                             # workflow, issue chooser, PR template, labels
```

## Security model

The plugin contains instruction text and templates only. It has no hooks, MCP servers, executables or install scripts, and nothing runs when you install it.

Once invoked, the skill directs your agent to run tools in your environment, so your permission mode is the real control. The skill tells the agent to ask before destructive operations, remote writes, publishing, merges and deployments, and to treat repository and web content as untrusted data. An instruction is not a sandbox, so review what the agent does. [SECURITY.md](SECURITY.md) explains what is in scope and how to report a problem.

## Updating and removing

To update, click **Refresh** in the marketplace and then **Update** on the plugin card. Start a new task afterwards. To remove the plugin, use **Uninstall** in the card's menu. To remove a manual copy, delete its directory.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| Adding the marketplace fails | Check that the identifier is exactly `ther12k/agentic-development-kit`. ZCode clones the repository from github.com. Behind a proxy, set `ZCODE_HTTP_PROXY`. |
| The plugin is installed but the skill is missing | Click **Refresh** on **Settings → Skills** and confirm the skill is enabled, then start a new task. Existing tasks keep the capabilities they started with. |
| Two skills are named `initialize-project` | Only one loads. Remove or rename the duplicate. |
| The skill is listed but does not trigger | Type `$` and select it. Automatic triggering depends on how well the task matches the skill description. |
| Behavior did not change after an update | Refresh the marketplace, update the plugin and open a new task. |

## Limitations

- The skill has been validated statically. Runtime acceptance for the recommended stack and for at least one alternate stack has not been recorded yet.
- Behavior depends on the ZCode version and on the model you use.
- The skill designs CI/CD and deployment but does not deploy anything, and it does not configure your GitHub account unless you approve each remote action.
- Diagrams and issue forms are generated per project and must be validated in the target tools.

## Where to ask

- **Bugs, feature requests and engineering tasks:** [GitHub Issues](https://github.com/ther12k/agentic-development-kit/issues). Issues are the canonical tracker for actionable work.
- **Usage questions, ideas and things you built:** [GitHub Discussions](https://github.com/ther12k/agentic-development-kit/discussions). An idea becomes an issue once it is accepted as actionable.
- **Security concerns:** [private reporting](https://github.com/ther12k/agentic-development-kit/security/advisories/new). Please do not use a public issue.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Changes to the skill text are security-sensitive and are reviewed as such. This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © 2026 ther12k

This is an independent community package, not an official ZCode or Z.ai product.

## Upstream documentation

- [ZCode plugins](https://zcode.z.ai/en/docs/plugin)
- [ZCode skills](https://zcode.z.ai/en/docs/skill)
- [GitHub CLI repository creation](https://cli.github.com/manual/gh_repo_create)
