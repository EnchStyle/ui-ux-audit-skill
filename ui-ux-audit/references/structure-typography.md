# Categories 1 to 3: Typography, Layout and Spacing, Visual Hierarchy

Severities are set only in `severity-registry.md`; the codes in brackets below are its rows.

Examples use plain CSS with Tailwind equivalents where common. Alignment across components (shared
edges, card rows, baselines, orphans, widows, radii, control heights) is in
`alignment-consistency.md`; this file covers what happens inside a block.

## Category 1: Typography and text breaking

- **Overflow from long tokens.** Emails, URLs, IDs, hashes and compound words push flex and grid
  children wider than their container. Fix: `min-width: 0` (`min-w-0`) on the flex child holding text,
  `minmax(0, 1fr)` grid tracks, and `overflow-wrap: anywhere` on user content. `overflow-wrap:
  break-word` (Tailwind `break-words`) is not enough: it breaks only after layout and does not shrink
  the min-content width, so the track still widens. `flex-shrink: 0` on icons and avatars.
- **A control starving a text column.** A badge, toggle or button group sharing a row with text takes
  width from it, collapsing a sentence into a one-word-per-line ribbon or breaking a timestamp or email
  mid-value. `min-width: 0` controls how text wraps, not how much room it gets: the fix is width. Give
  the text its own row at narrow widths and move the control below it; stack a value under its label
  instead of `justify-content: space-between`. Verify at 360px with real long content (`text-clipped`, `text-spill`
  or `text-overlap` when the text is cut, spills or collides).
- **Truncation needs all three parts**: `overflow: hidden`, `text-overflow: ellipsis`,
  `white-space: nowrap` (Tailwind `truncate`), or `line-clamp` for several lines. Truncated values
  expose the full value on hover, focus or copy.
- **Line length** 45 to 75 characters for reading text (`max-width: 65ch`). The script measures characters per line and
  lists paragraphs over 90 (`line-length`).
- **Families**: one, or two that are plainly different in structure; two similar sans faces look like a mistake.
  How to choose them is in `art-direction.md`.
- **Line height**: about 1.5 to 1.65 for body text (serif text at the upper end), 1.1 to 1.25 for headings. Display type at
  `line-height: 1` clips descenders and accents (ą, ę, į, ų in Lithuanian); use at least 1.1.
- **Type size**: body reading copy 16px on reading pages; secondary copy 13 to 15px is fine; data
  labels, chart ticks and table headers at 12px are normal in dense data UI. Rendered text below 12px is
  `small-text`; body reading copy below 16px on a reading page is `other`, Polish.
  Inputs below 16px make iOS zoom on focus.
- **Letter spacing**: add tracking to all-caps labels; none on lowercase body; tighten large display
  sizes slightly.
- **Tabular figures** (`font-variant-numeric: tabular-nums`) for timers, prices, scores and table
  numbers, so digits do not jitter. Some system fonts already have equal-width digits; the property
  costs nothing and protects the rest.
- **Heading levels** in order (h1, h2, h3); the tag is structure, the class is size. A section meant
  for another page starts at h2.
- **Font loading**: `font-display: swap` plus a metric-matched fallback (`size-adjust`) so text neither
  vanishes nor jumps. Named fonts that never load (no `@font-face`, not a system font) mean the design
  was never seen as intended (`other`, Polish). Fonts merely missing on the audit machine are a different thing:
  the script lists them; name the stand-in in the report.

## Category 2: Layout and spacing

- **Spacing on the scale.** Values off the 4 or 8px scale (`13px`, `gap-[7px]`) usually paper over a
  layout problem: find the cause before changing the number.
- **One owner per gap.** A parent's `gap` or `space-y` plus a child's margin doubles gaps; section
  margins defined on both neighbours double them too. Prefer `gap` in flex and grid.
- **Rules that cancel each other.** A section class and a component class that both set padding or margin leave
  the result to order and weight, and the space between two sections comes out doubled or missing. Give each
  property one owner and keep selectors to one class. Seen from outside it shows as `section-rhythm` or
  `heading-proximity`: look for the clash before changing a number.
- **Fixed heights on variable content** clip text as soon as it grows. Use `min-height` or let
  content size the box; fixed heights are for media and decorative regions.

## Category 3: Visual hierarchy

- **One primary action per view.** Several sibling actions of identical weight with no clear
  main one make users stall (`primary-action`, `overload`).
  Content lists, navigation and tables are exempt.
- **Size, weight and contrast follow importance.** The largest, highest-contrast element is the most
  important one. A primary CTA at 60% opacity beside full-contrast decoration is inverted hierarchy.
- **Hero discipline** (landing pages): the headline, subline and primary CTA fit the first screen at
  1280 × 800 and at 360 × 740; headline two lines or fewer on desktop; at most four text elements.
  Supporting proof, logos and features move below.
- **Scan paths.** Key information and the primary action sit where eyes land (top left to right, then
  down); nothing essential stranded bottom right in a dense grid.
- **Repetition and labels** (the same section shape again and again, a small uppercase label above every
  heading) are counted as template tells in `visual-excellence.md`, not here.
- **Dividers, outlines and numbers carry meaning**: a rule separates two things that differ, a number marks a
  real order. One that says nothing about the content goes.
- **Whitespace is structure.** Group with proximity before boxes and borders; space inside a group is
  smaller than space between groups.
