"""Mutation tests for scripts/validate.py: a broken package must never validate.

Usage: python3 scripts/test_validate.py
Each test copies the package to a temporary directory, breaks exactly one thing,
and asserts that the copied validator reports it. One test confirms that an
unmodified copy passes.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "plugins/agentic-development"
SKILL = f"{PLUGIN}/skills/initialize-project"
ADOPT = f"{PLUGIN}/skills/adopt-project"
MANIFEST = f"{PLUGIN}/.zcode-plugin/plugin.json"
WORKFLOW = ".github/workflows/validate.yml"
CHOOSER = ".github/ISSUE_TEMPLATE/config.yml"
IGNORED = shutil.ignore_patterns(".git", "__pycache__", ".venv")


def edit(root, ref, old, new):
    path = root / ref
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise AssertionError(f"mutation target {old!r} not found in {ref}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def validate(root):
    return subprocess.run([sys.executable, str(root / "scripts" / "validate.py")], capture_output=True, text=True)


class ValidatorTests(unittest.TestCase):
    def copy(self, folder):
        root = Path(folder) / "kit"
        shutil.copytree(ROOT, root, ignore=IGNORED)
        return root

    def test_unmodified_copy_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            result = validate(self.copy(folder))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Static validation complete", result.stdout)

    def assert_rejected(self, mutate, message):
        with tempfile.TemporaryDirectory() as folder:
            root = self.copy(folder)
            mutate(root)
            result = validate(root)
            self.assertNotEqual(result.returncode, 0, "validator accepted a broken package")
            self.assertIn(message, result.stderr)

    def test_manifest_version_disagrees_with_catalog(self):
        def bump_manifest_version(root):
            path = root / MANIFEST
            text, count = re.subn(r'"version": "[^"]+"', '"version": "9.9.9"', path.read_text(encoding="utf-8"), count=1)
            if count != 1:
                raise AssertionError("no version field in the manifest")
            path.write_text(text, encoding="utf-8")
        self.assert_rejected(bump_manifest_version, "Manifest/catalog mismatch")

    def test_manifest_description_disagrees_with_catalog(self):
        self.assert_rejected(lambda root: edit(root, MANIFEST, "Docker-first web project", "Other"), "description mismatch")

    def test_manifest_capability_outside_package_boundary(self):
        self.assert_rejected(lambda root: edit(root, MANIFEST, '"license": "MIT",', '"license": "MIT", "hooks": "hooks/hooks.json",'), "Unexpected manifest capability")

    def test_catalog_entry_with_unknown_field(self):
        self.assert_rejected(lambda root: edit(root, "marketplace.json", '"category": "developer-tools",', '"category": "developer-tools", "bogus": true,'), "Unrecognized marketplace entry field")

    def test_duplicate_json_key(self):
        self.assert_rejected(lambda root: edit(root, "marketplace.json", '"name": "agentic-development-kit",', '"name": "agentic-development-kit", "name": "again",'), "Duplicate JSON key")

    def test_changelog_ahead_of_manifest(self):
        def bump_newest_changelog_heading(root):
            path = root / "CHANGELOG.md"
            text = path.read_text(encoding="utf-8")
            heading = next((m for m in re.finditer(r"^## \[([^\]]+)\]", text, re.M) if m.group(1) != "Unreleased"), None)
            if heading is None:
                raise AssertionError("no released version heading in the changelog")
            path.write_text(text[:heading.start(1)] + "9.9.9" + text[heading.end(1):], encoding="utf-8")
        self.assert_rejected(bump_newest_changelog_heading, "does not match manifest version")

    def test_skill_without_frontmatter(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/SKILL.md", "---\nname: initialize-project", "name: initialize-project"), "Missing frontmatter")

    def test_skill_with_unsupported_frontmatter_field(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/SKILL.md", "name: initialize-project\n", "name: initialize-project\nallowed-tools: Bash\n"), "Unsupported frontmatter field")

    def test_skill_with_broken_path_reference(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/SKILL.md", "references/sources.md", "references/missing.md"), "Missing reference")

    def test_skill_with_broken_bare_filename_reference(self):
        self.assert_rejected(lambda root: (root / SKILL / "SKILL.md").write_text((root / SKILL / "SKILL.md").read_text(encoding="utf-8") + "\nSee `no-such-file.md`.\n", encoding="utf-8"), "Missing reference")

    def test_plugin_with_unexpected_component(self):
        def add_hooks(root):
            (root / PLUGIN / "hooks").mkdir()
            (root / PLUGIN / "hooks" / "hooks.json").write_text("{}\n", encoding="utf-8")
        self.assert_rejected(add_hooks, "Unexpected plugin component")

    def test_skill_template_with_invalid_yaml(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/templates/github/ISSUE_TEMPLATE/bug.yml", "name: Bug report", "name: Bug report\nbroken: [unclosed"), "Invalid YAML")

    def test_skill_form_label_missing_from_skill_catalog(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/templates/github/labels.json", '"name": "type:bug"', '"name": "type:other"'), "Issue form labels missing from labels.json")

    def test_skill_label_catalog_with_duplicate_name(self):
        self.assert_rejected(lambda root: edit(root, f"{SKILL}/templates/github/labels.json", '"name": "risk:low"', '"name": "risk:high"'), "Duplicate label")

    # The files below are required but not named in SKILL.md, so only the registered-file check can catch their absence.
    def test_missing_required_file_for_initialize_project(self):
        self.assert_rejected(lambda root: (root / SKILL / "templates/docs/roadmap.md").unlink(), "Missing skill artifact: initialize-project/templates/docs/roadmap.md")

    def test_missing_required_file_for_adopt_project(self):
        self.assert_rejected(lambda root: (root / ADOPT / "README.md").unlink(), "Missing skill artifact: adopt-project/README.md")

    # Files that SKILL.md names are rejected earlier, by the reference check. Each skill needs both paths covered.
    def test_adopt_project_with_missing_referenced_file(self):
        self.assert_rejected(lambda root: (root / ADOPT / "references/adoption-workflow.md").unlink(), "Missing reference: references/adoption-workflow.md")

    def test_adopt_project_with_missing_referenced_template(self):
        self.assert_rejected(lambda root: (root / ADOPT / "templates/adoption-plan.md").unlink(), "Missing reference: templates/adoption-plan.md")

    def test_unregistered_skill_directory(self):
        def add_stray_skill(root):
            stray = root / PLUGIN / "skills" / "stray-skill"
            stray.mkdir()
            (stray / "SKILL.md").write_text("---\nname: stray-skill\ndescription: A skill the validator does not know about.\n---\n\n# Stray\n", encoding="utf-8")
        self.assert_rejected(add_stray_skill, "do not match the skills registered in the validator")

    def test_registered_skill_removed(self):
        self.assert_rejected(lambda root: shutil.rmtree(root / ADOPT), "do not match the skills registered in the validator")

    def test_readme_not_documenting_a_skill(self):
        def drop_skill_from_readme(root):
            path = root / "README.md"
            path.write_text(path.read_text(encoding="utf-8").replace("`adopt-project`", "`adopt`"), encoding="utf-8")
        self.assert_rejected(drop_skill_from_readme, "README must document the adopt-project skill")

    def test_changelog_not_mentioning_a_skill(self):
        def drop_skill_from_changelog(root):
            path = root / "CHANGELOG.md"
            path.write_text(path.read_text(encoding="utf-8").replace("`adopt-project`", "`adopt`"), encoding="utf-8")
        self.assert_rejected(drop_skill_from_changelog, "CHANGELOG must mention the adopt-project skill")

    def test_missing_acceptance_scenarios_file(self):
        self.assert_rejected(lambda root: (root / "ACCEPTANCE.md").unlink(), "Missing repository file: ACCEPTANCE.md")

    def test_workflow_action_not_pinned_to_commit_sha(self):
        self.assert_rejected(lambda root: edit(root, WORKFLOW, "@3d3c42e5aac5ba805825da76410c181273ba90b1", "@v7"), "pinned to a full commit SHA")

    def test_workflow_with_privileged_trigger(self):
        self.assert_rejected(lambda root: edit(root, WORKFLOW, "  pull_request:\n", "  pull_request:\n  pull_request_target:\n"), "pull_request_target")

    def test_workflow_with_write_permission(self):
        self.assert_rejected(lambda root: edit(root, WORKFLOW, "  contents: read\n", "  contents: write\n"), "exactly contents: read")

    def test_workflow_referencing_missing_script(self):
        self.assert_rejected(lambda root: edit(root, WORKFLOW, "scripts/test_validate.py", "scripts/nope.py"), "references a missing file")

    def test_workflow_without_timeout(self):
        self.assert_rejected(lambda root: edit(root, WORKFLOW, "    timeout-minutes: 5\n", ""), "needs timeout-minutes")

    def test_issue_chooser_with_blank_issues(self):
        self.assert_rejected(lambda root: edit(root, CHOOSER, "blank_issues_enabled: false", "blank_issues_enabled: true"), "disable blank issues")

    def test_issue_chooser_link_to_another_repository(self):
        self.assert_rejected(lambda root: edit(root, CHOOSER, "ther12k/agentic-development-kit/discussions", "example/other/discussions"), "leaves this repository")

    def test_issue_chooser_without_private_security_report_link(self):
        self.assert_rejected(lambda root: edit(root, CHOOSER, "security/advisories/new", "security"), "private reporting")

    def test_issue_template_label_missing_from_repository_catalog(self):
        self.assert_rejected(lambda root: edit(root, ".github/ISSUE_TEMPLATE/bug.md", 'labels: ["type:bug"]', 'labels: ["nosuch"]'), "labels missing from .github/labels.json")

    def test_issue_template_without_label(self):
        self.assert_rejected(lambda root: edit(root, ".github/ISSUE_TEMPLATE/enhancement.md", 'labels: ["type:feature"]\n', ""), "Issue template declares no label")

    def test_feature_request_template_not_labeled_as_feature(self):
        self.assert_rejected(lambda root: edit(root, ".github/ISSUE_TEMPLATE/enhancement.md", 'labels: ["type:feature"]', 'labels: ["type:task"]'), "Bug reports and feature requests must be labeled")

    def test_repository_label_catalog_with_invalid_color(self):
        self.assert_rejected(lambda root: edit(root, ".github/labels.json", '"color": "1D76DB"', '"color": "blue"'), "Invalid label definition")

    def test_dependabot_without_github_actions_support(self):
        self.assert_rejected(lambda root: edit(root, ".github/dependabot.yml", "package-ecosystem: github-actions", "package-ecosystem: npm"), "Unsupported Dependabot ecosystem")

    def test_dependabot_with_unknown_commit_message_option(self):
        self.assert_rejected(lambda root: edit(root, ".github/dependabot.yml", "include: scope", "scope: deps"), "Invalid Dependabot commit-message options")

    def test_placeholder_owner_in_readme(self):
        self.assert_rejected(lambda root: edit(root, "README.md", "`ther12k/agentic-development-kit`", "`OWNER/agentic-development-kit`"), "Unresolved placeholder")

    def test_missing_license_file(self):
        self.assert_rejected(lambda root: (root / "LICENSE").unlink(), "Missing repository file: LICENSE")

    def test_altered_license_text(self):
        self.assert_rejected(lambda root: edit(root, "LICENSE", "Permission is hereby granted", "Permission is not hereby granted"), "not the expected MIT text")

    def test_manifest_license_disagreeing_with_license_file(self):
        self.assert_rejected(lambda root: edit(root, MANIFEST, '"license": "MIT"', '"license": "Apache-2.0"'), "does not match LICENSE")

    def test_broken_relative_link_in_documentation(self):
        self.assert_rejected(lambda root: edit(root, "README.md", "[SECURITY.md](SECURITY.md)", "[SECURITY.md](docs/nowhere.md)"), "Broken link")

    def test_trailing_whitespace(self):
        self.assert_rejected(lambda root: edit(root, "CONTRIBUTING.md", "# Contributing\n", "# Contributing \n"), "Trailing whitespace")

    def test_missing_final_newline(self):
        def strip_newline(root):
            path = root / "CHANGELOG.md"
            path.write_text(path.read_text(encoding="utf-8").rstrip("\n"), encoding="utf-8")
        self.assert_rejected(strip_newline, "Missing final newline")

    def test_carriage_returns(self):
        def to_crlf(root):
            path = root / "CHANGELOG.md"
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assert_rejected(to_crlf, "Expected LF line endings")

    def test_environment_file_in_package(self):
        def add_env(root):
            (root / ".env").write_text("API_KEY=not-a-real-value\n", encoding="utf-8")
        self.assert_rejected(add_env, "Environment file in package")

    def test_symlink_in_package(self):
        def add_symlink(root):
            (root / "shortcut.md").symlink_to("README.md")
        self.assert_rejected(add_symlink, "Unexpected symlink")


if __name__ == "__main__":
    unittest.main(verbosity=2)
