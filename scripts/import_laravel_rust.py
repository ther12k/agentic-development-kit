"""Deterministic importer for the pinned Laravel Rust skill profile.

Usage:
    python3 scripts/import_laravel_rust.py            # regenerate from the lock's pin
    python3 scripts/import_laravel_rust.py --verify    # offline copy-versus-lock check
    python3 scripts/import_laravel_rust.py --authenticate  # compare against the pinned upstream Git objects

The canonical source is a published commit of the standalone repository named in
`vendor/laravel-rust-stack.lock.json`. The generated copy is never edited by
hand: this tool rewrites it from Git blobs of that exact commit. `--verify` and
`--authenticate` are separate checks on purpose: the first can be satisfied by
coordinated edits to both the copy and the lock, the second reads the approved
upstream objects and fails closed when they are unavailable.

Requires Python 3.9+, Git and network access for the default and `--authenticate`
modes. `--verify` is offline. No upstream script or dependency is executed.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "vendor" / "laravel-rust-stack.lock.json"
PACKAGE = Path("plugins/agentic-development")
LICENSE = PACKAGE / "LARAVEL-RUST-LICENSE"
COMMIT = re.compile(r"[0-9a-f]{40}")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_BLOB = 1024 * 1024
SKILL_FILES = {".md", ".yml", ".yaml", ".json"}


class ImportFailure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ImportFailure(message)


def git(*args, cwd):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True)
    require(result.returncode == 0, f"git {' '.join(args[:3])} failed")
    return result.stdout


def quiet_git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True)


def load_lock(allow_empty=False):
    try:
        raw = LOCK.read_bytes()
    except OSError as exc:
        raise ImportFailure(f"Cannot read {LOCK.relative_to(ROOT).as_posix()}: {exc.strerror}") from None
    try:
        lock = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ImportFailure(f"Lock is not valid JSON: {exc.msg}") from None
    require(isinstance(lock, dict) and lock.get("schema") == 1, "Unsupported lock schema")
    for key in ("repository", "commit", "sourcePath", "destinationPath", "kitVersion", "license"):
        require(lock.get(key), f"Lock is missing {key}")
    match = re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git", lock["repository"])
    require(match, "Lock repository must be a pinned https GitHub clone URL")
    require(COMMIT.fullmatch(lock["commit"]), "Lock commit must be a full 40-character SHA")
    for key, expected in (("sourcePath", "skills/laravel-rust-stack"), ("destinationPath", PACKAGE.as_posix() + "/skills/laravel-rust-stack")):
        require(lock[key] == expected, f"Lock {key} must be {expected}")
    require(re.fullmatch(r"\d+\.\d+\.\d+", lock["kitVersion"]), "Lock kitVersion is not a semantic version")
    licenses = lock["license"]
    require(isinstance(licenses, dict) and licenses.get("spdx") == "MIT", "Lock license must record SPDX MIT")
    require(licenses.get("path") == LICENSE.as_posix(), f"Lock license path must be {LICENSE.as_posix()}")
    files = lock.get("files")
    require(isinstance(files, list) and (files or allow_empty), "Lock has no file inventory")
    seen = set()
    for entry in files:
        require(isinstance(entry, dict), "Lock file entry is not an object")
        path, length, digest = entry.get("path"), entry.get("bytes"), entry.get("sha256")
        parts = PurePosixPath(path).parts if isinstance(path, str) else ()
        require(re.fullmatch(r"[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)*", path or ""), f"Invalid locked path: {path!r}")
        require(all(part not in {".", ".."} for part in parts) and path == PurePosixPath(path).as_posix(), f"Unsafe locked path: {path}")
        require(isinstance(length, int) and 0 < length <= MAX_BLOB, f"Invalid byte length for {path}")
        require(SHA256.fullmatch(digest or ""), f"Invalid SHA-256 for {path}")
        require(PurePosixPath(path).suffix.lower() in SKILL_FILES, f"Disallowed vendored file type: {path}")
        require(path not in seen, f"Duplicate locked path: {path}")
        seen.add(path)
    require([entry["path"] for entry in files] == sorted(seen, key=lambda p: p.encode()), "Lock inventory is not path-sorted")
    return lock, {entry["path"]: entry for entry in files}


def fetch(repository, commit, folder):
    """Fetch exactly one commit into an empty repository and verify its identity."""
    git("init", "--quiet", cwd=folder)
    git("remote", "add", "origin", repository, cwd=folder)
    result = quiet_git("fetch", "--quiet", "--no-tags", "--depth=1", "origin", commit, cwd=folder)
    require(result.returncode == 0, "The pinned commit could not be fetched from the canonical repository")
    git("update-ref", "refs/import/pin", commit, cwd=folder)
    require(git("rev-parse", "refs/import/pin", cwd=folder).decode().strip() == commit, "Fetched revision does not match the approved pin")
    require(git("cat-file", "-t", commit, cwd=folder).decode().strip() == "commit", "Pinned object is not a commit")


def read_tree(repository, commit, source):
    """Inventory the approved subtree from Git tree objects without checkout."""
    listing = git("ls-tree", "-r", "-z", "--full-tree", commit, "--", source, cwd=repository).split(b"\0")
    entries = {}
    for record in listing:
        if not record:
            continue
        meta, _, path = record.partition(b"\t")
        mode, kind, sha = meta.decode().split()
        path = path.decode()
        relative = path[len(source) + 1:]
        require(path.startswith(source + "/"), f"Unexpected tree entry outside the source subtree: {path}")
        require(mode == "100644" and kind == "blob", f"Rejected non-regular tree entry: {path} ({mode} {kind})")
        require(PurePosixPath(relative).suffix.lower() in SKILL_FILES, f"Disallowed vendored file type: {relative}")
        require(relative not in entries, f"Path collision: {relative}")
        entries[relative] = sha
    require(entries, f"No files found under {source}")
    require(sorted(entries) == sorted(entries, key=lambda p: p.encode()), "Tree inventory is not path-sorted")
    return entries


def read_blob(repository, commit, path):
    blob = git("cat-file", "-p", f"{commit}:{path}", cwd=repository)
    require(0 < len(blob) <= MAX_BLOB, f"Unexpected blob size: {path}")
    return blob


def inventory(repository, commit, lock, expected):
    """Return the deterministic file inventory for the approved pin."""
    tree = read_tree(repository, commit, lock["sourcePath"])
    require(set(tree) == set(expected), "The approved subtree no longer matches the lock inventory")
    files = []
    for path in sorted(tree, key=lambda p: p.encode()):
        blob = read_blob(repository, commit, f"{lock['sourcePath']}/{path}")
        entry = {"path": path, "bytes": len(blob), "sha256": hashlib.sha256(blob).hexdigest()}
        require({key: expected[path][key] for key in entry} == entry, f"Lock entry differs from the approved object: {path}")
        files.append(entry)
    license_blob = read_blob(repository, commit, "LICENSE")
    license_entry = {
        "path": lock["license"]["path"],
        "bytes": len(license_blob),
        "sha256": hashlib.sha256(license_blob).hexdigest(),
    }
    require(lock["license"].get("bytes") == license_entry["bytes"] and lock["license"].get("sha256") == license_entry["sha256"], "Locked license metadata differs from the approved object")
    return files, license_entry, license_blob


def copy_bytes(target, blob):
    target.parent.mkdir(parents=True, exist_ok=True)
    require(not target.is_symlink(), f"Refusing to write through a symlink: {target}")
    target.write_bytes(blob)


def remove_generated(destination, license_path):
    for path in (destination, license_path):
        if path.is_symlink():
            raise ImportFailure(f"Refusing to replace a symlink: {path}")
    if destination.exists():
        shutil.rmtree(destination)
    if license_path.exists():
        license_path.unlink()


def local_inventory(destination, license_path):
    """Inventory only the regular generated files, rejecting anything unexpected."""
    found = {}
    for path in sorted(destination.rglob("*")):
        require(not path.is_symlink(), f"Generated copy contains a symlink: {path.name}")
        if path.is_dir():
            continue
        require(path.suffix.lower() in SKILL_FILES, f"Unexpected generated file type: {path.name}")
        require(path.is_file(), f"Unexpected generated entry: {path.name}")
        found[path.relative_to(destination).as_posix()] = path.read_bytes()
    require(license_path.is_file() and not license_path.is_symlink(), "Generated license file is missing")
    return found, license_path.read_bytes()


def verify_offline(lock, expected):
    destination = ROOT / lock["destinationPath"]
    license_path = ROOT / lock["license"]["path"]
    found, license_blob = local_inventory(destination, license_path)
    problems = []
    for path in expected:
        if path not in found:
            problems.append(f"missing: {path}")
    for path, blob in found.items():
        entry = expected.get(path)
        if entry is None:
            problems.append(f"unexpected: {path}")
        elif len(blob) != entry["bytes"] or hashlib.sha256(blob).hexdigest() != entry["sha256"]:
            problems.append(f"modified: {path}")
    if len(license_blob) != lock["license"]["bytes"] or hashlib.sha256(license_blob).hexdigest() != lock["license"]["sha256"]:
        problems.append(f"modified license: {lock['license']['path']}")
    require(not problems, "Offline copy-versus-lock check failed — " + "; ".join(problems[:5]))
    return len(found)


def authenticate(lock, expected):
    """Compare the generated copy with the exact pinned upstream Git objects."""
    with tempfile.TemporaryDirectory() as folder:
        repository = Path(folder)
        try:
            fetch(lock["repository"], lock["commit"], repository)
        except ImportFailure as exc:
            raise ImportFailure(f"Upstream authenticity unavailable: {exc}") from None
        files, _, _ = inventory(repository, lock["commit"], lock, expected)
    return len(files)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Deterministic importer for the pinned Laravel Rust skill profile.")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--verify", action="store_true", help="offline copy-versus-lock check")
    modes.add_argument("--authenticate", action="store_true", help="compare with the pinned upstream Git objects")
    modes.add_argument("--write-lock", action="store_true", help="recompute the inventory for the commit already named in the lock")
    parser.add_argument("--repository", help=argparse.SUPPRESS)  # tests point this at a local fixture
    args = parser.parse_args(argv)
    lock, expected = load_lock(allow_empty=args.write_lock)
    if args.verify:
        count = verify_offline(lock, expected)
        print(f"PASS: offline copy matches the lock ({count} files, license) at {lock['commit']}")
        return
    source = args.repository or lock["repository"]
    with tempfile.TemporaryDirectory() as folder:
        repository = Path(folder)
        fetch(source, lock["commit"], repository)
        if args.write_lock:
            tree = read_tree(repository, lock["commit"], lock["sourcePath"])
            files = []
            for path in sorted(tree, key=lambda p: p.encode()):
                blob = read_blob(repository, lock["commit"], f"{lock['sourcePath']}/{path}")
                files.append({"path": path, "bytes": len(blob), "sha256": hashlib.sha256(blob).hexdigest()})
            license_blob = read_blob(repository, lock["commit"], "LICENSE")
            lock["files"] = files
            lock["license"]["bytes"] = len(license_blob)
            lock["license"]["sha256"] = hashlib.sha256(license_blob).hexdigest()
            LOCK.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            print(f"Wrote {LOCK.relative_to(ROOT).as_posix()} for {lock['commit']} ({len(files)} files). Review the pin and inventory together.")
            return
        files, license_entry, license_blob = inventory(repository, lock["commit"], lock, expected)
        if args.authenticate:
            destination = ROOT / lock["destinationPath"]
            license_path = ROOT / lock["license"]["path"]
            found, license_copy = local_inventory(destination, license_path)
            require(all(found.get(entry["path"]) is not None for entry in files), "Generated copy is incomplete; run the importer")
            mismatches = [entry["path"] for entry in files if hashlib.sha256(found[entry["path"]]).hexdigest() != entry["sha256"]]
            require(not mismatches and hashlib.sha256(license_copy).hexdigest() == license_entry["sha256"], "Generated copy differs from the approved upstream objects")
            print(f"PASS: generated copy matches the pinned upstream objects at {lock['commit']}")
            return
        destination = ROOT / lock["destinationPath"]
        license_path = ROOT / lock["license"]["path"]
        remove_generated(destination, license_path)
        for entry in files:
            copy_bytes(destination / entry["path"], read_blob(repository, lock["commit"], f"{lock['sourcePath']}/{entry['path']}"))
        copy_bytes(license_path, license_blob)
        count = verify_offline(lock, expected)
        print(f"Generated {count} skill files and the license from {lock['commit']} (Kit {lock['kitVersion']}).")


if __name__ == "__main__":
    try:
        main()
    except ImportFailure as exc:
        sys.exit(f"FAIL: {exc}")
