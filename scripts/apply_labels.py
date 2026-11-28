"""Reconcile .github/labels.json with a GitHub repository. Dry run by default.

Usage: python3 scripts/apply_labels.py OWNER/REPO [--apply]
Requires the GitHub CLI (gh) authenticated with a token that can manage labels.
Creates missing labels and corrects color or description for existing ones.
Never renames or deletes labels, so unrelated labels are left alone.
"""
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

LABELS = Path(__file__).resolve().parents[1] / ".github" / "labels.json"


def gh(endpoint, method="GET", body=None):
    args = ["gh", "api", "-X", method, endpoint]
    if body is not None:
        args += ["--input", "-"]
    result = subprocess.run(args, input=None if body is None else json.dumps(body), capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"gh api {method} {endpoint} failed:\n{result.stderr.strip()}")
    return json.loads(result.stdout) if result.stdout.strip() else None


def differences(wanted, existing):
    """Yield (method, endpoint, body) for every catalog label that does not match the repository."""
    for name, label in sorted(wanted.items()):
        current = existing.get(name)
        if current is None:
            yield "POST", "labels", {"name": name, "color": label["color"], "description": label["description"]}
        elif (current["color"].upper(), current.get("description") or "") != (label["color"].upper(), label["description"]):
            yield "PATCH", f"labels/{quote(name, safe='')}", {"new_name": name, "color": label["color"], "description": label["description"]}


def describe(changes):
    """One line per planned change. Update bodies carry the name as `new_name`."""
    return [f"{method:5} {body.get('new_name', body.get('name'))}" for method, _, body in changes]


def main():
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]
    if len(args) != 1 or args[0].count("/") != 1:
        sys.exit(__doc__)
    repo = args[0]
    catalog = json.loads(LABELS.read_text(encoding="utf-8"))
    wanted = {label["name"]: label for group in catalog.values() for label in group}
    prefix = f"repos/{repo}/"
    changes = list(differences(wanted, {label["name"]: label for label in gh(prefix + "labels?per_page=100")}))
    for line in describe(changes):
        print(line)
    if not changes:
        print(f"{repo}: all {len(wanted)} catalog labels already match")
    elif "--apply" not in sys.argv:
        print(f"Dry run: {len(changes)} change(s) pending. Re-run with --apply to write them.")
        return
    else:
        for method, endpoint, body in changes:
            gh(prefix + endpoint, method, body)
        remaining = list(differences(wanted, {label["name"]: label for label in gh(prefix + "labels?per_page=100")}))
        if remaining:
            sys.exit(f"{repo}: {len(remaining)} label(s) still differ after applying")
        print(f"Applied {len(changes)} change(s); all {len(wanted)} catalog labels verified on {repo}")


if __name__ == "__main__":
    main()
