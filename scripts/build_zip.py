"""Rebuild dist/delightex-nova.zip from the plugin's skill folder and run basic checks.

Usage: python scripts/build_zip.py
"""
import json
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "plugins" / "delightex-nova" / "skills" / "delightex-nova"
ZIP_PATH = ROOT / "dist" / "delightex-nova.zip"
MAX_DESCRIPTION = 200  # claude.ai upload limit

errors = []

skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
front = re.match(r"^---\n(.*?)\n---\n", skill_md, re.S)
if not front:
    errors.append("SKILL.md has no YAML frontmatter")
else:
    fields = dict(line.split(":", 1) for line in front.group(1).splitlines() if ":" in line)
    name = fields.get("name", "").strip()
    desc = fields.get("description", "").strip()
    if name != SKILL_DIR.name:
        errors.append(f"skill name '{name}' must match folder '{SKILL_DIR.name}'")
    if len(desc) > MAX_DESCRIPTION:
        errors.append(f"description is {len(desc)} characters; claude.ai allows {MAX_DESCRIPTION}")

for ref in set(re.findall(r"references/[\w-]+\.md", skill_md)):
    if not (SKILL_DIR / ref).exists():
        errors.append(f"SKILL.md links to missing {ref}")

market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
plugin = json.loads((ROOT / "plugins" / "delightex-nova" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
entry = next((p for p in market["plugins"] if p["name"] == plugin["name"]), None)
if entry is None:
    errors.append("marketplace.json has no entry for the plugin")
elif entry.get("version") != plugin.get("version"):
    errors.append(f"version mismatch: marketplace {entry.get('version')} vs plugin {plugin.get('version')}")

if errors:
    print("\n".join("ERROR: " + e for e in errors))
    sys.exit(1)

ZIP_PATH.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SKILL_DIR.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(SKILL_DIR.parent).as_posix())
print(f"OK: {ZIP_PATH.relative_to(ROOT)} rebuilt (version {plugin['version']})")
