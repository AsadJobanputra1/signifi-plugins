---
name: status
description: "Show the status of all Signifi marketing work: refreshes the work folder's STATUS.md board with each document's stage, owner, next step and blockers, claim problems against the proof bank, review verdicts, and the decisions waiting on the user. Use for \"status\", \"what's outstanding\", \"what needs me\", or before anything is sent or published. Also run by /signifi-marketing:home."
---

# /signifi-marketing:status

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

1. Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. If it's missing, run `/signifi-marketing:setup` first.
2. Run the `signifi-marketing:program-manager` agent as a subagent. Give it the absolute work-folder path.
3. When it returns, show the user its five-line summary and the "Needs the user" list from `<work>/STATUS.md`.
4. Ask which decision they want to settle first. A settled fact goes through `/signifi-marketing:update-knowledge`; a change to a piece goes through `/signifi-marketing:write-collateral`.
