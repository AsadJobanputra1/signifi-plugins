# Layout and content principles

General rules for composing any Signifi view: a slide, a website section, a brochure panel, a social tile. They come from the minimalist slide-design method in AJ's plugin. They're written to work at any size, and Signifi's own brand rules (tokens, type, color proportions) sit on top of them. Where the two differ, the brand rule wins; those cases are marked **Signifi**.

> **One view, one point.** Each view makes one point in few words, shows it with one strong visual, and leaves plenty of empty space. The detail lives one step away (see "Where the detail goes").

---

## 1. Content before layout

**The rewrite test.** Before designing any view, write it as:
`Headline (6 words or fewer) + one supporting sentence + one visual`
If you can't, the content isn't ready: split it into two views or cut it.

1. **One idea per view.** A slide or web section that needs two headlines is two slides or two sections.
2. **The headline is the message.** 2–6 words, two lines at most. A reader who sees only the headline should get the point. **Signifi:** sentence case in sales copy and on the web; Title Case only for the brand vision and campaign taglines; stat labels are also Title Case (see Voice in the README). **Exception to the word cap:** quoted brand statements (the brand vision and campaign lines, including those on the HD Locker brochure) keep their full wording.
3. **Short text blocks.** About 40 words or fewer per block, and at most 3 short paragraphs in a view. Cut to the claim and its proof.
4. **Numbers are heroes.** When a stat is the point, set it big (`stat`), with a one-line label and an optional two-line note.
5. **Eyebrows add context, not content.** Uppercase, tracked, 2–6 words (`label` style, `sg-eyebrow`): "ENTERPRISE DEVICE MANAGEMENT", "CASE STUDY".

## 2. Groups of 1, 2, 3 or 5

Prefer groups the eye can count at a glance. This is a strong preference, not a ban: when the content really comes in another number, keep it and give it a layout built for that number.

| Count | Use for |
| --- | --- |
| **1** | A hero statement, a quote, a single big number, one product |
| **2** | A comparison (before/after, people/business), two stats, two people, two text columns |
| **3** | Pillars, features, steps or phases, contact methods |
| **5** | Timelines and milestones |

- Before using **4, 6, 7 or 8**, try to merge, split or cut to a preferred group. If the number is real (four results, six products), use a layout made for it: four as one clear row, six as two clear rows of 3. Seven and eight belong in navigation only.
- Lists longer than 5 are for navigation only (agenda, contents, a site's footer links): single-line rows, 8 at most.
- **Same structure for every item in a group:** label → short title → 1–3 lines of body, in the same order, at the same length, with the same image size.

**Signifi note:** the HD Locker benefits panel has 8 features. On its next revision, cut it to 6 (two rows of 3) or 3, and move the rest into the detail (§7).

## 3. Space and grid

- **Whitespace is the material.** About 40–50% of every view is empty. If a view feels full, remove elements; never shrink text below body size to fit.
- **12-column grid** for every format. Common splits:
  - **50 / 50**: image half, text half (or two panels on different grounds).
  - **60 / 40**: large image with a text column.
  - **2/3 + 1/3**: a list or timeline with a tall image beside it.
- **Margins scale with the canvas:** about 7% of the width at the sides and 12–15% of the height top and bottom on slides; at least `space-6` (40px) on desktop web, `space-4` on mobile. **Signifi:** 40px is the minimum edge for page furniture (the logo). Headlines and body sit inside the wider content margin.
- **Only images bleed.** Photos and color blocks may run to one or more edges; text never does.
- **Alignment:** left-aligned by default. Centre only single-focus views (a closing statement, an offer card). Right-align only text that sits against a left image.
- **Vertical rhythm:** title block at the top, content anchored at the bottom or vertically centred. Leave at least 1.5× the headline size between headline and content. **Signifi:** never less than `space-6` (40px).

## 4. Hierarchy

- **One visual focus per view:** one dominant image, number or headline. Secondary images are thumbnails, about 1/6 of the view at most.
- **At most 3 type sizes per view**, plus the eyebrow. Use one display face for headlines and big numbers and one text face for everything else. **Signifi:** Inter Tight for headlines, Barlow for body, numbers and labels.
- **Text measure:** 45–60 characters per line for body (about `max-width: 34ch` at body size).

## 5. Color rhythm

**Slides:** themes and their rhythm are set in `Presentations.md` (Themes) and nowhere else. The rules below are for web pages and brochures.

- Grounds stay light and calm: `surface`, `surface-alt`, `surface-raised`. Alternate them between consecutive views so no two neighbours look identical.
- **The accent covers about 10% of a content view or less**: one highlight, one action, one graphic element.
- **Full-color views are the high points:** a Calm Red panel or Premium Black ground is for covers, web hero and CTA bands. That's at most one per view, and never two in a row.
- **A dark content view is an occasional emphasis.** A section or panel may take a Premium Black ground to stress one thing (a statement, a quote, one big number). Never two dark views in a row. Calm Red stays on covers, hero and CTA bands.
- Check contrast on every ground: body text 4.5:1 or better (see the README's accessibility notes).

## 6. Imagery

- **Every view gets one dominant visual.** In a minimal layout the image does the emotional work.
- **Write a one-line brief per visual** before sourcing it: `role · aspect ratio · subject · composition (where the empty space for text is) · type`.
  Example: `hero · 4:5 · HD Locker in a warehouse aisle, worker scanning in, empty floor on the left · photo`.
- **One art direction per piece.** Pick one photography style, one crop logic and one treatment, and reuse them for every image so mixed sources read as one set. **Signifi:** natural, warm, uncluttered light; units off-centre on a thirds line; red only on the logo and the unit's screen (see Imagery in the README).
- **Sources, in order:** (1) Signifi's own photography and renders (`brand/assets/`, `assets/images/`: check `PROVENANCE.md`) and files the user supplies; (2) code-drawn visuals: the quarter-circle graphic element, big type as image, a simple chart, or a flat diagram with countable parts; (3) a labelled placeholder when nothing fits. No stock or generated images.
- **Treatment:** clean rectangles, either inset inside the margin or full bleed (one per view). No rounded corners, shadows or borders on photos; never stretch them; no clip art or decorative icon sets. People get the same crop and background tone throughout. Partner logos sit in equal-size white or `surface-alt` boxes.
- **Placeholders, not weak substitutes.** When the right image doesn't exist yet, fill the exact slot with `surface-alt` and an eyebrow-style label: `PHOTO · HD Locker installed at client site · 16:9`. Keep a list of every placeholder and stand-in image to replace.

## 7. Where the detail goes

Minimal views stay complete because the detail moves one step away rather than disappearing:

| Format | The view shows | The detail lives in |
| --- | --- | --- |
| Slides | The one idea | **Speaker notes** for every slide (format: `Presentations.md`, Speaker notes) |
| Website | The claim and proof | An expandable panel, a "Learn more" link to a detail page, or a downloadable spec sheet |
| Brochure | Headline, stats, benefits | The spec sheet or back page: dimensions, capacity, integrations, certifications |

Anything cut while applying §1–2 (extra bullets, extra items, caveats) goes into that detail layer, so nothing is lost. Where a fact is missing, leave a visible `[add: …]` marker rather than inventing it.

## 8. Section patterns

**Slides:** the slide layouts are defined in `slides/LAYOUTS.md`, and the guide to choosing one is in `Presentations.md` (Choosing a layout). The table below is for web sections and brochure panels only.

**Web sections and brochure panels:** pick a pattern by what the view must do. A web section is a full-width band, content in the 12-column grid, stacking to one column on mobile. Vary patterns and grounds from one view to the next.

| Purpose | Composition | Group | Signifi parts |
| --- | --- | --- | --- |
| **Opener / hero** | Image or color panel on one side (about 45%), eyebrow + 2–3-line headline + 2-line intro on the other | 1 | HeroPanel, SectionHeading |
| **Statement** | Eyebrow, large headline in the left half, short body below, image right | 1 | SectionHeading |
| **Comparison** | Two columns of equal weight under one title (people / business, before / after) | 2 | SectionHeading + two text blocks |
| **Pillars / features** | 3 columns, or a title left with 3 rows right (thumbnail + title + 2-line body) | 3 | FeatureGrid (3 items) |
| **Stats** | Title, 2–3 stats (number → label → 2-line note), optional image strip | 2 or 3 | StatBlock |
| **Single big number** | Title + narrow body, one large number | 1 | StatBlock (one) |
| **Process** | Title, 3 numbered steps in a row | 3 | SectionHeading + step items |
| **Timeline** | 5 milestones on a thin line (date bold + 1–2-line note) | 5 | Barlow dates, `ink-muted` notes |
| **Product intro** | Large image (about 55%) + eyebrow, name, short body, one action | 1 | ProductCard, Button |
| **Quote / proof** | Eyebrow (who), large quote (4 lines or fewer), small image or logo beside it | 1 | Inter Tight Regular quote |
| **Partners / clients** | Title, a row of equal logo boxes, each with a short caption | 5 | equal logo boxes on `surface-alt` |
| **Contact / closing / CTA** | Strong ground, one large line, 3 contact items or one primary Button | 1 or 3 | Calm Red or Premium Black band, Button |

Type styles for each format are in **Web** and **Brochures**. If no pattern fits, build one from the same parts: one title block, one dominant visual, one valid group.

## 9. Checklist

- Each view has one idea, and its headline says it in 6 words or fewer (quoted brand statements excepted).
- Groups are 1, 2, 3 or 5 items where the content allows (navigation lists 8 or fewer), with matching structure and length.
- No text block runs over about 40 words; nothing is shrunk below body size.
- About 40–50% whitespace, one dominant visual, at most 3 type sizes.
- Only images and color blocks bleed; margins are respected.
- The accent covers about 10% of the view or less; full-color grounds appear on covers, hero and CTA bands, plus the occasional dark view, and never twice in a row (slides: `Presentations.md`).
- Consecutive views vary in pattern and ground.
- All imagery follows one art direction. Placeholders are labelled, and every photo is Signifi's own or the user's.
- The detail layer exists: speaker notes, a detail page or a spec sheet.
- Text contrast meets WCAG AA on every ground.
