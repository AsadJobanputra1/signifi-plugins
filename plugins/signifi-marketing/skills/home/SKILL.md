---
name: home
description: "Start here for any Signifi marketing work. Routes any request to the right command: a deck or document, a messaging guide or sales process, a knowledge change, status, or setup. Use for \"help\", \"where do I start\", \"what can this do\", or any Signifi marketing request when unsure which command fits. A status question goes straight to /signifi-marketing:status."
argument-hint: "<anything; or empty for the menu>"
---

# /signifi-marketing:home

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

Arguments: $ARGUMENTS (any request, or nothing).

This runs in the main session, so you can ask the user questions and start agent teams. Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json` first. If it's missing, run `/signifi-marketing:setup` before anything else.

## Route the request

| Request | Do this |
|---|---|
| Empty, vague, or "help" | Show the menu below, then ask one question with AskUserQuestion |
| Status, "what's going on", "what needs me" | Invoke the `signifi-marketing:status` skill |
| A deck or collateral: new, change, review, or a brief. Includes an email that is a reusable piece (a campaign email, a sequence, a template reps will send) | Invoke the `signifi-marketing:write-collateral` skill with the request |
| Positioning, a messaging guide, a sales process | Invoke the `signifi-marketing:messaging-guide` skill |
| A fact, approval, source, brand change, or new product line | Invoke the `signifi-marketing:update-knowledge` skill |
| Config or the work folder | Invoke the `signifi-marketing:setup` skill |
| Register a finished piece | Read `${CLAUDE_PLUGIN_ROOT}/procedures/register.md` and follow it |
| One message the user is sending themselves (a reply, follow-up, cold email, Slack note), drafted or rewritten now with no review | Invoke the `signifi-marketing:write-copy` skill |

Pass the user's words through unchanged. For an email, ask: will it be reused or sent by others? If yes, it's collateral; if it's one person sending one message, it's copy. If a request fits two rows, ask which one with AskUserQuestion.

## Menu

```
write-collateral make, change or review a deck, brochure, one-pager, case study, web page or email
messaging-guide  write, condense or review a product line's guide, or review a sales process
update-knowledge settle a fact, approve a name, add a source or product line, change the brand
status           status of all work and what needs you
```

