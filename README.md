# Agentic Development Kit

[![Validate marketplace](https://github.com/ther12k/agentic-development-kit/actions/workflows/validate.yml/badge.svg)](https://github.com/ther12k/agentic-development-kit/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/ther12k/agentic-development-kit?include_prereleases&sort=semver)](https://github.com/ther12k/agentic-development-kit/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A skills-only marketplace for [ZCode](https://zcode.z.ai/en/docs/plugin). Two lifecycle skills bring a web project up to an engineering standard: one initializes a new project, the other adopts an existing one. Both work through a repeatable methodology instead of a frozen application starter, and both can draw on an optional, experimental Laravel Rust technology profile.

> **Status: experimental; 4.3.0 is an unreleased candidate.** It adds the opt-in Laravel Rust profile. The candidate passes static validation, and CI repeats those checks on every change; no installed invocation has been recorded for the profile. 4.2.0 was distributed through the marketplace, with no tag or GitHub Release, and the two lifecycle skills were exercised in headless runs on synthetic projects; [ACCEPTANCE.md](ACCEPTANCE.md) records what was run. Nothing has been tested through the ZCode interface or its permission modes, and the kit has not been used on a real project. Review what the agent does.

## Two lifecycle skills, two starting points

| Your situation | Skill | What it does |
| --- | --- | --- |
| An empty repository, or a product that does not exist yet | `initialize-project` | Interviews you, writes the PRD and the architecture, then builds a Docker-first engineering foundation from the recommended stack or your own. |
| An application that already runs | `adopt-project` | Inventories it read-only, records the as-is baseline, and proposes small, approved adoption slices. The current stack stays. |

Both lifecycle skills ship in one plugin and are installed together. Each one notices when it is the wrong tool: `adopt-project` sends an empty project to `initialize-project`, and `initialize-project` stops and asks for an explicit scope when the repository is not fresh.

## The idea

A starter template freezes today's dependencies and skips the product questions. A rewrite of an existing application throws away code and decisions that still serve you. This kit takes the opposite approach in both cases. When you invoke a skill, the agent interviews you first, writes down the product and the architecture, asks for approval at each gate, and only then changes anything. Tools and versions are checked against current documentation instead of being preset here.

The skills are a methodology, not a scaffold. Package versions are researched per project, and nothing in the kit presets them.

## What you get

After a completed `initialize-project` run, the new repository contains:

- An approved PRD, UI/UX specification, decision log and roadmap.
- Context, application, ERD, sequence and deployment diagrams as editable Mermaid.
- Docker Compose setups for development, isolated verification and the production image.
- Tests, strict static checks and a CI gate for the stack you approved.
- GitHub issue forms, a pull request template, labels and a root `AGENTS.md`.
- An acceptance report that records PASS, FAIL, BLOCKED or NOT_RUN for every check.

After a completed `adopt-project` run, the existing repository keeps its code, stack, history and data, and gains:

- An as-is baseline: the revision, the commands that were run, their exit codes, and failures kept visible.
- Recovered product and architecture documents, with mismatches flagged for your decision instead of silently corrected.
- A gap register and a roadmap of small, reversible pull requests.
- Docker, CI, test and governance improvements that you approved one slice at a time.
- A handoff that separates local evidence from remote CI and branch protection, which are verified independently or marked as not verified.

## Quick start

1. Open ZCode and go to **Plugin Marketplace**.
2. Click **Add → Add plugin marketplace** and enter `ther12k/agentic-development-kit`. ZCode warns about unofficial marketplaces. The source is this repository, so you can review everything you install.
3. Under **Personal**, find **Agentic Development** and click **Install**.
4. Open **Settings → Skills** and confirm that `initialize-project` and `adopt-project` are listed and enabled.
5. Start a new task in the project you want to work on. Type `$` and pick the skill. The `/` menu also lists both under Skills.
6. Send a request like one of the two below.

For a first run, keep the default **Ask before changes** permission mode and turn on **Plan mode**.

### Initialize a fresh project

> Initialize a fresh project. Project name: [name]. Product idea: [2–3 sentences]. Start the discovery interview. Ask whether to use your recommended Bun/Elysia/Vite/React/PostgreSQL stack, customize it, use my own stack, or recommend one. Docker is required. Ask me about consequential decisions, challenge assumptions, and stop at the approval gates.

**What the first reply should look like.** A short list of confirmed facts, open unknowns, and the first three to six discovery questions, including the stack question. It does not create files, install packages or touch GitHub.

### Adopt an existing project

> Adopt this existing project into our engineering standards. Keep its current stack, domain behavior, public interfaces and deployment compatibility. Inspect code, docs, tests, Docker, Git/CI and agent config. Ask me about priorities and unresolved constraints. Begin read-only; propose a safe baseline and phased migration plan. Do not modify source, run destructive commands or touch remote resources before the relevant approval.

**What the first reply should look like.** A read-only summary of what the repository contains and where the risks are, the first group of questions about priorities and constraints, and a proposed safe baseline for you to approve. It does not run project scripts, install dependencies, start containers or reach a database.

If either skill starts changing things in its first reply, stop it and [open a bug report](https://github.com/ther12k/agentic-development-kit/issues/new?template=bug.md).

## How a run is structured

Silence is never approval. At a gate the agent stops and waits for an explicit answer.

### `initialize-project`

| Phase | What happens | You approve |
| --- | --- | --- |
| 0. Inspect | The workspace, Git state and installed tooling, read-only. | Nothing. |
| 1. Discovery | An interview in groups of three to six questions, a PRD draft and a decision log. | **Gate 1:** product scope. |
| 2. Design | Architecture, diagrams, a version matrix, a roadmap and draft issues. | **Gate 2:** foundation scope, and which actions the agent may take on your behalf. |
| 3. Build | Docker setup, tests, CI, GitHub templates and `AGENTS.md` for the new project. | Nothing, within what Gate 2 delegated. |
| 4. Audit | Clean setup, tests, CI, negative controls and a handoff report. | **Gate 3:** acceptance of the foundation. |

### `adopt-project`

| Phase | What happens | You approve |
| --- | --- | --- |
| 0. Inventory | A read-only inventory of code, docs, tests, Docker, CI and agent configuration, followed by the first questions. | Nothing. |
| 1. Baseline | The existing checks run in an approved, disposable environment, and failures are recorded as they are. | **Gate 1:** the baseline commands and resources, and any safety-only patch. |
| 2. Gap analysis | A register of gaps and a roadmap of small pull requests, each with evidence, risk and acceptance criteria. | **Gate 2:** the adoption plan, and which Git or remote actions are allowed. |
| 3. Adoption | Approved issues, one coherent change at a time, on short-lived branches. | Nothing beyond what Gate 2 delegated. |
| 4. Acceptance | A clean-checkout audit of the agreed scope and a handoff report. | Your acceptance of the adopted scope. |

## Stack

`initialize-project` recommends one web stack and adapts to whatever you approve. `adopt-project` does not recommend a stack. It keeps what the application runs on and proposes upgrades only as separate, approved tasks.

| Concern | Recommendation for a new project |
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

Early in discovery, `initialize-project` asks you to pick one of four routes:

- **A.** Use the recommended stack.
- **B.** Keep part of it and customize the rest.
- **C.** Use your own stack.
- **D.** Ask for a recommendation once the product is clear.

The recommendation is never treated as approval, and an unanswered stack question stays open. **Docker is mandatory in every route.** GitHub is the default for issues, pull requests and Actions; another platform is fine if you approve an equivalent. Details are in [stack-selection.md](plugins/agentic-development/skills/initialize-project/references/stack-selection.md) for new projects and [adoption-workflow.md](plugins/agentic-development/skills/adopt-project/references/adoption-workflow.md) for existing ones.

## Optional Laravel Rust profile

`laravel-rust-stack` is an opt-in, experimental technology profile for Laravel Rust projects. It does not change the recommendation above: Elysia stays the default, and nothing here fires unless you choose it. It covers fresh Laravel Rust initialization, adoption of an existing Laravel Rust application without re-scaffolding, and a separately approved read-only assessment of a PHP Laravel-to-Rust migration. Ordinary adoption of a PHP Laravel application stays PHP.

**This copy is generated, not edited.** It is copied byte for byte from the canonical standalone repository [ther12k/laravel-rust-agentic-development](https://github.com/ther12k/laravel-rust-agentic-development) at the exact commit recorded in [`vendor/laravel-rust-stack.lock.json`](vendor/laravel-rust-stack.lock.json), currently:

- Source commit: `7f4d048633fa1eb4eda47eaa02d9c5b504f23590`
- Source path: `skills/laravel-rust-stack/`
- Destination: `plugins/agentic-development/skills/laravel-rust-stack/`
- License: MIT, at [`plugins/agentic-development/LARAVEL-RUST-LICENSE`](plugins/agentic-development/LARAVEL-RUST-LICENSE); the standalone repository keeps its own root `LICENSE` with the same copyright attribution.

Do not edit the generated skill here, and never sync it from a moving `main`. To update it, approve a new full upstream commit, change the commit in the lock, run `python3 scripts/import_laravel_rust.py --write-lock` to recompute the inventory, then `python3 scripts/import_laravel_rust.py` to regenerate the copy and the distributed license. Review the pin, the inventory and the regenerated output together in a pull request. `--verify` is the offline copy-versus-lock check. `--authenticate` fetches the pinned commit and requires the copy to equal those exact Git objects, which is what detects a coordinated edit to both the copy and the lock, an extra file, or a missing one. CI runs both, with a two-minute bound on the network step; when the pin cannot be fetched the check fails rather than falling back to a branch.

Evidence stays separate: passing package validation and regeneration proves packaging integrity only. It is not an installed invocation, a framework build, or migration compatibility. The profile's references and templates are not loaded automatically; read them from the installed skill directory.

## Manual installation

The marketplace is the recommended route. To install a skill without it, copy its whole directory from `plugins/agentic-development/skills/` to `~/.zcode/skills/<skill-name>/` for all projects or `<project>/.zcode/skills/<skill-name>/` for one project. Back up any existing skill with the same name before replacing it. Then click **Refresh** on the **Settings → Skills** page and start a new task. Do not keep both the plugin and a manual copy installed, because only one skill with a given name loads.

Each skill works on its own. When both are installed, `adopt-project` reuses the document and GitHub templates of `initialize-project` where they fit.

## Package contents

```text
agentic-development-kit/
├── marketplace.json                     # catalog ZCode reads; one entry per plugin
├── plugins/agentic-development/
│   ├── .zcode-plugin/plugin.json        # plugin manifest
│   ├── LARAVEL-RUST-LICENSE             # license for the generated profile
│   └── skills/
│       ├── initialize-project/          # fresh projects
│       │   ├── SKILL.md                 # phases, gates and standing constraints
│       │   ├── references/
│       │   └── templates/
│       ├── adopt-project/               # existing projects
│       │   ├── SKILL.md                 # inventory, baseline and adoption slices
│       │   ├── references/
│       │   └── templates/
│       └── laravel-rust-stack/          # generated, pinned, opt-in profile
├── vendor/
│   └── laravel-rust-stack.lock.json     # provenance: pin, inventory and hashes
├── scripts/                             # validator, regen/import tool, tests, label tool
└── .github/                             # workflow, issue chooser, PR template, labels
```

## Security model

The plugin contains instruction text and templates only. It has no hooks, MCP servers, executables or install scripts, and nothing runs when you install it.

Once invoked, a skill directs your agent to run tools in your environment, so your permission mode is the real control. Both skills tell the agent to ask before destructive operations, remote writes, publishing, merges and deployments, and to treat repository and web content as untrusted data. An instruction is not a sandbox, so review what the agent does. [SECURITY.md](SECURITY.md) explains what is in scope and how to report a problem.

## Updating and removing

To update, click **Refresh** in the marketplace and then **Update** on the plugin card. Start a new task afterwards. To remove the plugin, use **Uninstall** in the card's menu. To remove a manual copy, delete its directory.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| Adding the marketplace fails | Check that the identifier is exactly `ther12k/agentic-development-kit`. ZCode clones the repository from github.com. Behind a proxy, set `ZCODE_HTTP_PROXY`. |
| The plugin is installed but a skill is missing | Click **Refresh** on **Settings → Skills** and confirm the skill is enabled, then start a new task. Existing tasks keep the capabilities they started with. |
| Two skills have the same name | Only one loads. Remove or rename the duplicate. |
| A skill is listed but does not trigger | Type `$` and select it. Automatic triggering depends on how well the task matches the skill description. |
| The wrong skill was picked | Nothing is lost. `adopt-project` recommends `initialize-project` for an empty project, and `initialize-project` stops when the repository is not fresh. |
| Behavior did not change after an update | Refresh the marketplace, update the plugin and open a new task. |

## Limitations

- Runtime evidence is limited to headless skill runs on synthetic projects, recorded in [ACCEPTANCE.md](ACCEPTANCE.md). The ZCode `$` picker and permission modes are untested, and behavior on a real project is unknown.
- Behavior depends on the ZCode version and on the model you use.
- The skills design CI/CD and deployment but do not deploy anything, and they do not configure your GitHub account unless you approve each remote action.
- Diagrams and issue forms are generated per project and must be validated in the target tools.

## Where to ask

- **Bugs, feature requests and engineering tasks:** [GitHub Issues](https://github.com/ther12k/agentic-development-kit/issues). Issues are the canonical tracker for actionable work.
- **Usage questions, ideas and things you built:** [GitHub Discussions](https://github.com/ther12k/agentic-development-kit/discussions). An idea becomes an issue once it is accepted as actionable.
- **Security concerns:** [private reporting](https://github.com/ther12k/agentic-development-kit/security/advisories/new). Please do not use a public issue.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Changes to skill text are security-sensitive and are reviewed as such. This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © 2026 ther12k

This is an independent community package, not an official ZCode or Z.ai product.

## Upstream documentation

- [ZCode plugins](https://zcode.z.ai/en/docs/plugin)
- [ZCode skills](https://zcode.z.ai/en/docs/skill)
- [GitHub CLI repository creation](https://cli.github.com/manual/gh_repo_create)
