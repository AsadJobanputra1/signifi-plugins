# Slide layouts

The catalogue of Signifi slide layouts. This is the one place slide types are defined: briefs, outlines, copy, `deck.css` and the samples all use the IDs below. The rules for using them (themes, rhythm, which layout for which job, photo slides, logo) are in `../Presentations.md`.

## How IDs work

- A layout is named `<id>` or `<id>/<variant>`, for example `stat-trio` or `quote/photo`. `<id>` alone means the `default` variant.
- The same string appears everywhere:
  - in `brief.md` and `outline.md`: `03 · stat-trio/photo · "More devices per dollar…"`;
  - on the slide: `<section id="<slide-id>" class="slide l-<id> v-<variant> t-<theme>" data-layout="<id>" data-variant="<variant>">`;
  - in the sample file: `layouts/<id>--<variant>.html`.
- The slide's own `id` (`cover`, `ramp-morning`) names that slide in the deck. The layout ID names its pattern. Two slides can share a layout.
- **Theme:** one class on the section, `t-white` (or none), `t-warm`, `t-black` (always with `data-theme="dark"`, so the text tokens take `tokens.css`'s dark values) or `t-red`. Samples carry no theme class; their `data-suggest` names the one they suit (`light` is the deck's base).
- **Photo side:** a slide with a full-height `.side-photo` takes `photo-left` on the section to put the photo on the left.
- Every slide ends with `<aside class="notes">` (speaker notes; `../Presentations.md`).
- Load order: `../tokens.css`, `../components/bundle.css`, `deck.css`. Type classes (`slide-h1` … `slide-small`, `stat-label`) come from `tokens.css`. Big numbers take the slide tokens `--text-slide-stat`, `--text-slide-stat-sm`, `--text-slide-stat-hero` and `--text-slide-number`, which `deck.css` applies per layout; the `stat` class is the print and web size, not a slide size.

To add a layout or variant: add a row here, its `.l-<id>` / `.v-<variant>` rules to `deck.css`, and a sample in `layouts/`. Then render it at 1920×1080 in every theme and check it (below).

## Layouts

Group is the count of items the layout holds (Composition §2). Type styles name the `tokens.css` classes. Suggest is the sample's `data-suggest`.

| ID | Variants | Purpose | Group | Suggest | Slots |
| --- | --- | --- | --- | --- | --- |
| `cover` | `default` · `photo` | Opens the deck: product, audience, promise | 1 | `default` light, `photo` red | logo with tag line, top-left; `default`: red rule, title `slide-h1`, intro `slide-body`, product render right; `photo`: eyebrow (product · audience), title `slide-h1`, intro `slide-body` 15 words or fewer, half photo; date `slide-small` |
| `agenda` | `default` | Shows the deck's sections | list, 8 or fewer | light | headline `slide-h2`; single-line rows `slide-h4` with Barlow numbers; the current section gets the red rule (`is-current`); narrow photo |
| `section` | `default` · `image` · `minimal` | Starts a section or the appendix | 1 | `default` red, others light | `default`: side label (number · section name), title `slide-h2` from x 640, brand pattern top-right; `image`: eyebrow, title `slide-h1`, one line `slide-body`, half photo; `minimal`: eyebrow, title `slide-h2` |
| `statement` | `photo` · `large` · `pattern` | One sentence the audience should remember | 1 | `large` black, others light | `photo`: statement `slide-h1` and one line `slide-body`, half photo; `large`: eyebrow, statement `slide-h1`, one line `slide-body` at the foot; `pattern`: eyebrow, statement `slide-h2`, one line `slide-body`, pattern patch bottom-right |
| `quote` | `default` · `photo` · `trio` · `grid` | A customer's words as proof | 1, 3 or 4 | light | `default`: brand mark, quote `slide-h2`, avatar + name + role; `photo`: eyebrow, quote `slide-h3` 4 lines or fewer, who `slide-small` caps, narrow photo; `trio`: headline `slide-h3`, three cards (quote, avatar, name, role); `grid`: the same, four cards 2 × 2, quote `slide-h4` |
| `stat` | `shape` · `default` | One number that is the point | 1 | `shape` black, `default` light | `shape`: headline `slide-h3`, side label (source · date), number `--text-slide-stat-hero` Light from x 640, one line `slide-h3`, source `slide-small`, graphic element top-right; `default`: eyebrow, headline `slide-h2`, body `slide-body`, number bottom-right with `stat-label` |
| `stat-trio` | `default` · `rows` · `photo` | Three numbers that make the case | 3 | light | `default`: eyebrow, headline `slide-h2`, per stat label `slide-small` caps, number `--text-slide-stat` (unit at half size), `stat-label`, note `slide-small`; `rows`: headline `slide-h3`, side label, three rows of number `--text-slide-stat-sm` + title `slide-h4` + note; `photo`: eyebrow, headline `slide-h2`, three stacked rows, half photo (sampled left). The key stat takes the red rule (`rule-accent` or `is-key`) |
| `stat-4` | `default` | Four numbers | 4 | light | eyebrow, headline `slide-h2`; four columns at the foot: number, `stat-label`, note `slide-small`; the key one `is-key` |
| `feature-3` | `default` · `numbered` · `rows` · `cards` | Three pillars, benefits or capabilities | 3 | light | `default`: eyebrow, headline `slide-h2`, three columns of title `slide-h4` + body `slide-small`; `numbered`: headline `slide-h3`, side label, numbered list of title `slide-h4` + body `slide-body`; `rows`: headline left, three rows each with a 200px product thumbnail; `cards`: headline `slide-h3`, three cards of label `slide-h4` + promise `slide-h3`, the key card `is-key` |
| `feature-6` | `default` | The full benefit set, two rows of three | 6 (2 × 3) | light | headline `slide-h3`; per item: title `slide-h4`, body `slide-small` |
| `compare-2` | `bars` | Before and after | 2 | light | eyebrow; headline `slide-h2`; bar rows: label `slide-body`, bar + value `slide-h4`, the "after" bar red (`is-after`); source `slide-small` |
| `process-3` | `default` | How it works, or the steps to a decision | 3 | light | eyebrow; headline `slide-h2`; per step: number Barlow Light, title `slide-h4`, body `slide-small`; arrows between steps |
| `timeline-5` | `default` · `line` | Milestones: a pilot plan or rollout | 5 | light | `default`: headline `slide-h3`, side label, five rows of date + bold title + one line, the current row red (`is-now`); `line`: eyebrow, headline `slide-h3`, five milestones on one line, date, title `slide-h4`, note `slide-small`, the current dot red |
| `matrix` | `default` | Where the options sit on two scales | 1 diagram (4 quadrants) | light | headline `slide-h3`; side label; four quadrants of title `slide-h4` + one line `slide-small`, the winning one `g-red`; axis labels |
| `venn` | `default` | Three overlapping ideas | 3 | light | headline `slide-h3`; side label; three circles of title `slide-h4` + one line `slide-small`; the product at the core |
| `product` | `default` · `callouts` | One product and its features | 1 (3 callouts) | light | `default`: eyebrow, name `slide-h2`, up to 3 spec lines `slide-small`, render right; `callouts`: headline `slide-h3`, render centred, three labels (`slide-h4` + `slide-small`) with leader lines, the key line red (`is-key`) |
| `screen` | `desktop` · `phone` | A screen with numbered callouts | 1 (3 callouts) | light | headline `slide-h3`; device frame with a screenshot (or placeholder); three numbered pins and a numbered list of title `slide-h4` + one line, the key one red (`is-key`) |
| `gallery-2` | `default` | Two images, each with a title and one line | 2 | light | headline `slide-h3`; two photos inside the margins; caption below: title `slide-h4`, one line `slide-small` |
| `gallery-3` | `default` | Three images, each with a title and one line | 3 | light | headline `slide-h3`; three renders centred on panels; caption below: title `slide-h4`, one line `slide-small` |
| `gallery-6` | `default` | A product range or six settings | 6 (2 × 3) | light | headline `slide-h3`; six renders on panels; caption below: name `slide-h4`, one line `slide-small`, 8 words or fewer |
| `photo-split` | `default` | A claim with two to four points beside a real setting | 1 (2–4 rows) | light | eyebrow; headline `slide-h2`; rows of title `slide-h4` + body `slide-body`; half photo |
| `photo-full` | `default` | A photo carries the slide; a caption says what to notice | 1 | black | full-bleed photo; caption box bottom-left: label caps, one line `slide-h2` |
| `case-study` | `default` | One customer: challenge, solution, result | 1 | light | customer logo (280 × 72); eyebrow "Case study · Customer"; headline `slide-h3`; three rows (Challenge, Solution, Result): label caps + up to three bullets or a short paragraph `slide-small`; narrow photo |
| `table` | `default` | Assumptions, specs, or questions and answers | rows, 5 or fewer | light | eyebrow; headline `slide-h3`; header `slide-small` caps, cells `slide-body`, numbers bold, source cells `slide-small`; footnote `slide-small` |
| `team` | `default` | The people the customer will work with | up to 10 | light | headline `slide-h3`; per person: photo (circle), name `slide-h4`, role `slide-small` |
| `closing` | `default` | The one next step | 1 or 3 | red | logo with tag line; eyebrow "Next step"; the ask `slide-h1`; one line `slide-body`; up to three contact items |

## Heading blocks

Any content layout can take one of three heading blocks in place of its eyebrow + headline. Use one style of heading block across a deck (STYLES.md picks it).

| Class | Markup | Use |
| --- | --- | --- |
| `hd-eyebrow` | `<div class="hd-eyebrow"><p class="eyebrow">Context</p><h2 class="slide-h2">Headline</h2></div>` | The default: a 2–6-word eyebrow above the headline |
| `hd-number` | `<div class="hd-number"><span class="hd-num">03</span><h2 class="slide-h2">Headline</h2></div>` | Numbered steps through a story, or slides inside a numbered section; Barlow Light number, `ink-subtle` |
| `hd-plain` | `<div class="hd-plain"><h2 class="slide-h2">Headline</h2></div>` | Headline only, for the fewest words |

Add `<p class="hd-sub">` inside any of them for a one-line subhead (`slide-body`, `space-6` below). The eyebrow is Calm Red; on Black it is `ink-muted`, and on a slide that carries its own red accent (`rule-accent`, `is-current`, `is-now`, `is-after`, `is-key`, the cover rule, the quote mark) it steps back to `ink-muted`, so the slide keeps one red element.

## Furniture and checks

- Footer: `<img class="slide-logo">` bottom-right on every layout except `cover` and `closing`, which carry the tag-line logo top-left (`.cover-logo`, `.cl-logo`). Claude Slides and HTML decks have no master, so this markup goes on every slide. No page numbers. On photo slides `deck.css` moves the logo to the text side. Logo version per theme: `../Presentations.md`; logo widths: `deck.css`, nowhere else.
- `.placeholder` fills an image slot that has no real image yet; `.avatar` is a round person photo (or placeholder with initials).
- Content stays inside the 128px margin and above y 920. Render each new or changed slide at 1920×1080 in every theme and check: no overflow, nothing under `slide-small`, one red element (the edge bar and Red slides excepted), the right logo for the ground.
