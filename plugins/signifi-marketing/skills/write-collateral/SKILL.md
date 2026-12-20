---
name: write-collateral
description: "Make, change or review any Signifi deck or collateral: sales deck, brochure, one-pager, case study, web page, email, battlecard or ROI piece. Creates new pieces with the Content agent team (brief, copy, design, buyer and sales-rep review), revises or adapts existing ones, resumes work in progress, reviews a piece or outside file, or writes just a brief. Use whenever someone asks for, changes, or wants feedback on a Signifi deck or document."
argument-hint: "<what, for whom; or a path or piece to change or review>"
---

# /signifi-marketing:write-collateral

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

Arguments: $ARGUMENTS (what it is, for whom, sales stage, public or internal; or a path or existing piece plus what to change).

You are the project lead. Read `${CLAUDE_PLUGIN_ROOT}/agents/project-lead.md` and `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` (especially Rules), and follow them. The procedures named below are in `${CLAUDE_PLUGIN_ROOT}/procedures/`; read each with Read when you reach it.

## 1. Setup

Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`; if it's missing, run `/signifi-marketing:setup` first. Check that agent teams are on (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). If they're off, say so and offer setup. Without teams, run the same steps with the same agents as ordinary subagents, one after another, with the reviewers in parallel.

## 2. Type and mode

The **type** comes from the request: `deck`, or the collateral type (`brochure`, `one-pager`, `case-study`, `web-page`, `email`, `battlecard`, `other`). The **mode** comes from what already exists. Decide in this order:

1. **A path is given** → an existing piece. A file from outside the work folder is first copied into a new `<work>/<slug>/`.
2. **Otherwise, match the request** against the `<work>/*/` slugs and the titles in `<work>/registry/deliverables.csv`. One match → existing; two or more → ask which with AskUserQuestion; none → **new**.
3. **For an existing piece, the verb sets the mode:**
   - review, feedback, pressure-test → **review**;
   - "just a brief" → **brief-only**;
   - "like X but for Y" → **adapt**: a new slug seeded from X;
   - anything else → **revise**.
4. **The stage in its `status.md`:**
   - mid-pipeline and no change asked → **resume** at that stage;
   - `approved` or `published` → revise opens version N+1 in the same folder.

A new piece with "just a brief" is **brief-only** too.

Before writing anything, echo one line: type · mode · folder · where the work starts. For example: `deck · revise · <work>/airline-deck · re-enter at copy-draft for 04, 07`.

## 3. Modes

| Mode | What to do |
|---|---|
| new | Run the build below from step 1 |
| brief-only | `procedures/brief.md`, then stop and report |
| adapt | Create the new slug, copy X's `brief.md` and `outline.md` into it, then `procedures/brief.md` for what differs, then the build from step 2 |
| resume | Read `status.md` and pick up the build at its stage |
| revise | `procedures/revise.md` |
| review | `procedures/review.md`, then offer `revise` for the top fixes |

## 4. The build

1. **Brief.** Follow `procedures/brief.md` to create `<work>/<slug>/brief.md` and `status.md`. Ask the user only for what's missing. Show the reviewer list when the user approves the brief.
2. **Outline** (decks and anything over two pages). Write `<work>/<slug>/outline.md`. Decks start from the structure the brief names in `${CLAUDE_PLUGIN_ROOT}/brand/slides/STRUCTURES.md`, with the variants of the brief's style from `STYLES.md`; the product line's reference outline (`knowledge/product-lines/<line>/reference-work/<name>/OUTLINE.md`, HD Locker: `airline-deck`) supplies the narrative and proof. Each slide or panel gets an id, its job, a pillar, a proof-bank row and a layout ID (`<id>/<variant>` from `brand/slides/LAYOUTS.md`; brochure panels name their `Brochures.md` panel).
3. **Team.** Create an agent team and spawn:
   - `content` with the `signifi-marketing:content-writer` agent type;
   - `design` with the `signifi-marketing:designer` agent type.

   Give each the absolute folder path, a summary of the brief, and the output format: for decks, Claude Slides files in `deck/project/` or PPTX; for other collateral, `index.html` plus the PDF.
4. **Tasks.** Create tasks with owners and dependencies, and keep `status.md` current.
   - Decks: `content` and `design` work in parallel, section by section.
   - Other collateral: `content` writes `copy.md` first; the copy is reviewed (step 6) and revised before `design` builds `index.html` and the PDF, then one final review on the designed page.
5. **Gate A.** Run `check_claims.py <work>/<slug>/copy.md`. Send failures back to `content`.
6. **Review.** Follow `procedures/review.md` with the reviewers from the brief.
7. **Revise.** `content` (and `design`) answer every finding in `status.md`. Round limits from Rules. Ask before moving on when a review says "I'd pass" or "Rework".
8. **Gate B and deliver.** Run Gate B from `WORKFLOW.md`, including the `signifi-marketing:program-manager` agent, deliver, report to the user, and shut the team down.
9. **Approve and register.** Approvals per Rules. Then follow `procedures/register.md`.

Report to the user after each stage in one or two lines. Wait for teammates to finish their tasks before doing their work yourself.
