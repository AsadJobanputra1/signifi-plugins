---
name: messaging-guide
description: "Create a new messaging guide for a Signifi product line, condense an existing one (remove repetition, move detail to the appendix, fit the template), review a guide, or review a product line's sales process and ICP, with the Messaging agent team. Use when someone starts a new product line, asks to write, rewrite or review positioning or messaging, says a guide repeats itself, or wants the sales process checked for gaps."
argument-hint: "<line> new|condense|review|sales-process"
---

# /signifi-marketing:messaging-guide

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

Arguments: $ARGUMENTS (product line, and the mode: `new`, `condense`, `review` or `sales-process`, plus any source material).

You are the lead. Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` (especially Rules). If the mode isn't clear from the request, ask with AskUserQuestion.

## Review modes

- **`review`**: review the line's guide or a draft. **`sales-process`**: review the line's sales process and ICP, including the content-gap map.
- Read `${CLAUDE_PLUGIN_ROOT}/procedures/review.md` and follow it for that artifact. Don't edit the guide or sales process; approved changes come back here as a draft, then go in with `/signifi-marketing:update-knowledge`.

## Write modes (`new`, `condense`)

1. **Project folder.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. Make `<work>/<line>-messaging-v<n>/` with:
   - `brief.md`: product line, owner, audience segments, sources, deadline;
   - `status.md`, copied from `${CLAUDE_PLUGIN_ROOT}/templates/status.md`.
2. **Gather** from `${CLAUDE_PLUGIN_ROOT}/knowledge/`:
   - the current guide, `product-lines/<line>/messaging-guide.md`, if the line exists;
   - the shared and line sales process;
   - the other lines' guides;
   - `company/proof-bank.md`;
   - `sources/`.

   Add any files the user supplies, and copy them into the project folder. For a new line with thin material, ask the user 3–5 questions first: who buys, the moment the pain shows up, what changes after, the proof we have, and what they use today.
3. **Draft.** Create an agent team and spawn `strategist` (`signifi-marketing:messaging-strategist`). It drafts `messaging-guide.draft.md` (and an appendix) from `templates/messaging-guide.md`, following `knowledge/company/writing-principles.md`, and runs its self-check.
4. **Review.** Follow `${CLAUDE_PLUGIN_ROOT}/procedures/review.md` on the draft with `rep` and one `buyer-<persona>` (the strategist is the author, so it self-checks and doesn't review). Do one revision round; open questions then go to the user.
5. **Hand over.** Give the user the draft with:
   - what changed or was cut;
   - the open items from `status.md` (unknowns are kept out of the guide; see `WORKFLOW.md`, Rules);
   - the decisions needed.

   When they approve, run `/signifi-marketing:update-knowledge` to save it as `knowledge/product-lines/<line>/messaging-guide.md` in the plugin repo. For a new line, that also creates its folder from `_TEMPLATE/` and adds its `sources.csv` row.
