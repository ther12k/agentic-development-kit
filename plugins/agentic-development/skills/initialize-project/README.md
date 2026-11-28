# Initialize Project V4.1 — ZCode skill

A reusable opinionated initialization methodology, not a code starter. Default: Bun/Elysia/Vite/React/PostgreSQL; explicitly confirm or customize the stack during discovery. Docker is mandatory; implementation follows the approved stack. No executable hooks, remote actions, fixed package versions or deploy credentials are bundled.

## Install

1. Extract the ZIP. Preserve the `initialize-project/` folder with all its files.
2. Copy the folder to `~/.zcode/skills/initialize-project/` (global/user scope) or `<project>/.zcode/skills/initialize-project/` (workspace scope). Back up any existing same-named skill and review before replacing it. On Windows use the corresponding user home; SSH/WSL remote sessions may need user-skill sync.
3. In ZCode Settings → Skills, choose the scope, Refresh, confirm the skill is enabled and has no diagnostics. Start a new task if needed.
4. Open a fresh project in an isolated development environment. Select Plan mode and Ask before changes. Disable automatic continuation for unanswered questions if available. Do not grant Full access or production credentials by default.
5. Type `$`, select `initialize-project`, then send the example invocation below.

> Initialize a fresh project. Name: [name]. Product idea: [2–3 sentences]. Follow our Docker-first initialization protocol. Start discovery; ask about my stack preference (recommended, customized, my own, or your recommendation), consequential decisions and alternatives, then wait at the approval gates. Default to GitHub if available; ask before remote writes.

The first response should ask discovery questions, not scaffold. A skill guides behavior but cannot enforce permissions or GitHub settings. The owner must review and authorize those separately. For existing projects explicitly request a migration/adaptation plan instead.

## Files

- `SKILL.md`: compact orchestrator, phases and gates.
- `references/`: discovery, engineering/CI/CD, GitHub workflow, sample outputs, acceptance, sources.
- `templates/`: documents and GitHub issue/PR/label artifacts to adapt into the new repository. No active workflows are bundled; generate and verify actual workflows at initialization.

## Maintenance

Review the methodology after each real initialization. Update references when official tool behavior changes. Validate templates and actual CI in a disposable repository before relying on them. Do not treat examples as completed evidence. Version 4.1 is a designed protocol; not yet executed in ZCode or GitHub.
