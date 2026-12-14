# Profile: Monitoring Digests and Newsletters

Severities are set only in `severity-registry.md`; the codes in brackets below are its rows.

Pages that come out again and again and tell a team what happened since the last time: market and competitor
radars, news and media monitors, customer-feedback digests, weekly status and incident summaries, release
notes for a team. Unlike a report, there is no single argument: the reader returns with the same few questions
every issue and wants today's answers fast. Unlike a dashboard, the content is items (news, changes, comments),
not live measures. These rules override the universal defaults.

Detection: an issue date or period in the title; entries that each carry a date, a source and a subject; words
such as digest, radar, monitor, newsletter, weekly or bulletin; or the user saying so. A house template, when
one exists, is the source of truth for fonts, colours, tile and figure blocks: audit execution within it, and
judge the structure by this profile.

Main task: see what is new since the last issue and what needs action, in two minutes.

Questions to walk (replace with the brief's own): what is the most important thing this time; what changed
since the last issue; what did each party we follow do (competitors, suppliers, regulators); what are people
saying about us and about them; what should we check or do, and on what evidence.

Simulation personas: a team member opening the issue on Monday morning to find what touches their own area; a
manager with two minutes before a meeting, on a phone; an analyst who has to open the source of one item and
quote it.

## Overrides: the answer first, the archive behind it

- **The first screen is an overview, not the start of a list**: the lead item with its key figure, the few
  other signals, a count for each group of items, and what to check this week. A digest that opens with the
  first of eighty entries is `purpose-unclear`; a reader question with no place on the page is
  `question-unanswered`.
- **One view per question, each with an address and a count** (prices, competitors' actions, customer voice, our
  own coverage, agenda), instead of one page in the order the sources were read. Each tab shows how many items
  its view holds, so an empty view is known before it is opened.
- **What is new is marked.** The period is stated once, and a switch narrows it (this week, four weeks, the
  whole period). A group with nothing new says so; it does not disappear (`state-empty`).
- **Everything collected has a place** (`data-unshown`). Our own items and the others' are shown side by side,
  never one of them alone: complaints about us beside complaints about competitors, our prices beside theirs.
- **Filters by who, where and when apply to every view at once**, stay in view and show what is switched on.

## Overrides: every item can be checked

- **Each item carries its date, its source and whom it is about**, in one fixed anatomy.
- **The link opens the item itself**: the comment, the review, the article, the price page; never the profile,
  the feed or the home page it came from (`link-generic`, Critical on this profile). Where an item has no
  address of its own, the page says so once beside the list.
- **A quotation is the source's own words in the source's language**; a summary is marked as a summary.
- **Every recommendation names its evidence**: each "what to check" cites the items it rests on and links to
  them.
- **Method is one view away**: which sources were read, for what period, how many items were read and kept, and
  what was left out.

## Overrides: counts and patterns

- **Counts agree everywhere** (`figures-disagree`): the tile, the tab, the heading of the list and the number of
  rows shown under the current filters.
- **A visual wherever the items form a pattern**: who did what as a matrix, campaigns on a calendar, items per
  week as bars, prices on one board. A list is for reading one item; a pattern is for seeing all of them.
- **Language and locale** follow the readers' language for dates, numbers and currency; the page `lang` matches.

## Visual quality for digests

Exceptional digests look like an edited publication: one lead, a clear order of importance, one anatomy for
every item so that the eye learns where the date, the source and the subject sit, and visuals that carry the
patterns. Within a house template, raise quality through hierarchy, the lead, the item anatomy and the views,
not new colours or fonts.

When building one, start from the reader's questions (build step 2), give every view an address, measure every
view (`uicheck.py --views auto`), and open three links at random to confirm that each shows its own item.

## What not to flag here

Long lists inside a view that opens with their summary and a filter; dense rows; 12px source lines; a single
deliberate dark header band from the house template; rows that share a link because they are lines of one
source (prices from one price list); no chart where there are fewer than five items.
