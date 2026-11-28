# Adopt Project

A companion skill to initialize-project for an existing web application. It audits and improves the current repository, not rebuilds it. The current stack is preserved by default; Docker-first delivery, interactive decisions, documentation, safe verification and GitHub governance are targets. No fixed application scaffold or automatic executable hooks are bundled.

## Install

In the Agentic Development Kit, this skill ships inside the Agentic Development plugin next to `initialize-project`. Add the marketplace and install the plugin as described in the kit's README; both skills are then available. For a new, empty project, use `initialize-project` instead.

For direct personal installation without the plugin, copy the whole `adopt-project` directory to `~/.zcode/skills/` (or use `<project>/.zcode/skills/` for project scope). Refresh skills and start a new task. Use Plan mode and Ask before changes. Select `adopt-project` through the skill picker. Avoid duplicate plugin and standalone installations.

## Example invocation

> Adopt this existing project into our engineering standards. Keep its current stack, domain behavior, public interfaces and deployment compatibility. Inspect code, docs, tests, Docker, Git/CI and agent config. Ask me about priorities and unresolved constraints. Begin read-only; propose a safe baseline and phased migration plan. Do not modify source, run destructive commands or touch remote resources before the relevant approval.

## Limitations

This is an instruction-and-template package, not an enforcement mechanism, security scanner, executable migration or application patch. The user's isolated environment, credential scopes, database privileges and protected CI must enforce the real boundaries. Static content checks do not prove live agent behavior.
