---
name: update-knowledge
description: "Change what the Signifi marketing plugin knows: settle a fact or number in the proof bank, resolve an open conflict, approve a customer name, save an approved messaging guide or sales process, add a source file, add a product line, or update the brand design system. Edits the plugin's local files in the marketplace repo, records the change, bumps the version, and lists the deliverables it affects. Use whenever the user decides a fact, approves something, or hands over a new source."
---

# /signifi-marketing:update-knowledge

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

Arguments: $ARGUMENTS (what changed, e.g. "footprint is 96 devices in 7 sq ft floor area", "Southwest approved to name", "new product line Smart Cabinet", "new brand guidelines PDF at <path>").

The plugin's `knowledge/` and `brand/` are the only source of truth. There are no live documents to sync from, and nothing is fetched from the web or from claude.ai. Changes go into the plugin first; documents follow.

## 1. Find the repo

- Read `repo_path` from `${CLAUDE_PLUGIN_DATA}/config.json`. It must hold `.claude-plugin/marketplace.json` and `plugins/signifi-marketing/`.
- If it isn't set, stop. Tell the user this needs a clone of the marketplace repo, and offer `/signifi-marketing:setup` to record one.
- Never edit `${CLAUDE_PLUGIN_ROOT}`: that's the installed copy, and updates replace it.

Below, `M` = `<repo_path>/plugins/signifi-marketing`.

## 2. Make the change

| Change | Where |
|---|---|
| A fact, number or caveat | `M/knowledge/company/proof-bank.md`: add or edit the row with status and caveat; if it resolves an open conflict, remove the conflict and note the decision and date in the row's source column. Then fix every other knowledge file that states the old figure (`grep -rn` across `M/knowledge` and `M/brand/*.md`). New numbers: ask who approved them; Harry approves any new number before it's published. |
| A customer naming decision | `M/knowledge/company/customers-and-competition.md`, and the customer list in `M/bin/check_claims.py` |
| Messaging, pillars, approved lines | `M/knowledge/product-lines/<line>/messaging-guide.md` and the short version `M/knowledge/company/messaging.md` |
| An approved guide or sales-process draft | Keep the old file beside it as `<name>.<YYYY-MM-DD>.md`, then save the draft in its place, with the first line `> Signifi <doc>, version <YYYY-MM-DD>. This file is the source of truth; change it with /signifi-marketing:update-knowledge.` List the pillars, proof numbers and approved lines that changed. |
| A new source file (PDF, deck, export) | Copy it into `M/knowledge/sources/` (`pdf/` for binaries); add a row to `M/knowledge/registry/sources.csv`; pull any new proof into the proof bank only with the user's approval |
| A new product line | Only with an approved guide from `/signifi-marketing:messaging-guide` (the guide comes first; see `WORKFLOW.md` Rules). Copy `M/knowledge/product-lines/_TEMPLATE/` to `M/knowledge/product-lines/<slug>/`, fill its README, save the guide as `messaging-guide.md`, and add a `sources.csv` row |
| Brand / design system | Replace the files in `M/brand/` in place (keep `assets/`). Token values live only in `tokens.css`: edit them there, then have a reviewer check the change as the Tokens paragraph of `M/brand/README.md` says. After any change to `M/brand/` or `M/assets/images/`, run `python3 M/bin/build_brand_preview.py` so the brand preview shows it. `brand/` holds only the current system: no archive or changelog |
| A house rule | The Rules section of `M/WORKFLOW.md` if it is shared; otherwise the agent, skill or `M/procedures/` file that applies it |

Update the `version` and `updated` columns of the touched rows in `M/knowledge/registry/sources.csv`.

## 3. Version and record

- Bump the patch version in `M/.claude-plugin/plugin.json`: `0.1.0` becomes `0.1.1`. Use the minor version for a new product line or a brand change. Then run `python3 <repo_path>/scripts/build_openai.py` so the OpenAI manifest carries the same version.
- Show the user the diff (`git -C <repo_path> diff --stat` and the key lines).
- Offer to commit, on a branch if the repo has a remote. Write a plain commit message saying what was decided. Push or open a PR only if the user asks.
- Remind the user that teammates get the change with `/plugin marketplace update`, and that this session still runs the old installed copy until the plugin is updated and Claude Code restarted.

## 4. Knock-on effects

Search the work folder (`work_folder` in the config) for documents that use the old fact. Check `copy.md`, `index.html`, slides and `brief.md`. List each one with its path and the line, and suggest re-running `content-writer` on it. Don't edit deliverables from this skill; changes to them go through `/signifi-marketing:write-collateral`.
