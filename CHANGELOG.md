# Changelog

## 3.3.0 (2026-12-23)

Written from a blind comparison with Anthropic's frontend-design skill (1.1.1), in which version 3.2.0 won four of six briefs and lost the dashboard and the board report. Both losses came from rules of this skill.

**Changed at the source**
- "A list is the fallback and comes last" pushed the ranked answer below an overview picture. Now the main view follows the question first: "which ones, in what order" is a ranked list, drawn well, on the first screen.
- "The parts of the answer beside it as figures" produced the stock row of count tiles. Now it is left out when the list already shows the counts.

**Added**
- **Short and deep** (`visual-excellence.md`): one home per fact, one way to see each thing, a length budget per kind of page, no closing run of price, questions and form by habit. The script prints the page length and what appears in three or more sections.
- **Claims:** a headline holds for every group it names (`claim-overreach`). Additions to the brief are marked or left out.
- **Plans the page proposes** are walked once as the person who carries them out.
- **Comparisons of two periods** are drawn over each other on one scale.
- **Template tells:** a dark header bar over a row of count tiles; a note marked by a bar down its left edge.
- **Five registry rows**, three with script checks: `name-mismatch`, `landmark-missing`, `markup-structure`, `claim-overreach`, `repetition`. On the 12 pages of the comparison the new checks named the same pages and faults as axe-core 4.14.1, with none on the pages it passed.

**Corrected after the second comparison, not tested again**
- The first draft of this version told reports to fold their full tables. That lost a brief: 14 of 20 judges named an open table as the first thing to change. A one-page report now ends with an open decision table.

**Fixed:** arrows such as the external-link sign are no longer counted as emoji.

**Registry:** 104 codes. **Tests:** fourteen acceptance tests, with one new page. Results of the comparison are in the README.

## 3.2.0 (2026-12-23)

One skill instead of two: Anthropic's frontend-design skill (version 1.1.1) was compared with this one point by point. What this skill lacked was added in its own words; what the comparison showed to be wrong or doubled here was changed or removed.

**Added**
- **Concept mode:** a quick first look, or two or three that differ in type, colour, opening and composition, measured at two widths and handed over as a concept.
- **`references/art-direction.md`:** the subject and its world before any style, three directions on six lines, the neighbour test (whatever a neighbouring product would also have been given is a habit and is replaced), no repeated looks between products, boldness spent once, one ornament taken away at the end.
- **Template tells:** ornamental wording (arrows after most links, facts joined by dots, word-dash-fragment labels, one accented word in a headline) as tell 13; the statistics hero, the same entrance on every section, the hover lift on every card, one grey shadow under everything and the newspaper costume join existing tells. The threshold stays at three.
- **Measuring script:** the decoration census counts `arrow_labels`, `dot_joined_lines`, `dash_labels` and `headings_with_accented_word`. They are candidates for the rating, never findings.
- **Wording:** one verb for an action from the menu to the history; names as the user sees them; one job for each piece of text.
- **Style sheet:** one owner for each property, so that section and component rules do not cancel each other.

**Changed**
- The example palette and the serif stack in build mode step 3 led towards the look that the tells list as a costume. They are replaced by five system stacks, none of them the standard answer, and examples marked as not to be reused.
- Library styles that AI tools fall back on count as a tell when neither the selection table nor the user chose them.
- The description covers design and concept requests, so that no second skill is needed for them.

**Removed**
- The art direction text in `SKILL.md`, now in the reference, and the two tells that `structure-typography.md` repeated.

**Not taken over**
- "Tinted near-black is a tell": dark themes here use a dark grey base on purpose. A near-black page without a reason is already covered by tell 11.
- The broadsheet look as a tell in every case: Swiss grid and Editorial are right for reports, so it counts only when nobody chose it.

**Tests:** twelve acceptance tests, with one new page. Concept mode was tried on one brief; the trial added its three first-screen checks. The benchmark in the README was not repeated.

## 3.1.0 (2026-12-14)

From feedback of a project that used the skill: a recurring market digest passed every measured check, and its owner still found it unfit. The comments he came for had no section, and each review linked to a profile page instead of the review.

- **The reader's questions.** A full audit walks up to five questions the reader brings to the page, taken from the brief and never from the page's own headings, beside the main task; every profile lists the usual ones. New registry rows: `question-unanswered`, `data-unshown` (collected and shown nowhere) and `scroll-depth` (the answer starts more than three screens down with nothing leading to it). Two "Not findings" rules no longer cover data the product already holds, or rows that stand for real items.
- **Verdict.** A task or question in the walk that was not completed, or not checked, caps the verdict at "Ship after fixing the top findings". `reportcheck.py` computes it and requires every "No" to name its finding.
- **Build mode, structure before style** (new step 2): an inventory of everything collected, a place for the answer to every question, two or three wireframes that differ in structure, an address for every view. A house template fixes the look, never the structure. On a redesign, a fresh agent on Opus proposes a structure from the brief, the questions and the inventory alone, without seeing the current page.
- **New profile:** monitoring digests and newsletters (`profile-monitoring-digest.md`).
- **Links to the item itself:** registry row `link-generic`, with a script check that lists the rows of a list that have no outgoing link of their own.
- **Measuring script:** `--views auto` measures every view of a page that shows one at a time, and without it the output names the views that were not measured; a local file may carry `?query#view`; the page length is printed in screens; the tab walk names stops that land under a fixed or sticky bar.
- **Fewer false candidates**, each met on a real page and each with a test. Controls inside a closed `<details>` are neither tested for focus nor pressed, and opening one counts as a change (current Chromium keeps a layout box for them, so they looked drawn). The focus test compares styles in the middle of the screen, clear of pinned bars. A control under a pinned column is tried again with its own box scrolled. A wrapping run of one-line labels is not a grid with a lone item. A word, date or link inside a wrapping sentence is not a part of a card. A link to a view is not a broken anchor. An address with a `#view` is loaded afresh for every control of the click census and measured from the top. The views of one document are not compared for style drift.
- **Checked on the two pages of that project.** The digest in its earlier single-page form is 34 screens long at 1280px and 72 at 360px; the script now says so and lists the rows that share one profile link. On the rebuilt page (seven views) version 3.0.0 listed 69 broken anchors, 32 controls it could not operate, 24 openers that "changed nothing", 26 controls without visible focus, 2 covered controls, 1 lone grid item and 2 card rows that were dates inside sentences. None was a fault. Version 3.1.0 lists none of them, adds 9 depth and 2 shared-link candidates, and every other count is the same.
- **Registry:** 99 codes. **Tests:** eleven acceptance tests, with two new pages.
- Not repeated for this version: the benchmark in the README (planted defects and blind comparisons of builds).

## 3.0.0 (2026-11-27)

- **Severity registry** `references/severity-registry.md`: 95 codes, each with one test, one severity and one tie-break. It replaces severity statements that were spread over 14 files and contradicted each other in places.
- **Measuring script** rewritten: check names equal registry codes; it clicks every control, walks the tab order, emulates iPhone and Android with safe areas, and checks dark, print, loading, empty and error views. It lists 83 of 117 planted test defects against 61 before.
- **Two new scripts:** `reportcheck.py` checks a report's format, codes and arithmetic before it is sent; `shotcheck.py` measures screenshots when there is no code.
- **Mobile:** `references/mobile.md` and a mobile app profile, with each platform figure cited and dated.
- **Build mode:** token block first, a usability plan, state views, a section on depth and finish (every section shows something, the heading states the answer, one view made for the data, status designed), and a rule never to recall a library from memory.
- **Style library:** twelve named styles with token blocks and computed contrast, for named styles, matching series and reports.
- **New references:** `usability.md`, `libraries.md`, `style-library.md` and `styles/`.
- **Switches:** the options of one segmented control or toggle get one width (`segment-widths`): a registry row, a script check and a build rule.
- **Fit of controls and scroll areas** (from feedback of a project that used the skill): three registry codes with script checks, `control-overflow` (a control wider than the box around it), `scroll-unexpected` (scrolling that no style rule asked for, or a scroll area stretched by elements nobody sees) and `scroll-nested`; the sticky header check now tests the effect.
- **Fonts and scrollbars:** when a font the page asks for is not installed, the script repeats the fit checks with a font of the same widths where one exists, otherwise with a wider font of the same kind as an upper bound; a further pass draws 15px scrollbars. Reports name the browser, the fonts drawn and the scrollbars, and never list fit as clean when the real font was not drawn.
- **Evidence for the eye:** close-ups at twice the size, one sheet per width, and a screenshot of every scroll area scrolled to its end.
- **Changes to an existing page:** `uicheck.py --baseline` compares with the page before the change; build mode measures before and after, also for small repairs, and has rules for a house style sheet laid over an existing page and for text that only screen readers get.
- **Tests:** `tests/` holds five acceptance tests with their pages (`python3 tests/run_tests.py`).
- **Corrections** to four factual statements: lists of links are not covered by the inline exception to the 24px target rule; relative luminance uses the threshold 0.04045; EN 301 549 is given with both its cited version (3.2.1) and the newer one; subgrid support is dated (every major browser since September 2023).
- Test results in the README. Audits: 584 of 585 planted defects found over 40 runs, no finding on the clean page. Builds: preferred to 2.0.0 builds in 44 of 54 blind judgements.

## 2.0.0 (2026-09-26)

- **Measuring script** `scripts/uicheck.py`: renders at 360, 768 and 1280px and measures 25 checks, including alignment faults (lone grid items, card rows and tile values off a shared line, control heights, nested radii, near-miss edges, padding asymmetry, media ratios, gutters, chip and icon sizes, sticky headers) plus a census of radii, shadows, type sizes and section paddings.
- **Alignment and consistency** reference with a global system block (type scale, spacing, gutters, radii, control heights, media ratios) and a measured check for each fault.
- **Visual quality** reference: rating scale, AI default looks (including the generic SaaS look), moves per page type. Scored on landing pages; advice on dashboards, reports, shops and apps.
- **Build mode** replaces prevention: art direction from three sketched directions, global system first, every figure computed and checked twice, measure-and-fix loop, cold self-review.
- **Precision:** new "What not to flag" rules (static-page wiring, latent issues, house font floors, WCAG 2.5.8 and 1.4.11 exceptions, missing dark mode, deliberate choices) and default severities for about 30 common findings. Scoring caps Polish at 5 points.
- **New profile:** analytics reports. Kids-app profile renamed `profile-kids-app.md`; all profiles updated.
- **Corrections:** `overflow-wrap: anywhere` over `break-word`, accurate `text-wrap` support, subgrid first, axe-core does not catch removed focus rings, current WCAG 2.2, EN 301 549 and European Accessibility Act status.
- Reference files reorganised: `consistency-tokens-nav.md` split into `alignment-consistency.md` and `navigation-icons.md`; `anti-slop-copy.md` split into `visual-excellence.md` and `content-honesty.md`.
- Benchmark results in the README.

## 1.1.0 (2026-06-15)

- New **simulate-the-user-first** method (`references/user-simulation.md`): walk the flow as the target user, a constrained user, and an edge-case-data user before the category sweep. It catches experiential failures a static scan misses (contradictory states, mislabelled scope, happy-path-only flows). Wired into the full-audit procedure.
- Three new **bundled category profiles**: SaaS / dashboard, marketing / landing, and e-commerce. The skill now switches profile by product type, with the universal defaults as the fallback.
- **Layout:** added the "fixed-width sibling starves a text column" rule (the fix is width, not `break-words`) to the typography/layout reference.
- Profiles standardised to a `profile-*.md` naming convention; profile section and README updated to list all bundled profiles.

## 1.0.0 (2026-06-10)

Initial public release.

- 15 audit categories across 10 reference files
- Three modes: full scored audit, quick review, silent prevention during UI coding
- Severity rubric (Blocker/Critical/Warning/Polish) with 0-100 scoring and verdict bands
- Durable-fix tooling map (lint rules and automated tests per failure family)
- Worked examples anchoring the finding format and report shape
- Example kids-app project profile doubling as a profile template
