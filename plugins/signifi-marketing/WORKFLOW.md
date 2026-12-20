# Marketing workflow

This is how every Signifi marketing piece is made: decks, brochures, one-pagers, case studies, web pages, emails and battlecards, plus the messaging guides and sales processes they're built on. The plugin holds the rules and knowledge. Every piece of work lives in the user's **work folder**, which is set by `/signifi-marketing:setup` and stored in `${CLAUDE_PLUGIN_DATA}/config.json`.

## Commands and procedures

| Command | Job |
|---|---|
| `/signifi-marketing:home` | Start here. Routes any request to the right command |
| `/signifi-marketing:status` | The status board; also run by `home` |
| `/signifi-marketing:write-collateral` | Any deck or collateral: new, revise, adapt, resume, review, or brief only |
| `/signifi-marketing:messaging-guide` | Write, condense or review a messaging guide; review a sales process |
| `/signifi-marketing:update-knowledge` | Change a fact, approval, source, product line or the brand |
| `/signifi-marketing:setup` | Work folder, agent teams, tools |

The main session is always the lead: agent teams can't nest, and teammates ignore an agent's `skills:` frontmatter. The steps the lead follows inside a command live in `${CLAUDE_PLUGIN_ROOT}/procedures/`, and the lead reads them with Read:

| Procedure | Used for |
|---|---|
| `procedures/brief.md` | Writing `brief.md` |
| `procedures/review.md` | Reviewing a document, a messaging guide or a sales process |
| `procedures/revise.md` | A change request on an existing piece |
| `procedures/register.md` | Recording a finished piece in `registry/deliverables.csv` |

## Work folder

```
<work>/
  STATUS.md                  portfolio board (program-manager)
  registry/deliverables.csv  every finished piece: type, product line, where the final file lives
  <slug>/                    one folder per piece
    brief.md                 design brief (templates/design-brief.md)
    status.md                stage, tasks, claims, verdicts, change requests (templates/status.md)
    outline.md               narrative + slide/panel list mapped to pillars and proof
    copy.md                  every section's copy, proof and visual note; speaker notes for decks
    deck/project/            decks: deck.json, deck.css, slides/<id>.html (Claude Slides format)
    index.html, <slug>.pdf   print and web pieces
    assets/                  local images for this piece
    reviews/                 <who>-r<N>.md, summary-r<N>.md (see Rules)
```

## Teams and file owners

| Role | Agent | Subteam | Owns (only this role edits) |
|---|---|---|---|
| Project lead | the main session running a command (or `signifi-marketing:project-lead`) | lead | `brief.md`, `status.md`, `outline.md`, `deck/project/deck.json`, `reviews/summary-r<N>.md`, the final publish |
| Content writer | `signifi-marketing:content-writer` | Content | `copy.md` |
| Designer | `signifi-marketing:designer` | Content | `deck/project/deck.css`, `deck/project/slides/*`, `index.html`, the PDF, `assets/` |
| Messaging strategist | `signifi-marketing:messaging-strategist` | Messaging | `messaging-guide.draft.md`, `sales-process.draft.md`, appendices, `reviews/strategist-r<N>.md` |
| Buyer reviewer | `signifi-marketing:buyer-reviewer` (one per persona) | Review | `reviews/buyer-<persona>-r<N>.md` |
| Sales-rep reviewer | `signifi-marketing:sales-rep-reviewer` | Review | `reviews/rep-r<N>.md` |
| Program manager | `signifi-marketing:program-manager` | runs alone | `<work>/STATUS.md` |

The team runs as an **agent team**, so `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` must be set (`/signifi-marketing:setup` checks this). Teammate names are predictable: `content`, `design`, `strategist`, `rep`, `buyer-<persona>`. Teammates don't see the lead's conversation. Every spawn prompt gives the absolute path of `<work>/<slug>/` and a summary of the brief.

## Rules

Every command, procedure and agent follows these. Other files point here instead of restating them.

- **Reviewers.**
  - One buyer by default: the brief's primary persona.
  - A second buyer only when the brief names a blocker (`finance` or `it-security`) and gives the reason.
  - Plus `rep` for sales material.
  - The lead shows the reviewer list to the user when the brief is approved.
- **Rounds.** Two at most. Round 2 covers only the sections that changed, and only the reviewers who didn't approve in round 1. After round 2, open items go to the user as decisions in `status.md`.
- **Strategist.** When the strategist is the author (a new or condensed guide), it runs a self-check against the rubric and doesn't write a review file. In review mode it is a full reviewer and writes `reviews/strategist-r<N>.md`.
- **Review files.** `reviews/<who>-r<N>.md`, where `<who>` is `buyer-<persona>`, `rep` or `strategist`, and N is the round. The lead merges each round into `reviews/summary-r<N>.md`.
- **Approvals.** The user approves the piece. Harry approves every new number before it's published.
- **New product line.** The messaging guide comes first: draft it with `/signifi-marketing:messaging-guide`, and when the user approves it, `/signifi-marketing:update-knowledge` creates `knowledge/product-lines/<slug>/` from `_TEMPLATE/` and saves the guide there. No deliverable is built for a line without a guide.
- **Messaging guides.** A guide follows `templates/messaging-guide.md`.
  - No length cap: it carries as much depth as content creators need, but every section stays scannable (tables, short lines) and no section restates another. ROI math, research, scripts and long quote banks go in `messaging-guide.appendix.md`.
  - No placeholders: a guide holds only what is known and usable. Anything unknown is left out, with no `[add: …]`, `[confirm: …]`, `[decide: …]` or `[draft]` markers, so placeholders never reach decks and brochures. Proof rows are Confirmed, Public source or Anecdote only. Open questions and gaps go in the project's `status.md`, under "Open items".
  - Optional sections: the sections the template marks "(optional)" are left out entirely when there's nothing true to say, never kept as a placeholder. Their absence is not a review finding.
- **Stages.** A document moves `brief` → `copy-draft` → `reviewed` → `copy-revised` → `designed` → `final-review` → `approved` → `published`. `revising` means a change request is open on an existing piece (see `procedures/revise.md`); `status.md` names the change, the affected section ids and the stage the work re-enters at.

## Stages (document)

**0. Brief (lead).** Follow `procedures/brief.md`.
- Fill in: the objective, and whether the piece informs or persuades; one reader (role, segment, sales stage, their tension); think / feel / do; one message with up to three proofs; the value lever the piece pulls; the reviewers (see Rules); public, sales-only or internal; format; mandatories; approver.
- Nothing is drafted until the brief passes its self-check and the user approves it.

**1. Outline (lead, writer).** For decks and anything over two pages, the lead drafts `outline.md` from the reference deck's narrative (problem → solution → proof → decision → appendix), trimmed to the stage. Decks start from the structure and style the brief names: `brand/slides/STRUCTURES.md` maps each sales phase to a structure and its length, and every slide carries a layout ID from `brand/slides/LAYOUTS.md` and a theme (`brand/Presentations.md`).

The writer checks it against the messaging guide: the lead pillars for the audience and the scenario rules. The lead then freezes it.

**2. Draft (writer, designer in parallel).** The writer writes `copy.md` and messages `design` section by section. The designer sets up the layout from the design system and the reference patterns and builds each section as its copy lands.

**3. Gate A: claims check (lead).** Run `check_claims.py <work>/<slug>/copy.md`. Every number must be in `knowledge/company/proof-bank.md` with its caveat, or be an `[add: …]` placeholder. Fix before review.

**4. Review (parallel).** Follow `procedures/review.md` with the reviewers from the brief.
- Each writes its review file.
- Each reviewer challenges the others once on the top three issues. The rep wants it to sell; the buyer wants it believable.
- Each sends the lead a verdict.

**5. Revise (writer, designer).** The lead turns reviews into owned tasks. The writer answers every finding in `status.md`. Round limits are in Rules.

**6. Gate B: final QA (lead).**
- Run the claims check again, and list the placeholders for the user.
- Brand:
  - logo per `brand/Presentations.md` or `Brochures.md`;
  - one red element per slide;
  - the type scale;
  - nothing past the bottom margin (y 920 on 1920×1080);
  - every slide has speaker notes.
- Run the `signifi-marketing:program-manager` agent before anything is sent or published.

**7. Approve and register.** Approvals per Rules. Deliver the format the brief asked for. Then follow `procedures/register.md` and ask the user where the final file lives.

**Changes to an existing piece** follow `procedures/revise.md`: log the change request, set the stage to `revising`, re-enter at the stage the change needs, and review only what changed.

## Messaging guides and sales processes

These are the foundation every deliverable is built on, so they get their own loop with the Messaging team, all through `/signifi-marketing:messaging-guide`:

| Mode | Team |
| --- | --- |
| `new` or `condense` a guide (condense removes repetition and moves detail to the appendix) | strategist drafts and self-checks → rep + buyer review → user approves |
| `review` a guide | strategist + rep + buyer, `templates/review-rubric-messaging.md` |
| `sales-process` review | strategist + rep, `templates/review-rubric-sales-process.md`, plus a content-gap map |

Format and placeholder rules are in Rules (Messaging guides). Approved drafts go into the plugin with `/signifi-marketing:update-knowledge`.

## Changing what the plugin knows

The plugin's `knowledge/` and `brand/` are the only source of truth; nothing is synced from anywhere else. When the user settles a fact, approves a guide, supplies a new source or changes the brand, run `/signifi-marketing:update-knowledge`. It edits the plugin repo, records the change, bumps the version, and lists the deliverables in the work folder that the change affects. The knowledge is updated first, then the documents.

## Hand-off messages (keep this shape)

```
[to: design] slide 04 copy ready in copy.md#04 · layout: stat-trio · proof: proof-bank "0.75%" row · notes done
[to: lead] task 7 done · built slides 01-06 · blocked: no photo for healthcare cart, used placeholder
[to: lead] review r1 · buyer-finance · verdict: I'd need X first · one change: ...
```
