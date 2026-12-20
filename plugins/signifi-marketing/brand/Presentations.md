# Presentations

The deck guide: every rule for Signifi slides lives here or in the files this page points to, and nowhere else.

| Question | Where |
| --- | --- |
| Canvas, themes, rhythm, which layout to use, photos, logo, charts, speaker notes, PowerPoint | This file |
| The layouts: IDs, variants, slots, samples | `slides/LAYOUTS.md`, `slides/layouts/` |
| Which variant each presenter style uses, its light base and its density limits | `slides/STYLES.md` |
| The slide order for each deck type | `slides/STRUCTURES.md` |
| The stylesheet | `slides/deck.css` (after `tokens.css` and `components/bundle.css`) |
| Rules for every format: one idea per view, groups, whitespace, hierarchy, imagery | `Composition.md` |
| Logo files, color, type, the graphic element | `README.md` |
| How to build and check a deck, step by step | the `design-slide` skill |
| What the slides look like: every layout, in any theme, photo on either side, and whole decks by style and structure | `preview.html`, section Presentation (open it from disk; rebuild its data with `python3 bin/build_brand_preview.py` after any change) |

A brief picks one structure and one style.

## Canvas and grid

- **Canvas:** 1920 × 1080, the canvas of the brand guidelines and the HD Locker brochure. Use the `slide-*` type styles exactly. Their sizes are in px at that canvas (equal to pt in PowerPoint at 1920×1080 / 20 in × 11.25 in).
- **Margins:** headlines and body sit inside a **128px** content margin on all sides, and above y 920 (`deck.css` pads the slide 128 / 128 / 160). The logo may sit closer to the edge, but never inside the **40px** (`space-6`) minimum. Only photos and color blocks bleed.
- **Columns:** 12 columns across the 1664px content width, 40px gutters.
- **Side grid** (from the brand book): a 420px label column at the margin (`.side-label`) and the message from x 640 (`.side-main`).
- **Headline position:** top-left at the content margin (x = 128, y = 128).

## Themes

A theme is the ground a slide sits on. Any layout can take any theme: one `t-<theme>` class on the section.

| Theme | Class | Ground | Edge bar | Use |
| --- | --- | --- | --- | --- |
| White | `t-white` (or none) | Pure White | red, 20px, left edge | A light base |
| Warm White | `t-warm` | Warm White | red | A light base, softer |
| Black | `t-black` + `data-theme="dark"` | Premium Black | red | Emphasis: one number, one statement, a full-bleed photo |
| Red | `t-red` | Calm Red gradient | none | The stark theme: the cover, section openers and the closing. Accents and graphic elements turn white |

- **One light base per deck.** A deck uses White or Warm White for all its light slides, never both: side by side they read as a mistake. `STYLES.md` names each style's base; the brief may change it.
- **Black and Red alternate with the base** as the story turns: Red for the cover, section openers and the closing; Black for a slide that should land harder.
- The edge bar is theme furniture. It does not count as the slide's one red accent.
- Cards, image mats and panels inside a slide take `--panel`, which each theme sets (Warm White on White, Pure White on Warm White). That is not a second ground.

### Choosing a theme for each slide

Each sample carries `data-suggest="light|black|red"`, the theme its layout suits best. `light` means the deck's base. Start from the suggestion, then apply the rhythm:

- Most slides, about two in three or more, are on the light base.
- Never two Black or Red slides next to each other. Where they would meet, one switches to the light base.
- Pick the logo version for the ground (see Logo).

## Choosing a layout

Choose a layout by the slide's job, not its look. Ask in this order and take the first yes:

1. **Does the slide start a new part of the story?** `section`. Section name and at most one line; never supporting points. Only where the outline marks a section break.
2. **Is the whole message one sentence to remember?** `statement` (`photo` beside a real setting, `large` with no image, `pattern` with the brand pattern).
3. **Is it one number?** `stat`. **Three numbers?** `stat-trio`. **Four?** `stat-4`.
4. **Is it a customer's words?** `quote` (`default` one quote, `photo` beside a photo, `trio` three, `grid` four). One customer's full story: `case-study`.
5. **Is it a claim with two to four points beside a real setting?** `photo-split`. The only photo slide with body text: use it when the photo is evidence (a real store, a real installation).
6. **Is it a set of parallel items?** `feature-3` or `feature-6`; steps in order: `process-3`; dated milestones: `timeline-5`; before and after: `compare-2`; options on two scales: `matrix`; three overlapping ideas: `venn`.
7. **Is it a product or a screen?** `product` (`callouts` to label parts), `screen` (`desktop` or `phone`). Several products or settings: `gallery-2`, `gallery-3`, `gallery-6`. One photo that carries the slide: `photo-full`.
8. **Is it reference detail?** `table` (assumptions, specs, questions and answers), usually in the appendix. People: `team`.

Groups of 1, 2, 3 or 5 are preferred (Composition §2); `stat-4`, `quote/grid` and the six-item layouts are there for content that really comes in that number.

## Photo slides

- **Two widths.** A full-height photo is half the slide (960px, `.side-photo`) or narrow (640px, `.side-photo.is-narrow`). Half: `cover/photo`, `section/image`, `statement/photo`, `stat-trio/photo`, `photo-split`. Narrow: `agenda`, `quote/photo`, `case-study`.
- **Either side.** The photo sits on the right; `photo-left` on the section moves it to the left, and the text and logo take the other side. Pick the side so the subject faces into the slide, and alternate sides when two photo slides are close together.
- **Rhythm.** Never two photo slides next to each other (`photo-full` counts), and at most about one slide in four carries a full-height photo.
- **Images and themes.** Product images that sit on a white box rather than a true cut-out (the desk kiosk render is one) go only on White or Warm White slides: on Black or Red the box shows. Cut-out renders (HD Locker, tower and slim lockers, handhelds) work on every theme; their contact shadow shows on the light themes only. Photos work on every theme.
- Image sources, treatment and placeholders: Composition §6.

## Logo on every slide

Every slide carries the Signifi logo. Get the file and choose its color as README §3 Logo says.

- **PowerPoint and InDesign:** put the logo in the slide master and its layouts, not on individual slides.
- **Claude Slides and HTML decks:** these have no master, so the logo goes on every slide as markup: `<img class="slide-logo">` on content slides and section openers, the tag-line logo on the cover and closing (`.cover-logo`, `.cl-logo`).

Logo widths are set in `slides/deck.css` and nowhere else; PowerPoint masters use the same widths.

| Slide | Logo version | Position |
| --- | --- | --- |
| Cover, closing | With tag line ("Solutions Inc.") | Top-left at the content margin |
| Every other slide | Wordmark only | Bottom-right at the margin; on a photo slide, at the margin on the text side |

| Theme | Logo color |
| --- | --- |
| White, Warm White | Black (`signifi-logo`, `signifi-logo-tagline`) |
| Black | Reversed (`-reversed`) |
| Red | White (`-white`) |

- Keep 3 × "I" clear space around it. On a full-bleed photo, place it over a calm area in the version with the stronger contrast.
- **No page numbers.** Slides move between decks, and a number from one deck is wrong in the next. The logo is the only footer.
- **For agents building a deck:** check one cover, one light slide and one Black or Red slide to confirm the right logo shows on each ground.

## Color and charts

- One message per slide. If a slide needs more than ~40 words of body, split it.
- Red is the pointer: one red element per slide (a highlight, a key stat's rule, the graphic element), apart from the edge bar and Red slides. When a slide carries its own red element, its eyebrow steps back to `ink-muted` (`deck.css` does this).
- Charts: Premium Black and `gray-*` series, with one highlighted series: the one the slide is about, in Signifi Red, or, when that series is a saving, in green (`--green-700` for bars and fills, `--green-800` for its labels and other text). One highlight color per chart: never red and green together. Label values directly in Barlow; skip legends where you can.
- Never put body text on the pattern, on Gradient Mood below its top 40%, or on busy photo areas.

## Speaker notes

Every slide ends with `<aside class="notes">`. The slide shows the one idea; the notes hold what the presenter says.

```
Key message: one sentence, the takeaway.
Say:
- the why or so-what behind the headline
- the detail, source or example that is not on the slide
Transition: one line into the next slide.
[~45 sec]
```

- 60–150 words, in a spoken voice, first person plural. Add to the slide; don't repeat it.
- Anything cut from the slide goes here, so nothing is lost. A missing fact is a bracketed `[add: …]`, never invented.
- Stat slides: the source and what the number means in practice. Quote slides: who the person is and why it matters.
- The transitions, read in order, should sound like one talk. Give a time per slide and a total.

## PowerPoint

- Set the theme fonts to Headings **Inter Tight** and Body **Barlow**, using the weights in the README's Typography section, and embed the fonts when saving. Fallbacks follow the token stacks (Aptos for headings, Bahnschrift for body; Arial last). Decks sent to people outside Microsoft 365 go out as PDF so the fonts hold.
- Enter the six palette colors (white, warm white, premium black, signifi red, calm red, gray-600) as theme colors.
- Build the same layouts and themes as the HTML library; the logo goes in the master.
