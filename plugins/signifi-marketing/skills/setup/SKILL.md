---
name: setup
description: "Set up or repair the Signifi marketing plugin on this machine: choose the work folder where every deck, brochure and other deliverable is saved (default Downloads), create its status board and deliverables register, turn on agent teams, and check Python and Chrome. Use on first use, \"set up signifi marketing\", \"change my work folder\", or when another marketing skill says the config is missing."
---

# /signifi-marketing:setup

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

Arguments: $ARGUMENTS (optional: a folder path).

Deliverables never live inside the plugin. This skill records where they go.

1. **Read the current config.** Look at `${CLAUDE_PLUGIN_DATA}/config.json`. If it exists, show the user the `work_folder` (and `repo_path`) and ask whether to keep or change it.

2. **Choose the work folder.**
   - If the arguments name a folder, use it.
   - Otherwise ask with AskUserQuestion. The default is the user's Downloads folder: `~/Downloads` on macOS and Linux, `%USERPROFILE%\Downloads` on Windows. Find it with `echo ~/Downloads` or `echo "$USERPROFILE/Downloads"`.
   - Offer "Downloads (default)" and "Another folder"; for another folder, ask for the path.
   - Expand `~` to an absolute path, and create the folder if it doesn't exist.

3. **Plugin repo (maintainers only).** Ask whether this person edits the plugin's knowledge (proof bank, messaging guides, brand). If yes, ask for the path of their clone of the marketplace repo (the folder holding `.claude-plugin/marketplace.json`) and check that the file is there. `/signifi-marketing:update-knowledge` edits that clone, never the installed copy.

4. **Write `${CLAUDE_PLUGIN_DATA}/config.json`:**
   ```json
   { "work_folder": "<absolute path>", "repo_path": "<absolute path or null>", "set_up": "<YYYY-MM-DD>" }
   ```

5. **Seed the work folder.** Don't overwrite anything that already exists.
   - `<work>/STATUS.md`: headings `# Status`, `## Board`, `## Needs the user`, `## Claim problems`, `## Review summary`, `## Open conflicts`, and the line "Kept by the program-manager agent. Run /signifi-marketing:home to refresh."
   - `<work>/registry/deliverables.csv` with this header:
     `id,title,type,product_line,segment,audience,status,version,date,owner,final_location,local_path,design_system_version,notes`
   - `<work>/registry/README.md`:
     - types: `sales-deck` · `brochure` · `one-pager` · `case-study` · `battlecard` · `web-page` · `email` · `messaging-guide` · `other`;
     - statuses: `draft` · `in-review` · `approved` · `published` · `retired`;
     - "use `|` inside a cell, never a comma".
   - `<work>/PRODUCT.md`: copy `${CLAUDE_PLUGIN_ROOT}/knowledge/company/product.md`, so design skills that look for a `PRODUCT.md` find it.

6. **Agent teams.** The marketing teams need `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, and a plugin can't set it.
   - The user settings file is `$CLAUDE_CONFIG_DIR/settings.json` if that variable is set, otherwise `~/.claude/settings.json`.
   - Check `echo $CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` and the `env` block of that file.
   - If it's missing, show the user the change and ask before making it: add `"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"` under `"env"`, keeping everything else in the file.
   - Tell them to restart Claude Code afterwards.
   - **In Codex or the ChatGPT desktop app**, skip this step. Run `python3 <plugin>/bin/install_codex_agents.py` instead: it registers the plugin's agents as Codex custom agents. Say that it has to run again after each plugin update, so the agents point at the new version.

7. **Tools.** Check these and report each one as OK or missing, with how to fix it:
   - `python3 --version` (or `python --version` on Windows), for `check_claims.py`. Without it, the claims check is done by reading.
   - Chrome, for PDF export: `/Applications/Google Chrome.app` on macOS, or `chrome.exe` under Program Files on Windows.
   - `check_claims.py` should be on PATH while the plugin is enabled. Run `check_claims.py` with no arguments; it prints its usage. In Codex it isn't on PATH: run `python3 <plugin>/bin/check_claims.py`.

8. **Report** in a few lines: the work folder, the repo path, agent teams on or off (in Codex: the agents registered), the tools. Then show the next commands: `/signifi-marketing:home` (start here), `/signifi-marketing:status`, `/signifi-marketing:write-collateral`, `/signifi-marketing:messaging-guide`.
