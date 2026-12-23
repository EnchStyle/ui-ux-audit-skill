---
name: "ui-ux-audit"
description: Designs, builds and audits interfaces: landing pages, websites, dashboards, analytics reports, digests, shops and mobile apps (iPhone, Android, React Native, Flutter, installable web apps). One skill for the whole job, in place of a separate frontend design skill: it finds a distinctive visual direction, builds it, then measures the rendered page. Use whenever the user asks to design, build, restyle or mock up a page, screen, dashboard, report or component, wants a concept, a new look or something that does not look templated or AI-made; and whenever they ask to audit, review, critique, fix or polish one, or say 'looks off', 'is this ready to ship', 'make it look high-end'. Catches broken or shifting layouts, misaligned cards and values, orphaned words, clipped text, missing states, poor contrast, small targets, dishonest charts, confusing navigation and generic visuals. Skip it for one-line edits. Includes measuring scripts, a severity registry, a style library and product profiles.
---

# UI/UX Audit

One skill for the whole job, on the web and on phones: find a look that belongs to the product (concept), build
it without the problems AI tools ship (build), and find those problems in what exists (audit).

Most AI interface failures share one cause: the model writes a plausible picture of one state at one width,
never sees the render, and carries no design system from one component to the next. The cure is to measure the
render instead of reasoning about it, to hold every element to one system, and to score with one fixed table so
that two audits of the same page agree.

## Modes

| Mode | When | Read | Run |
|---|---|---|---|
| **Full audit** | "audit this", "is this ready to ship", "full review" | This file, `references/severity-registry.md`, the matching profile, `references/user-simulation.md`. Open a category reference only for a registry row you marked present or could not decide | `uicheck.py` (or `shotcheck.py` for images), then `reportcheck.py` on the report |
| **Quick review** | A question about one element or one symptom | This file and the registry rows the question touches; at most two category references | `uicheck.py` when there is a page to render |
| **Concept** | A first look, a new visual direction, a hero or a few options to compare, with speed asked for or implied. When in doubt between this and Build, build | This file (Concept mode), `references/art-direction.md`, the template tells in `references/visual-excellence.md` | `uicheck.py` at two widths |
| **Build** | Creating, restyling or changing a page, screen, flow or component. A repair to an existing page counts, however small it looks: measure before and after (step 8) | This file, the matching profile, `references/art-direction.md` or `references/style-library.md` (step 3 says which), `references/visual-excellence.md`, `references/usability.md`; `references/libraries.md` before using any library; `references/mobile.md` for phone screens | `uicheck.py` until clean |

Read what the mode lists and no more: a skipped file loses its rule, and loading everything buries the rules
that matter. A matching profile overrides the general rules wherever it says so.

## Step 1: measure the render

```
python3 <skill>/scripts/uicheck.py page.html --out out/                              # web page
python3 <skill>/scripts/uicheck.py page.html --views auto --out out/                 # a page that shows one view at a time
python3 <skill>/scripts/uicheck.py s1.html s2.html s3.html --device iphone --out out/ # phone screens (or android)
python3 <skill>/scripts/shotcheck.py shots/*.png --platform ios --out out/            # screenshots only
```

`uicheck.py` renders at 360, 768 and 1280px (or the phone), in the dark scheme too when the page has dark
styles, and writes `out/checks.json`, first-screen and full-page screenshots, one sheet of close-ups per width
in `out/crops/` (control groups, form rows and panel edges at twice the size) and, for each scroll area, a
screenshot scrolled to its end. It prints candidates under the same codes the registry uses, then a focus test,
a tab walk, a click census (every distinct control operated once), the page length in screens, the figures to cross-check, a census of
tokens and decoration, the fonts that were not available, the environment, and a **run id**. It also draws the
page with stand-ins for missing fonts and with real scrollbars; what only those passes list is marked
`_font-check` and `_scrollbars`. Other inputs: an address works like a file; `--attr data-theme=dark` for themes
switched by an attribute; `--states loading,empty,error`; `--print`; for a page that needs a build step, bundle
it first and say what stood in for what.

- **Candidates are not findings.** Confirm each on a screenshot or in the code. What you cannot confirm is
  dropped or goes under Verify. Open `checks.json` when the output says more items are there.
- **Look at every screenshot, close-up sheet and scrolled-to-the-end screenshot.** The script cannot see
  hierarchy, crowding, or whether the design has an idea. A button cut off at a panel edge is a few pixels on a
  full-page image, and a full-page image of an app shell is one screen: the close-ups and the end-of-scroll
  images are where those show.
- **A view that was not drawn was not measured.** A page that shows one view at a time (tabs, sections switched
  by the address) is measured view by view with `--views auto`. When the output says "views NOT measured", run
  it again with that option or list those views under Verify; never write them under Clean.
- **A stand-in font is not a pass for fit.** With a missing font the main passes show what a visitor without it
  sees, not what the house font does to the layout. Fit counts as measured only where the output says a font of
  the same widths drew the text. What the font pass lists with a wide stand-in is a risk: Verify, with its code.
  With no stand-in at all, fit goes under Verify, never under Clean.
- **The script does not judge meaning.** Read and look for: chart honesty (axis start, how series are told
  apart), figures that should agree (use the figures list), claims and copy, meaning carried by colour alone,
  charts drawn on canvas, and every usability row.
- **A fix is finished only when a new run no longer lists it.** Quote the new run id.
- **No browser available:** read the code, write "no browser: estimates only" in Checked, and call the score
  provisional.
- **Screenshots only** (a design, a native app): run `shotcheck.py`; it says which numbers are measured and
  which are estimates. Judge only what an image shows; put the rest under Verify; call the score provisional.
- **Native app source** (Swift, Kotlin, React Native, Flutter): follow `references/mobile.md`.

Never report a measurement you did not take, a selector you did not see, or a screenshot you did not open.
The scripts are in `scripts/` beside this file. Never say that one is missing or could not run without quoting
the command you tried and the error it gave.

## Step 2: walk the tasks and the reader's questions (full audits)

Name the page's main task (the profile says what it is) and the questions the reader brings to the page: up to
five, in the reader's words, taken from the brief and the data behind the page, never from the page's own
headings (the profile lists the usual ones). A page always answers the questions it was organised around; what
it leaves out has no heading to remind you. Walk each as `references/user-simulation.md` describes: as the real
user, as a constrained user, and with awkward data. Use the click census and tab walk as evidence of what each
control does. Record whether each task can be completed and each question answered, in how many steps, and each
hesitation.

## Step 3: go down the registry

Take `references/severity-registry.md` from top to bottom once. For every row: present, absent, or Verify.
One finding per code; severity from the table. Category references explain what to look for and how to fix:

| Registry group | Reference |
|---|---|
| Reach, layout and text | `structure-typography.md`, `interaction-responsive-a11y.md` |
| Accessibility | `interaction-responsive-a11y.md`, `color-states-forms.md` |
| States and behaviour | `color-states-forms.md`, `motion-performance.md` |
| Honesty and data | `content-honesty.md`, `data-viz-tables.md` |
| Consistency | `alignment-consistency.md` |
| Usability and navigation | `usability.md`, `navigation-icons.md` |
| Mobile | `mobile.md` |
| Visual quality | `visual-excellence.md`, `art-direction.md`, `style-library.md` |

## Scoring

**Score = 100 − 12 per Blocker − 8 per Critical − 4 per Warning − at most 5 for all Polish, floored at 0.**
Do not add it up by hand: `scripts/reportcheck.py` prints the score line and verdict computed from your findings.
Verdicts: 90 to 100 Ready to ship; 70 to 89 Ship after fixing the top findings; 40 to 69 Significant rework;
below 40 Do not ship. Any Blocker means Do not ship. A task or question in the walk that is not completed, or
not checked, caps the verdict at Ship after fixing the top findings, whatever the score: a page that fails its
own task is not ready. Screens that form one task are one flow with one score;
unrelated pages are scored separately and never averaged.

## Visual quality rating

Every full audit gives one rating, decided by what can be counted (the tells are listed in
`references/visual-excellence.md`; the script's decoration census counts several of them):

1. **Inconsistent**: two or more of `radius-drift`, `section-rhythm`, `gutter-drift`, `type-scale-drift`,
   `shadow-drift`, `style-drift` are present.
2. **Generic template**: three or more template tells.
3. **Competent but forgettable**: fewer than three tells, but the design has no idea of its own: it is the
   platform or framework default look. Test: name one designed element made for this product (a layout device,
   a type treatment, an illustration or chart style, a signature component). A logo, a single icon, the subject
   matter and platform-standard components do not count. If none can be named, it is this rating.
4. **Distinctive with slips**: one can be named (name it), with consistency or visual findings at Warning or
   above.
5. **Exceptional**: one can be named, with nothing above Polish in those groups.

Take the first that applies. Only rating 2 on a landing page is scored (the single Warning `visual-generic`,
because tells can be counted); every other rating, on every profile, is advice. When there is a house template or brand system, its fonts
and colours are fixed: judge execution inside it and never propose new ones.

## Report (full audit)

Write exactly this shape, then pass the draft to the checker on standard input and fix what it lists until it
prints OK: `python3 <skill>/scripts/reportcheck.py - --checks out/checks.json <<'DRAFT'` … `DRAFT`. No report
file is needed; the report is your reply.

```
# UI audit: <page or flow>
**Score:** 100 − (B×12) − (C×8) − (W×4) − min(5, P) = NN/100
**Verdict:** <band>
**Profile:** <name>. **Style:** <the house template or brand system the user named, or "none given">
**Checked:** uicheck run <id> (<browser, fonts drawn, scrollbars: the words the script prints>) at <widths or device>, <light and dark>; <n> screenshots viewed; walk of <n> controls; <limits, and the user's own environment where it was not reproduced>
**Visual quality:** <rating>: <one line why>
**Top 3:** <ID and title; ID and title; ID and title>

## Blockers (N)
## Critical (N)
## Warnings (N)
## Polish (N)
## Task walk
<task or question | completed or not | steps | hesitations, citing finding IDs>
## Visual quality
<the rating, the element that makes the page specific or the tells counted, and two to four concrete moves>
## Verify (N)
<what the input could not confirm, each with the code and severity it would take>
## Wiring to confirm
<one line listing inert controls a static page cannot have>
## Clean
<one line: registry groups checked with nothing found>
## Durable fixes
<one to three tools from durable-fixes.md, each as a sentence to paste into a coding assistant>
## Questions
<at most three, each with the assumption made>
```

Findings under Blockers, Critical and Warnings:

```
**C2 [contrast-text] Hero subline is too pale to read** (`.hero p`; 360, 768, 1280)
**Found:** <the fact, with the measurement or the code line>
**Why:** <who it hurts and how, one line>
**Fix:** <the smallest concrete change>
```

Polish findings take one line: `**P1 [widow]** <where>. Fix: <change>.` IDs run B1, C1, W1, P1 in order. The
code in brackets is the registry code. Omit a section only when it is empty (Task walk always stays). About
1 200 words for a page and 1 500 for a flow with up to ten findings, plus 40 words for each finding beyond ten and 25 for each row of the walk beyond three:
an audit nobody finishes reading fixes nothing. If it does not fit, shorten Why and Fix; never drop a finding
to save words. No text before the first line.

## Quick review

One line first: how many issues and the worst. Then two to five findings in the finding format, most severe
first. Cover the whole element asked about (its layout, its figures against the script's cross-check list,
its states), not only the symptom named. End with at most two lines on what depends on code you did not see. About 400 words, no score.

## Concept mode

A quick, daring answer to "what could this look like". It trades completeness for speed, and says so.

1. Follow sections 1 to 4 of `references/art-direction.md`. Build the chosen direction; when the user asks for
   options, build two or three as separate files that differ in type, colour, opening and composition.
2. Build the first screen and one further section, with the token block of build mode step 3 at the top, the
   user's content or sample content labelled as sample, and hover and `:focus-visible` styles. The honesty rules
   hold in full: no invented customer, quote, logo or figure presented as real.
3. Run `python3 <skill>/scripts/uicheck.py page.html --widths 360,1280 --no-walk --out out/` and clear
   page-overflow, content-cut-off, text-clipped, text-spill, text-overlap, contrast-text, focus-missing,
   motion-reduce and widow on headings. The script cannot see the idea, so check three things on the
   first-screen screenshots: the signature is inside the first screen at both widths, not cut off below it; no
   band is half empty at 1280; and where the output lists a missing font, the look still holds in the stand-in
   (if not, load a web font from `references/libraries.md` or change the stack). Then take one thing away
   (section 5).
4. Hand over in about 100 words: the idea, what the neighbour test changed, the run id, and this line: "Concept
   only: tablet width, states and the full walk were not checked." Offer to build it out. Building it out is
   build mode from step 1 with the same token block.

## Build mode

1. **Profile and brief.** Pick the profile. Write one sentence saying what the screen is for and who uses it;
   it appears on the first screen in the user's words, as the subline of a landing page and beside the heading
   elsewhere. On a dashboard or a report the heading is the answer itself ("4 deliveries are running late", "Revenue
   rose 6% in the quarter"); controls such as filters come after the answer, not before it. Then
   write down the questions the reader brings (three to five, in their words; the profile lists the usual
   ones): they decide the structure in step 2.
2. **Structure before style.** Decide what goes where before deciding how it looks. A house template fixes the
   look and never the structure.
   - *Inventory.* List every group of content and data the page can draw on and mark each one shown, summarised,
     or left out with the reason. Nothing that was collected drops out silently (`data-unshown`).
   - *A place for every answer.* For each reader question, name where its answer starts and what on the first
     screen leads to it. The first screen answers the main question and points to the others. The order of the
     page is the order of the reader's questions, never the order in which the data was collected.
   - *Two or three structures.* Sketch two or three arrangements that differ in structure, not in look (one
     page in sections; an overview with views; a feed with filters; our own beside the others'), each as a text
     wireframe of the first screen and a list of its views. Build the one that answers the questions in the
     fewest steps. When rebuilding an existing page, or when the content has more than about five groups, show
     the wireframes to the user and let them choose before any styling; when nobody is there to ask, choose
     and show the alternatives in the handover.
   - *One home per fact, and a length.* Give every fact, list and figure one place where it is shown in full, and
     set the length budget from Short and deep in `references/visual-excellence.md` (landing page 5 screens,
     dashboard 3, one-page report 3). Merge or drop sections until the plan fits, before any code.
   - *The ordered answer first.* When the main question is "which ones, in what order", the ranked list with its
     reasons stands on the first screen, laptop and phone; the overview picture follows it.
   - *Views get addresses.* When the page shows one view at a time, every view has an address (`#prices`), a
     count in its tab when it holds a list, and the same filters as the others.
   - *Second pass on a redesign.* When rebuilding an existing page in a session that can start agents, start
     one fresh agent on Opus before choosing (`model: "opus"`: the pass needs fresh eyes more than the strongest
     model; a session that already runs on Opus or a cheaper model uses its own). Give it only the brief, the
     reader's questions and the inventory; never the current page, its screenshots or your own wireframes. Ask
     for the structure it would build, as a text wireframe of the first screen and a list of views, and the
     three things the reader looks for first. Take what is better than yours. Where agents cannot be started,
     say in the handover that the second pass was not run: a second attempt of your own is not independent.
     Skip it for repairs and new pages, and when the user asks to keep the run cheap.
3. **Art direction first, then one token block.** A house template or brand system, when there is one,
   replaces these choices of look, never the structure chosen in step 2.
   When the user names a style or a mood, wants several pages or products to match, or
   the page is a report or analysis, take the style from `references/style-library.md` (its table chooses when
   no name is given) and make it this product's as that file says. Otherwise follow
   `references/art-direction.md` before any code: the subject and its world, three directions that differ in
   more than colour, the most specific one that stays clear, then the neighbour test, which removes whatever
   you would also have given to another product.
   Either way, write the result as one token block in the form the style files use (fonts, seven sizes,
   colours including `--ok`, `--warn` and `--bad`, radii, shadows; a light and a dark set for dashboards,
   reports and apps) as the first thing in the style sheet. Components use only its values, and every screen
   of a flow carries the same block: that is what stops drift between screens.
   Then list the sections and, beside each, the view it will show (Depth and finish in
   `references/visual-excellence.md`): a section planned as words alone needs a reason.
4. **Plan for use** (`references/usability.md`): one main action per screen, a next step always visible,
   navigation that shows where the user is and how to go back, plain labels, advanced options tucked away.
5. **Real content, computed figures.** Use the user's content or sample content labelled as sample. Compute
   every displayed number in code from the source data, recompute a sample a second way, and make every
   section use the same method; describe the method in a short note. Never invent a figure, a customer, a quote
   or a logo. Titles and captions follow the filters. Test every headline against each group and period it covers
   ("each parcel" is wrong when one channel fell), and walk any plan the page proposes as the person who carries
   it out. An action keeps one verb from its button through the
   dialog, the confirmation and the history (`references/content-honesty.md`).
6. **Libraries** only from `references/libraries.md`, themed to the style tokens, never left on their defaults,
   never recalled from memory.
7. **Every state and width.** Loading, empty, error, disabled and long content; 320 to 1440px, or the phone
   sizes in `references/mobile.md`. A page with states reads `?state=loading|empty|error` from its address
   and shows that state, so the script and the user can see each one.
8. **Measure.** `python3 <skill>/scripts/uicheck.py page.html --widths 320,360,768,1280,1440 --states loading,empty,error --out out/`
   (add `--device` for phone screens; pass every screen of a flow in one call to get the style-drift
   check; a page that shows one view at a time gets `--views auto`, so that every view is measured).
   Fix until these are empty: page-overflow, content-cut-off, control-obscured, text-clipped, text-spill,
   text-overlap, contrast-text, false-feedback, focus-missing, keyboard-unreachable, name-missing, label-placeholder,
   alt-missing, heading-order, zoom-blocked, hover-only, media-unsized, card-rows, tile-baseline,
   control-heights, segment-widths, grid-lone-item, radius-nested, heading-proximity, safe-area, style-drift, and widow on
   headings, control-overflow, scroll-unexpected, scroll-nested, table-sticky, name-mismatch, landmark-missing and
   markup-structure, in the `_font-check` and
   `_scrollbars` passes too: a layout that only fits a narrow stand-in font, or only without scrollbars, does
   not fit. `link-generic` is empty too, unless the rows are lines of one source, and `scroll-depth` lists no
   section that answers a reader question. Compare the page length with the budget, and give each line under "shown
   in three or more sections" one home.
   Run again after every fix. Clear a candidate by repairing the element, never by deleting the
   detail it sits in.
   Keep the first clean run (`cp out/checks.json out/baseline.json`) and run every later change set with
   `--baseline out/baseline.json`, repairs made for accessibility included: a fix for one row can break another
   (hidden text that stretches a panel, a label that widens a switch). Clear every line it prints under
   "regression" before handing over. The run also lists fonts that were not available: its screenshots show what visitors
   without those fonts will see, so if a display face has fallen back to a default-looking one, change the
   stack until the stand-in still looks intended.
   **A house or framework style sheet laid over an existing page**: take the baseline first. A shared component
   class (callout, card, note) restyles everything inside it, so weight, size and padding of any control in
   it change too: wrap text in text components, and measure again every control that ends up inside one (the
   regression pass lists controls whose type or padding changed). Search both style sheets for class names
   they share (`.title`, `.body`, `.note`): the system's type rule will land on the page's layout element.
9. **Look as a stranger.** From the first-screen screenshots alone answer: what is this, who is it for, what is
   the main action, where am I, what is the largest thing on the screen? If any answer needs the code, fix the
   design. Then take each reader question in turn: where does its answer start, and what on the first screen
   leads there?
   Then go through the eight checks and Depth and finish in `references/visual-excellence.md` on the
   full-page screenshots, section by section.
   Last, judge the page cold: look at the 1280 and 360 screenshots as a design director seeing it among ten
   competitors, and score visual distinctiveness, clarity, craft and finish from 1 to 10. If distinctiveness
   is below 8, change the direction (type, palette, composition, signature), not just details; if finish is
   below 8, add the view that is missing in place of a weaker one, inside the length budget. Then take one ornament away (`references/art-direction.md`,
   section 5) and measure again.
10. **Hand over** in about 250 words: the file, the structure and why (with the alternatives when the user did
   not choose, and what the second pass changed or that it was not run), the direction or style and why, with what the neighbour test changed,
   the run id with the environment
   the script prints (browser, fonts drawn, scrollbars), what passed, what was not reproduced of the user's own
   environment (their browser and system, the house font), assumptions, at most three questions. No audit report.

Pre-flight checklist (the failures that slip through most often):

1. Flex children holding text have `min-width: 0`; grid tracks use `minmax(0, 1fr)`; user content uses
   `overflow-wrap: anywhere`.
2. Headings use `text-wrap: balance`; key headlines also have `&nbsp;` between the last two words.
3. Sibling cards align inner rows with `grid-template-rows: subgrid`, or reserved heights and pinned footers.
4. Fixed sets divide evenly into the column count at every breakpoint, or the last item spans the row.
5. Inner radius = outer radius − inset; one control height per size; one width for the options of a switch; one media ratio per set.
6. Every control has hover, `:focus-visible` and active states; nothing essential appears on hover only.
7. Loading, empty, error and completion states exist; an empty result is never drawn as zeros;
   `[hidden] { display: none !important }`, so that no display rule shows a message that is marked hidden.
8. Contrast: 4.5:1 for text, 3:1 for large text and for the edges that identify a control.
9. Labels sit above fields; errors are text beside the field, never colour alone.
10. Images and embeds have `width` and `height` or `aspect-ratio`.
11. Motion uses transform and opacity, 150 to 300ms, and stops under `prefers-reduced-motion`.
12. Numbers use tabular figures, right-aligned in tables with matching headers, one format per metric.
13. Charts: a title that states the point, axis titles with units, bars from zero, direct labels, never colour
    as the only signal.
14. Phones: a viewport meta tag that allows zoom, a menu for anything hidden, safe-area padding on fixed bars,
    44px (iPhone) or 48px (Android) controls, fields at 16px or more.
15. Copy is specific; buttons are verbs naming the outcome; prices show currency, period and tax.
16. Text for screen readers only: `position: absolute; top: 0; left: 0; width: 1px; height: 1px; margin: -1px;
    overflow: hidden; clip-path: inset(50%); white-space: nowrap`, inside a `position: relative` cell, row or
    label. With no positioned parent nearby it is placed against a distant one and stretches that box.
17. One scroll area per region, never one inside another that scrolls the same way. In an app shell the page
    does not scroll and each panel has exactly one inner scroller. To clip a panel sideways use
    `overflow-x: clip`; `overflow-x: hidden` alone makes it scroll down as well, and `overflow: hidden` hides a
    stretched scroll area without removing it.
18. A long table keeps its header in view by sticking to whatever scrolls: no overflow box around a table that
    scrolls with the page. On phones a wide table becomes stacked rows, or pages of 15 rows or fewer in a
    sideways scroller with the first column sticky.
19. A switch or button row in a narrow panel: label above, options of one width, room to spare in the font pass.
20. One owner for each property: a section's padding is set by one rule. A type rule (`.section`) and an element
    rule (`.cta`) that both set it cancel each other by order or weight. Keep selectors to one class, put shared
    rules before specific ones, and never settle a clash with `!important`.
21. All content sits in `header`, `nav`, `main` or `footer`; an `aria-label` starts with the words written on the
    control; `ul`, `ol` and `dl` hold only their own items; an empty table corner is a `td`.
22. Every reader question has a place where its answer starts, reachable from the first screen; every view has an
    address; every row that stands for one item links to that item, not to the list or profile it came from.

## Profiles

Choose the profile from the content or the user's words, read it before auditing or building, and name it in
the report. Use one; when a page mixes two, use the one that fits its main job. When none fits, use no profile:
the general rules apply and the visual rating is advice.

- **Marketing / landing**: `references/profile-marketing-landing.md` (includes pricing pages).
- **SaaS / dashboard**: `references/profile-saas-dashboard.md` (tools operated daily).
- **Analytics report**: `references/profile-analytics-report.md` (data pages read, presented or printed).
- **E-commerce**: `references/profile-ecommerce.md` (storefronts and checkout).
- **Mobile app**: `references/profile-mobile-app.md` (native, cross-platform and installable web apps).
- **Children's learning app**: `references/profile-kids-app.md` (touch-first, ages 4 to 9).
- **Monitoring digest**: `references/profile-monitoring-digest.md` (recurring news, market, feedback and status
  digests and newsletters).

A new profile copies the structure of an existing one: a `Detection:` line, a source-of-truth note, the main task, the questions to walk, a simulation persona, and `## Overrides:` sections that state only differences.

## Honesty

State what the input could not confirm: real screen-reader output, a real device, touch latency, network
timing, fonts that were not available. A named gap beats a guessed pass. Never score what you could not see.

`references/examples.md` has worked findings at every severity; `references/durable-fixes.md` maps failure
families to the tools that stop them returning.
