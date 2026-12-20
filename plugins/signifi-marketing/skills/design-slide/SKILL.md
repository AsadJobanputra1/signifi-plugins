---
name: "design-slide"
description: "How to build, theme and check a Signifi deck or slide from the Signifi slide library: layouts by ID, the four themes, photo slides, logo, speaker notes, render checks. Use for every Signifi sales deck, slide, restyle or report-to-slides; the rules themselves live in brand/Presentations.md."
user-invocable: false
---

# Design a Signifi deck

Outside Claude Code (Codex, ChatGPT), read `../../PLATFORMS.md` first: it maps the paths, tools and agent names used here.

This skill is the procedure. The rules are in the brand files below and nowhere else: when this skill and a brand file seem to differ, the brand file wins. The brand is already supplied: never ask for colors, fonts or a logo.

## 1. Read, in this order

All paths are under `${CLAUDE_PLUGIN_ROOT}/brand/`.

1. `Presentations.md`: the deck guide (canvas, themes and rhythm, choosing a layout, photo slides, logo, charts, speaker notes, PowerPoint).
2. `Composition.md`: one idea per view, groups, whitespace, hierarchy, imagery and placeholders.
3. `slides/LAYOUTS.md`: the layout IDs and their slots. Open the sample in `slides/layouts/` for every layout the outline uses.
4. `slides/STYLES.md` for the brief's style (light base, default variants, density), and `slides/STRUCTURES.md` for its structure.
5. `README.md` §3 Logo, §4 Color, §5 Typography; `tokens.css` is the only source of colors, fonts and sizes.
6. Images: `brand/assets/` and `${CLAUDE_PLUGIN_ROOT}/assets/images/` (check `PROVENANCE.md` for what each file shows). No stock or generated images.

## 2. Plan each slide

For every slide, write one line before building:

```
03 · stat-trio/photo · t-white · photo-left · "More devices per dollar" · hero image: hd-locker-office.jpg
```

- **Layout:** the outline's ID, or choose one with the questions in Presentations.md (Choosing a layout). Unnamed variants come from the style.
- **Theme:** the style's light base, Black or Red, starting from the sample's `data-suggest`. Check the whole run: one light base, never two Black or Red slides in a row, never two photo slides in a row, about one photo slide in four at most.
- **Image:** a one-line brief per visual (Composition §6). Product images on a white box (the desk kiosk) only on the light base. Where nothing fits, a labelled `.placeholder`.
- **Words:** the rewrite test (Composition §1). If the slide fails it, split or cut, and move what was cut to the notes.

## 3. Build

**Claude Slides format,** in `<doc>/deck/project/`:

- `deck.json`: order, title, faces (Inter Tight, Barlow). In a team the lead owns it.
- Stylesheets: copy `brand/tokens.css`, `brand/components/bundle.css` and `brand/slides/deck.css` into `deck/project/` as `tokens.css`, `bundle.css` and `slides.css`. The deck's own `deck.css` starts with `@import url("tokens.css"); @import url("bundle.css"); @import url("slides.css");` and holds only deck-specific rules, never a token value.
- One `<section id="<id>" class="slide l-<id> v-<variant> t-<theme>" data-layout data-variant>` per slide in `slides/<id>.html`, built like its sample. `t-black` slides also carry `data-theme="dark"`. Photo slides take `photo-left` when the photo goes left.
- The logo on every slide, in the version for its theme (Presentations.md, Logo). No page numbers.
- Images: copy each one into `deck/project/assets/` and point to it as `../assets/<file>` (the samples' `../../assets/…` paths only work inside `brand/slides/layouts/`).
- Speaker notes in a final `<aside class="notes">` on every slide, in the format in Presentations.md.
- If no layout fits, say so instead of inventing one; new layouts are added to the library through `/signifi-marketing:update-knowledge`.

**PowerPoint,** when the brief asks for it: build the same layouts and themes with the pptx skill, the logo in the master, fonts and colors as Presentations.md (PowerPoint) says.

## 4. Check

Render every slide at 1920×1080 with headless Chrome or Playwright and look at it:

- nothing overflows, nothing sits below y 920 or outside the 128px margin, nothing is smaller than `slide-small`;
- one red element per slide (the edge bar and Red slides excepted);
- the right logo version on each theme;
- the theme and photo rhythm over the whole deck.

If you can't render, estimate heights (line height × lines), leave a margin, and say plainly that you estimated.

## 5. Report

End with:

- the slide plan (section 2), as built;
- an **image list**: every placeholder and stand-in image to replace, with slide, slot, aspect ratio and subject;
- the total speaking time from the notes;
- anything that didn't fit, and what you cut to the notes.
