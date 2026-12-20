# Running outside Claude Code

The skills, agents and procedures are written for Claude Code. In OpenAI Codex and the ChatGPT desktop app, they work as written, with the substitutions below. Nothing here changes the rules in `WORKFLOW.md`.

## Paths

| Written as | In Codex and ChatGPT |
|---|---|
| `${CLAUDE_PLUGIN_ROOT}` | The plugin folder: two folders above the `SKILL.md` you are reading (the folder that holds `skills/`, `agents/` and `WORKFLOW.md`). An agent's instructions name it. |
| `${CLAUDE_PLUGIN_DATA}` | `$PLUGIN_DATA` if it is set, otherwise `~/.signifi-marketing`. Create the folder when writing `config.json`. |
| `check_claims.py`, `build_brand_preview.py` (on PATH in Claude Code) | `python3 <plugin>/bin/check_claims.py`, and so on |
| `$ARGUMENTS` | What the user asked for in the message that called the skill |

## Commands and skills

| Written as | In Codex | In ChatGPT |
|---|---|---|
| `/signifi-marketing:<skill>` | `$<skill>`, for example `$write-collateral` | `@<skill>` |
| The Skill tool, or "use the `write-copy` skill" | Read `<plugin>/skills/<skill>/SKILL.md` and follow it | The same |
| The pdf, pptx or other outside skills | Use the platform's own skill if one is installed; otherwise read the file another way | The same |

## Tools

| Written as | Instead |
|---|---|
| AskUserQuestion | Ask the question in chat with numbered options, and wait for the answer |
| Read, Write, Edit, Glob, Grep, Bash | The platform's file and shell tools |
| An agent's `tools:` and `model:` frontmatter | Ignored. Keep to the same limits: a reviewer writes only its review file. |

## Agents and teams

Codex has subagents but no agent teams. `/signifi-marketing:setup` registers each agent with Codex by running `python3 <plugin>/bin/install_codex_agents.py`. That writes a pointer file per agent in `~/.codex/agents/` that tells Codex to read `agents/<name>.md`; the agents themselves are never copied.

| Written as | In Codex |
|---|---|
| Agent type `signifi-marketing:<agent>` | Custom agent `signifi_marketing_<agent>` (hyphens become underscores) |
| "Create an agent team and spawn …" | Follow the skill's "without teams" path: spawn the same agents as subagents, one after another, with the reviewers in parallel. You hold the task list and `status.md`. |
| SendMessage to a teammate | Spawn that agent again with the folder path and the new instruction; it reads its state from the work folder |
| Checking `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | Skip it |

If the custom agents aren't registered, or the platform has no subagents (ChatGPT), do each agent's step yourself in order: read `agents/<name>.md` and act as that agent until its output file is written, then move on. Write each review as its persona, one at a time.

## ChatGPT

The ChatGPT desktop app installs this plugin from the same marketplace and runs it like Codex. ChatGPT on the web has no access to local folders or Python, so it can't hold a work folder or run the claim check. Use the desktop app or Codex for deliverables.
