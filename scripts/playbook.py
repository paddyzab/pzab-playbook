#!/usr/bin/env python3
"""Local mount and validation helper for the pzab-playbook Antigravity plugin."""

import json
import os
import sys

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN_ROOT = os.path.join(REPO_DIR, "plugins", "pzab-playbook")
PLUGINS_ENTRY = "~/Projects/pzab-playbook/plugins"
GLOBAL_PLUGINS_JSON = os.path.expanduser("~/.gemini/config/plugins.json")
LEGACY_COPY = os.path.expanduser("~/.gemini/config/plugins/pzab-playbook")

ALLOWED_MANIFEST_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}


def install_local() -> int:
    os.makedirs(os.path.dirname(GLOBAL_PLUGINS_JSON), exist_ok=True)
    if os.path.exists(LEGACY_COPY):
        print(f"⚠️  Duplicate copy exists at {LEGACY_COPY}. Remove it to avoid silent plugin collision:")
        print(f"    rm -rf {LEGACY_COPY}")

    data = {}
    if os.path.exists(GLOBAL_PLUGINS_JSON):
        with open(GLOBAL_PLUGINS_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)

    entries = data.setdefault("entries", [])
    if not any(isinstance(e, dict) and e.get("path") == PLUGINS_ENTRY for e in entries):
        entries.append({"path": PLUGINS_ENTRY})

    with open(GLOBAL_PLUGINS_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

    print(f"✅ Mounted {PLUGINS_ENTRY} live in {GLOBAL_PLUGINS_JSON}")
    return 0


def validate() -> int:
    manifest_path = os.path.join(PLUGIN_ROOT, "plugin.json")
    if not os.path.isfile(manifest_path):
        raise SystemExit(f"❌ Missing manifest: {manifest_path}")

    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    extra = set(manifest.keys()) - ALLOWED_MANIFEST_FIELDS
    if extra:
        raise SystemExit(f"❌ Unknown top-level plugin.json fields: {sorted(extra)}")
    if manifest.get("name") != "pzab-playbook":
        raise SystemExit(f"❌ plugin.json name must be 'pzab-playbook', got {manifest.get('name')!r}")

    logo = manifest.get("logo")
    if logo and not os.path.isfile(os.path.join(PLUGIN_ROOT, logo)):
        raise SystemExit(f"❌ Missing logo file: {logo}")

    rules_file = os.path.join(PLUGIN_ROOT, "rules", "AGENTS.md")
    if not os.path.isfile(rules_file):
        raise SystemExit(f"❌ Missing rules file: {rules_file}")

    skills_dir = os.path.join(PLUGIN_ROOT, "skills")
    skills = sorted(
        d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d))
    )
    if not skills:
        raise SystemExit("❌ No skills found under skills/")

    for skill in skills:
        sp = os.path.join(skills_dir, skill, "SKILL.md")
        if not os.path.isfile(sp):
            raise SystemExit(f"❌ Missing {sp}")
        with open(sp, "r", encoding="utf-8") as f:
            head = f.read(800)
        if not (head.startswith("---\n") and "\nname:" in head and "\ndescription:" in head):
            raise SystemExit(f"❌ Invalid YAML frontmatter in {sp}")

    if os.path.exists(LEGACY_COPY):
        raise SystemExit(
            f"❌ Duplicate standalone copy found at {LEGACY_COPY} (remove to avoid silent name collision)"
        )

    if os.path.exists(GLOBAL_PLUGINS_JSON):
        with open(GLOBAL_PLUGINS_JSON, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        mounted = any(
            isinstance(e, dict) and e.get("path") == PLUGINS_ENTRY
            for e in cfg.get("entries", [])
        )
        mount_note = "mounted live" if mounted else "NOT mounted yet (run make install-local)"
    else:
        mount_note = "NOT mounted yet (run make install-local)"

    print(
        f"✅ Validated pzab-playbook v{manifest.get('version', '0.0.0')} "
        f"({len(skills)} skills: {', '.join(skills)}) · {mount_note}"
    )
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "install-local":
        return install_local()
    if cmd == "validate":
        return validate()
    print("Usage: playbook.py [install-local|validate]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
