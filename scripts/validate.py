"""Static checks for this deliberately skills-only marketplace; not a runtime validator.

Usage: python3 scripts/validate.py
Requires Python 3.9+ and PyYAML (see scripts/requirements.txt).

Covers the catalog, plugin manifest, skill package, repository governance files,
workflows and dependency configuration. Nothing here runs ZCode, GitHub or a
generated project, so a pass is not evidence of runtime behavior.
"""
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: python3 -m pip install --require-hashes -r scripts/requirements.txt")

ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
NAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,127}")
VERSION = re.compile(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?")
ACTION_PIN = re.compile(r"[\w.-]+/[\w.-]+(?:/[\w.-]+)?@[0-9a-f]{40}")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
MANIFEST_KEYS = {"name", "version", "description", "license", "author", "homepage", "repository", "keywords"}
ENTRY_KEYS = {"name", "source", "description", "version", "displayName", "author", "category", "tags", "dependencies", "strict"}
CATEGORIES = {"developer-tools", "productivity", "utilities", "legal", "template", "finance", "other"}
REQUIRED_REPO_FILES = [
    "marketplace.json", "LICENSE", "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "RELEASING.md", "ACCEPTANCE.md",
 "SECURITY.md", "CODE_OF_CONDUCT.md", ".gitignore", ".editorconfig", ".gitattributes",
 ".github/pull_request_template.md", ".github/dependabot.yml", ".github/labels.json",
 ".github/ISSUE_TEMPLATE/config.yml", ".github/workflows/validate.yml",
]
# Every skill the plugin ships, with each file it needs. A new skill is registered here
# and documented in the README; the skill directories on disk must match this set exactly.
EXPECTED_SKILL_FILES = {
    "initialize-project": [
        "README.md", "references/acceptance.md", "references/discovery-design.md", "references/engineering-delivery.md",
        "references/github-workflow.md", "references/output-examples.md", "references/sources.md",
        "references/stack-selection.md", "templates/AGENTS.md", "templates/github/labels.json",
        "templates/github/pull_request_template.md", "templates/github/ISSUE_TEMPLATE/feature.yml",
        "templates/github/ISSUE_TEMPLATE/bug.yml", "templates/github/ISSUE_TEMPLATE/engineering.yml",
        "templates/docs/PRD.md", "templates/docs/ui-ux.md", "templates/docs/system-design.md",
        "templates/docs/deployment.md", "templates/docs/decisions.md", "templates/docs/roadmap.md",
        "templates/docs/foundation-report.md",
    ],
    "adopt-project": [
        "README.md", "references/adoption-workflow.md", "references/audit-and-baseline.md", "references/examples.md",
        "templates/adoption-issue.md", "templates/adoption-plan.md",
    ],
}
PLACEHOLDERS = re.compile(r"\bOWNER/|YOUR[-_ ]?USERNAME|\[YEAR\]|APPROVED COPYRIGHT HOLDER|LICENSE\.example|INSERT CONTACT METHOD")
MIT_BODY = ("Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated "
 "documentation files (the \"Software\"), to deal in the Software without restriction, including without limitation the rights "
 "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to "
 "whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission "
 "notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT "
 "WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A "
 "PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES "
 "OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE "
 "SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rel(path):
    return path.relative_to(ROOT).as_posix()


def squish(text):
    return " ".join(text.split())


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, f"Duplicate JSON key: {key}")
        out[key] = value
    return out


def read_text(path):
    try:
        return path.read_bytes().decode("utf-8")
    except OSError as exc:
        raise ValueError(f"Cannot read {rel(path)}: {exc.strerror}") from None
    except UnicodeDecodeError:
        raise ValueError(f"Not valid UTF-8: {rel(path)}") from None


def read_json(path):
    return json.loads(read_text(path), object_pairs_hook=unique_object)


def parse_yaml(text, label):
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        where = f" at line {mark.line + 1}, column {mark.column + 1}" if mark else ""
        raise ValueError(f"Invalid YAML in {label}{where}: {getattr(exc, 'problem', exc)}") from None


def load_yaml(path):
    return parse_yaml(read_text(path), rel(path))


def frontmatter(path):
    text = read_text(path)
    require(text.startswith("---\n"), f"Missing frontmatter: {rel(path)}")
    _, header, body = text.split("---", 2)
    data = parse_yaml(header, rel(path))
    require(isinstance(data, dict), f"Frontmatter is not a mapping: {rel(path)}")
    return data, body


def walk():
    for folder, dirnames, filenames in os.walk(ROOT, followlinks=False):
        dirnames[:] = sorted(name for name in dirnames if name not in IGNORED_DIRS)
        for name in dirnames + filenames:
            require(not (Path(folder) / name).is_symlink(), f"Unexpected symlink: {rel(Path(folder) / name)}")
        yield from (Path(folder) / name for name in sorted(filenames))


def check_text(paths):
    for path in paths:
        text = read_text(path)
        require(text.endswith("\n"), f"Missing final newline: {rel(path)}")
        require("\r" not in text and not text.startswith("\ufeff"), f"Expected LF line endings without BOM: {rel(path)}")
        require(not any(line != line.rstrip() for line in text.split("\n")), f"Trailing whitespace: {rel(path)}")
        require("\t" not in text, f"Tab character (use spaces): {rel(path)}")
        require(not re.search(r"^(<<<<<<<|>>>>>>>) ", text, re.M), f"Merge conflict marker: {rel(path)}")
        require(not any(part.startswith(".env") for part in path.parts), f"Environment file in package: {rel(path)}")


def check_links(paths):
    for path in paths:
        for target in LINK.findall(read_text(path)):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("#", "<")):
                continue
            require((path.parent / unquote(target.split("#")[0])).exists(), f"Broken link {target!r}: {rel(path)}")


def check_author(author):
    require(isinstance(author, dict) and str(author.get("name", "")).strip(), "Missing author name")


def check_catalog():
    catalog = read_json(ROOT / "marketplace.json")
    require(NAME.fullmatch(catalog["name"]), "Invalid marketplace name")
    entries = catalog["plugins"]
    require(isinstance(entries, list) and entries, "No plugins")
    seen = set()
    for entry in entries:
        name, version = entry["name"], entry["version"]
        require(NAME.fullmatch(name), "Invalid plugin name")
        require(name not in seen, f"Duplicate plugin: {name}")
        seen.add(name)
        require(VERSION.fullmatch(version), "Invalid version")
        extra = sorted(set(entry) - ENTRY_KEYS)
        require(not extra, f"Unrecognized marketplace entry field: {extra}")
        require(entry.get("category") in CATEGORIES, f"Invalid category: {entry.get('category')}")
        tags = entry.get("tags", [])
        require(isinstance(tags, list) and all(re.fullmatch(r"[a-z0-9-]+", tag) for tag in tags), "Invalid tags")
        require(str(entry.get("displayName", "")).strip(), "Missing displayName")
        check_author(entry.get("author"))
        source = entry["source"]  # this marketplace ships local plugins only
        require(isinstance(source, str) and not source.startswith("/"), "Plugin source must be a relative path")
        plugin = (ROOT / source).resolve()
        require(plugin.is_relative_to(ROOT / "plugins"), "Plugin source escapes plugins directory")
        yield entry, plugin


def check_plugin(entry, plugin):
    name, version = entry["name"], entry["version"]
    manifest = read_json(plugin / ".zcode-plugin/plugin.json")
    require(manifest["name"] == name and manifest["version"] == version, "Manifest/catalog mismatch")
    require(manifest.get("description") == entry["description"], "Manifest/catalog description mismatch")
    extra = sorted(set(manifest) - MANIFEST_KEYS)
    require(not extra, f"Unexpected manifest capability: {extra}")
    for key in ("license", "author", "repository"):
        require(key in manifest, f"Manifest is missing {key}")
    check_author(manifest["author"])
    repository = urlsplit(manifest["repository"])
    require(repository.scheme == "https" and repository.netloc == "github.com", "Manifest repository must be https://github.com/<owner>/<repo>")
    owner, repo_name, *rest = repository.path.strip("/").split("/")
    require(owner and repo_name and not rest, f"Invalid repository URL: {manifest['repository']}")
    return f"{owner}/{repo_name}", manifest["license"]


def check_license(license_id):
    text = squish(read_text(ROOT / "LICENSE"))
    require(MIT_BODY in text and re.search(r"Copyright \(c\) \d{4} \S", text), "LICENSE is not the expected MIT text")
    require(license_id == "MIT", f"Manifest license {license_id!r} does not match LICENSE")


def label_names(catalog):
    names = set()
    for group in catalog.values():
        for label in group:
            name = label["name"]
            require(name not in names, f"Duplicate label: {name}")
            require(0 < len(name) <= 50 and re.fullmatch(r"[0-9A-Fa-f]{6}", label["color"]), f"Invalid label definition: {name}")
            require(len(label.get("description", "")) <= 100, f"Label description over 100 characters: {name}")
            names.add(name)
    return names


def check_form(form, labels, label):
    require({"name", "description", "body"} <= set(form), f"Issue form needs name, description and body: {label}")
    ids = set()
    for item in form["body"]:
        if item.get("type") == "markdown":
            continue
        require(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,49}", str(item.get("id"))) and item["id"] not in ids, f"Invalid or duplicate issue form id: {label}")
        ids.add(item["id"])
        if item.get("type") == "dropdown":
            require(item.get("attributes", {}).get("options"), f"Dropdown without options: {label}")
    unknown = sorted(set(form.get("labels") or []) - labels)
    require(not unknown, f"Issue form labels missing from labels.json: {unknown}")


def check_skills(plugin, name, version):
    require({p.name for p in plugin.iterdir()} == {".zcode-plugin", "skills"}, "Unexpected plugin component")
    require({p.name for p in (plugin / ".zcode-plugin").iterdir()} == {"plugin.json"}, "Unexpected manifest file")
    skills = sorted((plugin / "skills").iterdir())
    require(skills and all(p.is_dir() for p in skills), "Missing or malformed skill directories")
    require({skill.name for skill in skills} == set(EXPECTED_SKILL_FILES), "Skills on disk do not match the skills registered in the validator")
    for skill in skills:
        front, body = frontmatter(skill / "SKILL.md")
        extra = sorted(set(front) - {"name", "description"})
        require(not extra, f"Unsupported frontmatter field in {skill.name}: {extra}")
        require(front.get("name") == skill.name and re.fullmatch(r"[a-z0-9-]+", skill.name), "Skill identity mismatch")
        require(isinstance(front.get("description"), str) and 0 < len(front["description"]) <= 1024, "Missing or oversized description")
        contents = [p for p in skill.rglob("*") if p.is_file()]
        by_name = {p.name for p in contents}
        for ref in re.findall(r"`((?:references|templates)/[^`]+)`", body):
            target = (skill / ref).resolve()
            require(target.is_relative_to(skill.resolve()) and target.exists(), f"Missing reference: {ref}")
        for ref in re.findall(r"`([a-z0-9-]+\.md)`", body):  # bare filenames must exist somewhere in the skill
            require(ref in by_name, f"Missing reference: {ref}")
        labels_file = skill / "templates/github/labels.json"
        labels = label_names(read_json(labels_file)) if labels_file.is_file() else set()
        for file in contents:
            require(file.suffix.lower() in {".md", ".yml", ".yaml", ".json"}, f"Unexpected skill file: {rel(file)}")
            if file.suffix == ".json":
                read_json(file)
            elif file.suffix.lower() == ".yml":
                check_form(load_yaml(file), labels, rel(file))
        check_links([p for p in contents if p.suffix == ".md"])
        for ref in EXPECTED_SKILL_FILES[skill.name]:
            require((skill / ref).is_file(), f"Missing skill artifact: {skill.name}/{ref}")
        print(f"PASS: {name}@{version}/{skill.name} static package checks")


def check_repository_files():
    for ref in REQUIRED_REPO_FILES:
        require((ROOT / ref).is_file(), f"Missing repository file: {ref}")


def check_repository(repo_id):
    base = f"https://github.com/{repo_id}"
    docs = [p for p in walk() if not p.is_relative_to(ROOT / "plugins") and not p.is_relative_to(ROOT / "scripts")]
    for path in docs:  # skill templates and the validator's own patterns may legitimately contain placeholders
        found = PLACEHOLDERS.search(read_text(path))
        if found:
            raise ValueError(f"Unresolved placeholder {found.group(0)!r}: {rel(path)}")
    readme = read_text(ROOT / "README.md")
    require(f"`{repo_id}`" in readme, "README must show the marketplace identifier as `owner/repo`")
    for skill in EXPECTED_SKILL_FILES:
        require(f"`{skill}`" in readme, f"README must document the {skill} skill")
    require(f"{base}/security/advisories/new" in read_text(ROOT / "SECURITY.md"), "SECURITY.md must link GitHub private vulnerability reporting")
    check_links([p for p in docs if p.suffix == ".md"])


def check_github(repo_id):
    base = f"https://github.com/{repo_id}"
    templates = ROOT / ".github" / "ISSUE_TEMPLATE"
    config = load_yaml(templates / "config.yml")
    require(config.get("blank_issues_enabled") is False, "Issue chooser must disable blank issues")
    urls = set()
    for link in config.get("contact_links") or []:
        require({"name", "url", "about"} <= set(link), "Issue chooser links need name, url and about")
        require(str(link["url"]).startswith(f"{base}/"), f"Issue chooser link leaves this repository: {link['url']}")
        urls.add(str(link["url"]))
    require(any(url.startswith(f"{base}/discussions") for url in urls), "Issue chooser must route usage questions to Discussions")
    require(f"{base}/security/advisories/new" in urls, "Issue chooser must route vulnerabilities to private reporting")
    labels = label_names(read_json(ROOT / ".github" / "labels.json"))
    applied = set()
    for template in sorted(templates.glob("*.md")):
        front, _ = frontmatter(template)
        require(len(str(front.get("name", ""))) > 3 and front.get("about"), f"Issue template needs name and about: {rel(template)}")
        declared = front.get("labels", [])
        declared = [declared] if isinstance(declared, str) else declared
        require(declared, f"Issue template declares no label: {rel(template)}")
        unknown = sorted(set(declared) - labels)
        require(not unknown, f"Issue template labels missing from .github/labels.json: {unknown} ({rel(template)})")
        applied.update(declared)
    require({"type:bug", "type:feature"} <= applied, "Bug reports and feature requests must be labeled automatically")
    for template in sorted(path for path in templates.glob("*.yml") if path.name != "config.yml"):
        check_form(load_yaml(template), labels, rel(template))
    return labels


def check_workflows():
    for workflow in sorted((ROOT / ".github" / "workflows").glob("*.y*ml")):
        doc = load_yaml(workflow)
        require(isinstance(doc, dict) and isinstance(doc.get("jobs"), dict), f"Workflow has no jobs: {rel(workflow)}")
        triggers = doc.get("on", doc.get(True))  # YAML 1.1 reads a bare `on` key as true
        triggers = set(triggers) if isinstance(triggers, (list, dict)) else {triggers}
        require("pull_request" in triggers, f"Workflow must run for pull requests: {rel(workflow)}")
        require("pull_request_target" not in triggers, f"pull_request_target must not be used: {rel(workflow)}")
        require(doc.get("permissions") == {"contents": "read"}, f"Workflow permissions must be exactly contents: read: {rel(workflow)}")
        for name, job in doc["jobs"].items():
            require(re.fullmatch(r"ubuntu-\d{2}\.\d{2}", str(job.get("runs-on", ""))), f"Job {name} must pin an Ubuntu runner image")
            require(isinstance(job.get("timeout-minutes"), int), f"Job {name} needs timeout-minutes")
            for step in job.get("steps", []):
                if "uses" in step:
                    require(str(step["uses"]).startswith("./") or ACTION_PIN.fullmatch(str(step["uses"])), f"Action must be pinned to a full commit SHA: {step['uses']}")
                for script in re.findall(r"\bscripts/[\w.-]+", " ".join(str(step[key]) for key in ("run", "uses") if step.get(key))):
                    require((ROOT / script).exists(), f"Workflow step references a missing file: {script}")


def check_dependabot(labels):
    doc = load_yaml(ROOT / ".github" / "dependabot.yml")
    updates = doc.get("updates")
    require(doc.get("version") == 2 and isinstance(updates, list) and updates, "Invalid dependabot.yml")
    ecosystems = set()
    for update in updates:
        ecosystem = update.get("package-ecosystem")
        require(ecosystem in {"github-actions", "pip"}, f"Unsupported Dependabot ecosystem: {ecosystem}")
        require(update.get("schedule", {}).get("interval"), f"Dependabot update lacks a schedule: {ecosystem}")
        message = update.get("commit-message") or {}
        require(set(message) <= {"prefix", "prefix-development", "include"} and message.get("include", "scope") == "scope", f"Invalid Dependabot commit-message options for {ecosystem}: {sorted(message)}")
        require((ROOT / str(update.get("directory", "")).lstrip("/")).is_dir(), f"Dependabot directory does not exist: {update.get('directory')}")
        unknown = sorted(set(update.get("labels") or []) - labels)
        require(not unknown, f"Dependabot labels missing from .github/labels.json: {unknown}")
        ecosystems.add(ecosystem)
    require("github-actions" in ecosystems, "Dependabot must update GitHub Actions")


def check_changelog(repo_id, version):
    text = read_text(ROOT / "CHANGELOG.md")
    headings = re.findall(r"^## \[([^\]]+)\]", text, re.M)
    released = [heading for heading in headings if heading != "Unreleased"]
    require(released and released[0] == version, f"CHANGELOG newest release {released[:1]} does not match manifest version {version}")
    require(f"[{version}]: https://github.com/{repo_id}/releases/tag/v{version}" in text, f"CHANGELOG lacks the release link for v{version}")
    for skill in EXPECTED_SKILL_FILES:
        require(f"`{skill}`" in text, f"CHANGELOG must mention the {skill} skill")


def main():
    check_text(walk())
    check_repository_files()
    for entry, plugin in check_catalog():
        repo_id, license_id = check_plugin(entry, plugin)
        version = entry["version"]
        check_license(license_id)
        check_skills(plugin, entry["name"], version)
    check_repository(repo_id)
    labels = check_github(repo_id)
    check_workflows()
    check_dependabot(labels)
    check_changelog(repo_id, version)
    print("PASS: repository governance, workflow and dependency files")
    print("Static validation complete; live client behavior is not verified.")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(f"FAIL: {exc}")
    except (AttributeError, IndexError, KeyError, TypeError) as exc:
        sys.exit(f"FAIL: malformed package structure ({type(exc).__name__}: {exc})")
