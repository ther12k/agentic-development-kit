"""Regression tests for scripts/import_laravel_rust.py.

Usage: python3 scripts/test_import_laravel_rust.py

Two groups, both against disposable copies of this repository:

- Containment: a symlinked ancestor, a symlinked generated file and a symlinked
  lock directory must stop the importer before it deletes or writes anything.
  Sentinel files outside the Kit workspace are checked for unchanged bytes.
- Authenticity: `--authenticate` must reject extra, missing, modified and
  coordinated copy-plus-lock edits. The upstream is a local synthetic Git
  fixture, so no network access and no untrusted code are involved.

The synthetic fixture supplies its own inventory; the repository's real lock and
the canonical standalone repository are never modified.
"""
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED = shutil.ignore_patterns(".git", "__pycache__", ".venv")
PROFILE = "plugins/agentic-development/skills/laravel-rust-stack"
LICENSE = "plugins/agentic-development/LARAVEL-RUST-LICENSE"
LOCK = "vendor/laravel-rust-stack.lock.json"
SYNTHETIC_SKILL = "---\nname: laravel-rust-stack\ndescription: Synthetic fixture.\n---\n# Synthetic\n"


def run_git(folder, *args):
    result = subprocess.run(
        ["git", "-C", str(folder), *args],
        capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin", "GIT_AUTHOR_NAME": "Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
             "GIT_COMMITTER_NAME": "Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
             "HOME": str(folder)},
    )
    if result.returncode != 0:
        raise AssertionError(f"fixture git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def build_source(folder):
    """Create a local Git repository shaped like the canonical standalone project."""
    source = folder / "source"
    source.mkdir()
    files = {
        "skills/laravel-rust-stack/SKILL.md": SYNTHETIC_SKILL,
        "skills/laravel-rust-stack/README.md": "# Synthetic profile\n",
        "skills/laravel-rust-stack/references/example.md": "# Example reference\n",
        "LICENSE": "MIT License\n\nCopyright (c) 2026 ther12k\n",
    }
    for name, text in files.items():
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    run_git(source, "init", "--quiet", "--template=", ".")
    run_git(source, "add", "-A")
    run_git(source, "commit", "--quiet", "-m", "fixture")
    commit = run_git(source, "rev-parse", "HEAD")
    return source, commit


def copy_kit(folder):
    root = folder / "kit"
    shutil.copytree(ROOT, root, ignore=IGNORED, symlinks=True)
    return root


def import_module(root, name):
    """Load the importer from a disposable copy so its ROOT points at that copy."""
    spec = importlib.util.spec_from_file_location(name, root / "scripts" / "import_laravel_rust.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def stage_synthetic(root, source, commit):
    """Replace the copied Kit's generated profile, license and lock with the fixture's."""
    profile = root / PROFILE
    if profile.exists():
        shutil.rmtree(profile)
    shutil.copytree(source / "skills/laravel-rust-stack", profile)
    shutil.copyfile(source / "LICENSE", root / LICENSE)
    files = []
    for path in sorted(profile.rglob("*"), key=lambda p: p.relative_to(profile).as_posix().encode()):
        if path.is_file():
            data = path.read_bytes()
            files.append({"path": path.relative_to(profile).as_posix(), "bytes": len(data),
                          "sha256": hashlib.sha256(data).hexdigest()})
    license_blob = (root / LICENSE).read_bytes()
    return {
        "schema": 1,
        "repository": str(source),
        "commit": commit,
        "sourcePath": "skills/laravel-rust-stack",
        "destinationPath": PROFILE,
        "kitVersion": json.loads((root / "plugins/agentic-development/.zcode-plugin/plugin.json").read_text())["version"],
        "license": {"spdx": "MIT", "path": LICENSE, "bytes": len(license_blob),
                    "sha256": hashlib.sha256(license_blob).hexdigest()},
        "files": files,
    }


class GenerationTests(unittest.TestCase):
    """Full-CLI positive paths: fresh generation, regeneration and the documented sequence.

    The lock keeps the canonical GitHub URL so it passes lock validation; the test-only
    `--repository` hook points the fetch at a local synthetic Git source instead.
    """

    CANONICAL = "https://github.com/ther12k/laravel-rust-agentic-development.git"

    def fixture(self, folder):
        folder = Path(folder)
        root = copy_kit(folder)
        source, commit = build_source(folder)
        lock = stage_synthetic(root, source, commit)
        lock["repository"] = self.CANONICAL
        return root, source, lock

    def write_lock(self, root, lock):
        (root / LOCK).write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def cli(self, root, *args):
        return subprocess.run(
            [sys.executable, str(root / "scripts" / "import_laravel_rust.py"), *args],
            capture_output=True, text=True,
        )

    def snapshot(self, root):
        files = {}
        for base in (root / PROFILE,):
            for path in sorted(base.rglob("*")):
                if path.is_file():
                    data = path.read_bytes()
                    files[path.relative_to(root / PROFILE).as_posix()] = hashlib.sha256(data).hexdigest()
        license_blob = (root / LICENSE).read_bytes()
        files["<license>"] = hashlib.sha256(license_blob).hexdigest()
        return files

    def test_fresh_generation_without_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            root, source, lock = self.fixture(folder)
            self.write_lock(root, lock)
            shutil.rmtree(root / PROFILE)
            (root / LICENSE).unlink()
            result = self.cli(root, "--repository", str(source))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Generated 3 skill files and the license", result.stdout)
            self.assertEqual(
                sorted(p.relative_to(root / PROFILE).as_posix() for p in (root / PROFILE).rglob("*") if p.is_file()),
                ["README.md", "SKILL.md", "references/example.md"],
            )
            self.assertTrue((root / LICENSE).is_file())
            verify = self.cli(root, "--verify")
            self.assertEqual(verify.returncode, 0, verify.stderr)

    def test_regeneration_of_correct_copy_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as folder:
            root, source, lock = self.fixture(folder)
            self.write_lock(root, lock)
            before = self.snapshot(root)
            result = self.cli(root, "--repository", str(source))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Generated 3 skill files and the license", result.stdout)
            self.assertEqual(self.snapshot(root), before, "regeneration changed bytes")

    def test_write_lock_then_generate_sequence(self):
        with tempfile.TemporaryDirectory() as folder:
            root, source, lock = self.fixture(folder)
            lock["files"] = []
            lock["license"]["bytes"] = 0
            lock["license"]["sha256"] = ""
            self.write_lock(root, lock)
            shutil.rmtree(root / PROFILE)
            (root / LICENSE).unlink()
            written = self.cli(root, "--write-lock", "--repository", str(source))
            self.assertEqual(written.returncode, 0, written.stderr)
            self.assertIn("Wrote vendor/laravel-rust-stack.lock.json", written.stdout)
            reloaded = json.loads((root / LOCK).read_text(encoding="utf-8"))
            self.assertEqual([entry["path"] for entry in reloaded["files"]], ["README.md", "SKILL.md", "references/example.md"])
            generated = self.cli(root, "--repository", str(source))
            self.assertEqual(generated.returncode, 0, generated.stderr)
            self.assertIn("Generated 3 skill files and the license", generated.stdout)
            verified = self.cli(root, "--verify")
            self.assertEqual(verified.returncode, 0, verified.stderr)
            authenticated = self.cli(root, "--authenticate", "--repository", str(source))
            self.assertEqual(authenticated.returncode, 0, authenticated.stderr)
            self.assertIn("PASS: generated copy matches the pinned upstream objects", authenticated.stdout)


class ContainmentTests(unittest.TestCase):
    """A symlinked path must fail closed before any deletion or write."""

    def sentinel(self, folder):
        outside = folder / "outside"
        outside.mkdir()
        marker = outside / "sentinel.txt"
        marker.write_bytes(b"test-owned sentinel\n")
        return outside, marker

    def assert_blocked(self, root, message):
        for args in (["--verify"], []):
            result = subprocess.run(
                [sys.executable, str(root / "scripts" / "import_laravel_rust.py"), *args,
                 "--repository", str(root.parent / "unreachable")],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0, f"importer accepted a symlinked path in mode {args}")
            self.assertIn(message, result.stderr)

    def test_symlinked_plugins_ancestor(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            root = copy_kit(folder)
            outside, marker = self.sentinel(folder)
            (outside / "plugins").mkdir()
            (outside / "plugins" / "keep.md").write_bytes(b"keep\n")
            shutil.move(str(root / "plugins"), str(folder / "real-plugins"))
            (root / "plugins").symlink_to(outside / "plugins", target_is_directory=True)
            self.assert_blocked(root, "refuses a symbolic link in its root")
            self.assertEqual(marker.read_bytes(), b"test-owned sentinel\n")
            self.assertEqual((outside / "plugins" / "keep.md").read_bytes(), b"keep\n")
            self.assertEqual(list((outside / "plugins").iterdir()), [outside / "plugins" / "keep.md"])

    def test_symlinked_distributed_license(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            root = copy_kit(folder)
            outside, marker = self.sentinel(folder)
            target = outside / "license-target"
            target.write_bytes(b"outside license target\n")
            license_path = root / LICENSE
            license_path.unlink()
            license_path.symlink_to(target)
            self.assert_blocked(root, "refuses a symbolic link")
            self.assertEqual(target.read_bytes(), b"outside license target\n")
            self.assertEqual(marker.read_bytes(), b"test-owned sentinel\n")

    def test_symlinked_lock_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            root = copy_kit(folder)
            outside, marker = self.sentinel(folder)
            (outside / "vendor").mkdir()
            shutil.copyfile(root / LOCK, outside / "vendor" / Path(LOCK).name)
            shutil.rmtree(root / "vendor")
            (root / "vendor").symlink_to(outside / "vendor", target_is_directory=True)
            result = subprocess.run(
                [sys.executable, str(root / "scripts" / "import_laravel_rust.py"), "--write-lock",
                 "--repository", str(root.parent / "unreachable")],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0, "write-lock accepted a symlinked lock directory")
            self.assertIn("Provenance lock refuses a symbolic link in its root", result.stderr)
            self.assertEqual(sorted(path.name for path in (outside / "vendor").iterdir()), [Path(LOCK).name])
            self.assertEqual(marker.read_bytes(), b"test-owned sentinel\n")

    def test_symlinked_generated_file(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            root = copy_kit(folder)
            outside, marker = self.sentinel(folder)
            target = outside / "skill-target.md"
            target.write_bytes(b"outside target\n")
            generated = root / PROFILE / "references" / "framework.md"
            generated.unlink()
            generated.symlink_to(target)
            self.assert_blocked(root, "Generated copy contains a symlink")
            self.assertEqual(target.read_bytes(), b"outside target\n")
            self.assertEqual(marker.read_bytes(), b"test-owned sentinel\n")


class AuthenticityTests(unittest.TestCase):
    """`--authenticate` compares the complete actual inventory with the approved one."""

    def fixture(self, folder):
        folder = Path(folder)
        root = copy_kit(folder)
        source, commit = build_source(folder)
        lock = stage_synthetic(root, source, commit)
        return root, source, lock

    def authenticate(self, root, module_name, lock):
        module = import_module(root, module_name)
        expected = {entry["path"]: entry for entry in lock["files"]}
        module.authenticate_pin(Path(lock["repository"]), lock, expected)
        return module

    def assert_auth_fails(self, root, lock, module_name, message):
        with self.assertRaises(Exception) as caught:
            self.authenticate(root, module_name, lock)
        self.assertIn(message, str(caught.exception))

    def test_unchanged_copy_authenticates(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            module = self.authenticate(root, "importer_ok", lock)
            self.assertEqual(len(lock["files"]), 3)
            self.assertTrue(module.ROOT.is_relative_to(Path(folder)))

    def test_extra_file_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            (root / PROFILE / "references" / "extra.md").write_text("# Extra\n", encoding="utf-8")
            self.assert_auth_fails(root, lock, "importer_extra", "unexpected: references/extra.md")

    def test_missing_file_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            (root / PROFILE / "references" / "example.md").unlink()
            self.assert_auth_fails(root, lock, "importer_missing", "missing: references/example.md")

    def test_modified_file_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            (root / PROFILE / "SKILL.md").write_text("# Replaced guidance\n", encoding="utf-8")
            self.assert_auth_fails(root, lock, "importer_modified", "modified: SKILL.md")

    def test_coordinated_copy_and_lock_edit_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            target = root / PROFILE / "SKILL.md"
            target.write_text("# Rewritten in both places\n", encoding="utf-8")
            data = target.read_bytes()
            entry = next(item for item in lock["files"] if item["path"] == "SKILL.md")
            entry["bytes"], entry["sha256"] = len(data), hashlib.sha256(data).hexdigest()
            self.assert_auth_fails(root, lock, "importer_coordinated", "Lock entry differs from the approved object")

    def test_missing_or_changed_license_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root, _, lock = self.fixture(folder)
            (root / LICENSE).write_text("MIT License\n", encoding="utf-8")
            self.assert_auth_fails(root, lock, "importer_license", "Distributed license differs from the approved upstream license")

    def test_unreachable_upstream_fails_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            root, _, lock = self.fixture(folder)
            lock = dict(lock, repository=str(folder / "unreachable"))
            with self.assertRaises(Exception) as caught:
                self.authenticate(root, "importer_unreachable", lock)
            self.assertIn("could not be fetched", str(caught.exception))

    def test_unmodified_repository_verifies_offline(self):
        with tempfile.TemporaryDirectory() as folder:
            root = copy_kit(Path(folder))
            result = subprocess.run(
                [sys.executable, str(root / "scripts" / "import_laravel_rust.py"), "--verify"],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("PASS: offline copy matches the lock", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
