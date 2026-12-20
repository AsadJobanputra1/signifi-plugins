# Slide styles

Presenters differ: some lead with photos, some with numbers, some say as little as possible. A style is a named preset that picks the deck's light base, the variant to use by default for each layout in `LAYOUTS.md`, and a few density limits. A brief picks one style (and one structure from `STRUCTURES.md`); the outline can still name a different variant for a single slide.

Styles only choose among the themes and variants the library has. They never add colors, fonts, sizes or layouts. The limits below sit inside `../Composition.md` (one idea per view, 6-word headlines, 40-word blocks) and `../Presentations.md` (themes, rhythm, photo slides); where a style is stricter, the style wins.

## The four styles

| Style | In one line | Suits |
| --- | --- | --- |
| `standard` | Red section openers, numbers on rules, real photos beside the claims | The default. Sales reps presenting live to an operations audience |
| `photo-led` | Real settings carry the story; the words sit beside them | First meetings and site-walk follow-ups, where the audience must picture the locker in their own building |
| `data-led` | Numbers and sources first; tables and bars over pictures | Finance, procurement and IT reviewers; business cases; decks read without a presenter |
| `minimal` | The fewest words: one line per slide, white space, no decoration | Executives and sponsors; short slots; decks forwarded upward |

## Light base

| | `standard` | `photo-led` | `data-led` | `minimal` |
| --- | --- | --- | --- | --- |
| Light base | White | Warm White | White | White |

Every light slide in the deck takes the base; Black and Red slides alternate with it (`../Presentations.md`, Themes).

## Layout → default variant

| Layout | `standard` | `photo-led` | `data-led` | `minimal` |
| --- | --- | --- | --- | --- |
| `cover` | `default` | `photo` | `default` | `default` |
| `agenda` | `default` | `default` | `default` | (skip) |
| `section` | `default` | `image` | `default` | `minimal` |
| `statement` | `photo` | `photo` | `large` | `large` |
| `quote` | `default` | `photo` | `default` | `default` |
| `stat` | `shape` | `default` | `shape` | `default` |
| `stat-trio` | `default` | `photo` | `rows` | `default` |
| `stat-4` | `default` | `default` | `default` | (use `stat-trio`) |
| `feature-3` | `default` | `rows` | `numbered` | `cards` |
| `feature-6` | `default` | `default` | `default` | (use `feature-3`) |
| `compare-2` | `bars` | `bars` | `bars` | `bars` |
| `process-3` | `default` | `default` | `default` | `default` |
| `timeline-5` | `default` | `line` | `default` | `line` |
| `matrix` | `default` | `default` | `default` | `default` |
| `venn` | `default` | `default` | `default` | `default` |
| `product` | `callouts` | `default` | `callouts` | `default` |
| `screen` | `desktop` | `desktop` | `desktop` | `desktop` |
| `gallery-2` | `default` | `default` | `default` | `default` |
| `gallery-3` | `default` | `default` | `default` | `default` |
| `gallery-6` | `default` | `default` | `default` | (use `gallery-3`) |
| `photo-split` | `default` | `default` | `default` | `default` |
| `photo-full` | `default` | `default` | (skip) | `default` |
| `case-study` | `default` | `default` | `default` | `default` |
| `table` | `default` | `default` | `default` | `default`: one main-deck table where the structure needs it (the `pilot-proposal` scorecard, the `business-case` assumptions), 5 rows or fewer; any other table goes to the appendix |
| `team` | `default` | `default` | `default` | `default` |
| `closing` | `default` | `default` | `default` | `default` |
| Heading block | `hd-eyebrow` | `hd-eyebrow` | `hd-number` | `hd-plain` |

The appendix divider is `section/minimal` in every style.

## Density

| Limit | `standard` | `photo-led` | `data-led` | `minimal` |
| --- | --- | --- | --- | --- |
| Words per slide, headline included (notes excluded) | 50 | 35 | 70 (tables and sources included) | 20 (the one main-deck table excepted) |
| Images per slide | 0–1 | 1 on every content slide; full-height photos still follow the photo rhythm (`../Presentations.md`) | 0–1; a chart counts as the image | 0–1, only when the image is the point |
| Stats per slide | up to 3 | up to 3 | up to 4, each with its source on the slide | 1 (`stat`) |
| Body text | `slide-body`, 2 lines a block | one line a block | `slide-body` or `slide-small` | none beyond one supporting line |
| Main-deck length (see STRUCTURES.md) | as the structure | as the structure | as the structure, more in the appendix | the low end of the range |

Everything cut to meet these limits moves to the speaker notes or the appendix (Composition §7).
