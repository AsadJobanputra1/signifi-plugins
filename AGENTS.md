# Signifi plugins: maintainer notes for Codex and other agents

`CLAUDE.md` holds the maintainer notes for this repo. Read it and follow it; it applies to every agent, not only Claude Code.

What differs outside Claude Code:

- The Claude Code files are the source of truth. `.agents/plugins/marketplace.json` and each `plugins/<name>/plugin.json` are generated from `.claude-plugin/marketplace.json` and `plugins/<name>/.claude-plugin/plugin.json` by `python3 scripts/build_openai.py`. Don't edit them by hand.
- Both platforms read the same `skills/` folder. Never copy a skill or an agent into an OpenAI-specific folder.
- How the marketing plugin's Claude Code names (paths, tools, agent teams) map to Codex and ChatGPT is in `plugins/signifi-marketing/PLATFORMS.md`.
