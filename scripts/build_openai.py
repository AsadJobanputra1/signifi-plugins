#!/usr/bin/env python3
"""Build the OpenAI (Codex and ChatGPT) manifests from the Claude Code ones.

The Claude files are the source of truth:

    .claude-plugin/marketplace.json            -> .agents/plugins/marketplace.json
    plugins/<name>/.claude-plugin/plugin.json  -> plugins/<name>/plugin.json

Both platforms read the same skills/ folder in each plugin, so skills are never
copied. Only the manifests are generated here.

    python3 scripts/build_openai.py          # write the OpenAI files
    python3 scripts/build_openai.py --check  # exit 1 if any is out of date

Rerun it after changing either Claude manifest (a version bump included).
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLAUDE_MARKETPLACE = REPO / ".claude-plugin" / "marketplace.json"
OPENAI_MARKETPLACE = REPO / ".agents" / "plugins" / "marketplace.json"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"

# Prompts shown in the ChatGPT and Codex plugin directory. Optional per plugin.
DEFAULT_PROMPTS = {
    "signifi-marketing": [
        "Set up Signifi marketing on this machine",
        "Make a one-pager on the HD Locker for a VP Store Ops",
        "What's outstanding on my marketing work?",
    ],
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def dump(data: dict) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def display_name(name: str) -> str:
    return " ".join(word.upper() if word == "sdm" else word.capitalize() for word in name.split("-"))


def plugin_manifest(claude: dict, entry: dict) -> dict:
    """OpenAI plugin.json: Agent Plugins fields copied from Claude, plus extensions.com.openai."""
    manifest = {"$schema": SCHEMA}
    for key in ("name", "version", "description", "author", "homepage", "repository", "license", "keywords"):
        if key in claude:
            manifest[key] = claude[key]
    interface = {
        "displayName": display_name(claude["name"]),
        "shortDescription": entry.get("description", claude["description"]).split(". ")[0].rstrip(".") + ".",
        "longDescription": claude["description"],
        "developerName": claude.get("author", {}).get("name", "Signifi"),
        "category": entry.get("category", "productivity").capitalize(),
    }
    if claude["name"] in DEFAULT_PROMPTS:
        interface["defaultPrompt"] = DEFAULT_PROMPTS[claude["name"]]
    manifest["extensions"] = {"com.openai": {"interface": interface}}
    return manifest


def marketplace(claude: dict) -> dict:
    return {
        "name": claude["name"],
        "interface": {"displayName": "Signifi Plugins"},
        "plugins": [
            {
                "name": entry["name"],
                "source": {"source": "local", "path": entry["source"]},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": entry.get("category", "productivity").capitalize(),
            }
            for entry in claude["plugins"]
        ],
    }


def outputs() -> dict:
    claude_market = load(CLAUDE_MARKETPLACE)
    files = {OPENAI_MARKETPLACE: dump(marketplace(claude_market))}
    for entry in claude_market["plugins"]:
        plugin_dir = (REPO / entry["source"]).resolve()
        claude = load(plugin_dir / ".claude-plugin" / "plugin.json")
        files[plugin_dir / "plugin.json"] = dump(plugin_manifest(claude, entry))
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if a generated file is out of date")
    args = parser.parse_args()

    stale = []
    for path, text in outputs().items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == text:
            continue
        if args.check:
            stale.append(path.relative_to(REPO).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote {path.relative_to(REPO).as_posix()}")
    if stale:
        print("Out of date (run python3 scripts/build_openai.py):\n  " + "\n  ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
