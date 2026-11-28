# Releasing

## Before the first push to a new repository

1. Confirm rights, maintainer identity and license. The `LICENSE` file and the `license` field in the plugin manifest must agree.
2. Run `python3 scripts/validate.py` and `python3 scripts/test_validate.py`.
3. Add the repository folder as a **local** ZCode marketplace, install the plugin in a disposable workspace, and confirm that every skill loads and reads its references.
4. Run the first-response scenarios in [ACCEPTANCE.md](ACCEPTANCE.md) with synthetic projects. The agent asks before implementing, does not assume decisions, and stops at each approval gate.
5. Validate the default stack and at least one alternate stack with a clean initialization, native commands, Docker, CI and tests before claiming broader runtime compatibility. Record the ZCode version, the findings and the untested steps.
6. Check every file for private details, credentials, proprietary content and unintended files.

## Publishing this repository

The commands below record how `ther12k/agentic-development-kit` was published. They apply only to a new repository. If the target already exists, stop and inspect it instead of overwriting its history.

```sh
gh auth status
python3 scripts/validate.py
git init -b main
git config user.name "ther12k"
git config user.email "1921090+ther12k@users.noreply.github.com"
git add .
git diff --cached --stat
git diff --cached
git commit -m "feat: publish project initialization skill"
gh repo create ther12k/agentic-development-kit --public --source=. --remote=origin --push \
  --description "An opinionated, Docker-first toolkit for agentic software development, featuring interactive project discovery, PRD, architecture, GitHub governance, testing, and CI/CD."
```

The initial commit reaches `main` by direct push because the required check cannot exist before the first workflow run. Apply the settings below immediately afterwards.

That commit is the 4.1.0 tree and gets no release. The first public release is 4.2.0, cut from `main` after the pull request that adds `adopt-project` is merged.

## Repository settings to verify after the first push

A setting is not active until GitHub reports it. Apply each one, then read it back.

- The first **Validate marketplace** run passes on `main`.
- Labels: `python3 scripts/apply_labels.py ther12k/agentic-development-kit --apply`.
- Description and topics match the README.
- Merge methods: squash only, with automatic branch deletion.
- Ruleset on `main`: a pull request is required, `validate-package` must pass with GitHub Actions as the only accepted source, force pushes, direct updates and deletion are blocked, and nobody may bypass.
- Dependabot alerts and security updates, secret scanning with push protection, private vulnerability reporting, and CodeQL default setup.
- Discussions are enabled with the categories Announcements, Q&A, Ideas, Show and tell and General. The issue chooser links to the real Q&A address.
- The issue templates appear on the new-issue page with their labels, and blank issues are hidden.
- Adding `ther12k/agentic-development-kit` as a ZCode marketplace lists **Agentic Development** at the released version, every skill registered in `scripts/validate.py` appears in Settings → Skills, and each one works in a new task.

## Versioned updates

Use short task branches and reviewed pull requests. For every change distributed to users, change the `marketplace.json` entry version and the `plugins/agentic-development/.zcode-plugin/plugin.json` version in the same pull request, and record the change in `CHANGELOG.md`. The validator rejects a mismatch. Test the path from an old installation through refresh and update, and verify behavior in a new task. A tag or GitHub Release alone does not update the marketplace version.

If the release adds or changes a skill, run the matching scenarios in [ACCEPTANCE.md](ACCEPTANCE.md) first and record the results. Release notes may claim only what was actually run.

After the release commit is merged and its checks pass on `main`, tag that exact commit and publish the release from the tag:

```sh
git switch main
git pull --ff-only
git tag -a v4.1.1 -m "v4.1.1"
git push origin v4.1.1
gh release create v4.1.1 --title "v4.1.1" --notes-file notes.md --prerelease
```

Publish a stable release only after runtime acceptance is recorded. Never move a published tag. Users refresh the marketplace and review the changed instructions before they update. Existing tasks may need `/reload` or a new task.

## Dependency maintenance

Dependabot opens monthly pull requests for the pinned GitHub Action and for the hash-pinned Python dependency in `scripts/requirements.txt`. Each update needs the `validate-package` check like any other change. The validator refuses any action that is not pinned to a full commit SHA.

## Scope of trust

This package contains instruction text and templates only, with no executable plugin hooks, MCP servers or installation scripts. The skill may guide the agent to execute tools once invoked, subject to the user's authorization and environment. The maintainer validator is run explicitly, not installed as a hook. Review changes to both instructions and the manifest as security-sensitive.
