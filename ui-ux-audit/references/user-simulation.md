# Method: walk the tasks and the reader's questions, then go down the registry

The registry catches broken rules. It does not catch a control that relabels the view without changing the
data, a button that leads somewhere its label did not promise, a flow that works on the happy path and
dead-ends on an empty result, or a screen that a first-time user cannot work out. Those appear only when the
page is used. The walk is measured as tasks, not judged by impression: can a first-time user finish, in how
many steps, and where do they hesitate.

## 1. Name the tasks and the questions

Take the main task from the profile (a visitor understands the offer and starts a trial; an operator finds what
needs attention; a reader gets the three conclusions; a shopper adds the right product and reaches checkout; an
app user completes the flow the screens show). Add at most two secondary tasks that the navigation promises
(reach a named section, go back, change a filter).

Then write down the questions the reader brings to the page: up to five, in the reader's words. Take them from
the brief, from what the user said the page is for and from the data it is built on; when none of these gives
any, use the "Questions to walk" of the profile. Never take them from the page's own headings and navigation: a
page always answers the questions it was organised around, and what it leaves out has no heading to remind you.
A report, a dashboard or a digest has several such questions, and the main task covers only the first.

## 2. Walk each task three ways

1. **First-time user.** Use only what the screenshots show. For each step name the element this user would
   press first, from its label and position alone; then confirm in the click census or the code what that
   element really does. Count the steps to the goal.
2. **Constrained user**, at least one: keyboard only (tab walk: order, visible focus, nothing unreachable);
   touch on a phone (target sizes, nothing on hover, nothing under a fixed bar); low vision (contrast, 200%
   zoom); colour-blind (is any meaning carried by colour alone?).
3. **Awkward data.** Use what the page itself can produce: a filter with no match, the empty form submitted, the
   longest name already in the data, a destructive action. Do not invent data the page cannot show; that goes
   under Verify.

Walk each question as the first-time user: from the first screen, name what you would press or how far you
would scroll, and count the steps and the screens until the answer starts. A question is answered when the page
states the answer in one place. Having to put it together from several sections is not an answer
(`question-unanswered`); an answer more than three screens down with nothing leading to it is `scroll-depth`.

## 3. Evidence the script gives you

The click census operates each distinct control once on a fresh copy of the page and reports what changed.
Read its flags as candidates:

| Flag | Registry row to check |
|---|---|
| `only_echoes_the_choice` (a selector changed only text that repeats the option) | `control-relabels` |
| `list_emptied_without_message` | `state-empty` |
| `removed_content_without_confirmation` | `destructive-no-confirm` (not when the same screen puts it back in one step) |
| `success_message_with_no_download_or_request` | `false-feedback` |
| `error_shown_by_style_only` | `state-error` |
| `label_and_destination_share_no_word`, `broken_anchor`, `broken_link` | `cta-mismatch`, `nav-broken` |
| `nothing_changed` | Wiring to confirm (or `other` when the page holds the data the control would act on) |

The tab walk gives the order of stops, backward jumps and stops that cannot be seen (`focus-order`); pointer
elements the keyboard cannot reach are under `keyboard-unreachable`; controls that stay covered are under
`control-obscured`. The script does not read meaning: whether "Add to basket" should work on an out-of-stock
item, or whether two figures describe the same thing, is for you to read.

For the questions, the run prints the page length in screens with the sections that start beyond the third
screen and have no link from the first screen or a menu (`scroll-depth`), and the rows of a list that share one
outgoing link (`link-generic`). The tab walk also names stops that land under a fixed or sticky bar
(`focus-order`). A page that shows one view at a time is measured view by view with `--views auto`; without it
the output names the views that were not measured, and they go under Verify.

## 4. Count hesitations

A hesitation is a point where a first-time user has to stop and work something out. Count only these, so that
two walks of the same page give the same number:

- two or more controls of equal visual weight compete for the next step (`primary-action`);
- the label of the needed control does not contain the word for what the user wants (`jargon`, `cta-mismatch`);
- the needed control is outside the first screen with nothing pointing to it, or hidden behind hover or a
  gesture (`hover-only`, `gesture-only`, `nav-hidden`);
- the screen does not say where the user is or how to go back (`nav-current`, `nav-back`);
- more than seven choices are offered at one step with no grouping (`overload`, `nav-structure`);
- an action gives no visible result within a second, or a result that is untrue (`false-feedback`);
- an error or empty state gives no next step (`dead-end`, `state-empty`, `state-error`);
- the answer starts more than three screens down and nothing on the first screen or in a menu leads to it
  (`scroll-depth`);
- the link beside an item opens a list or a profile, and the item has to be found again (`link-generic`).

## 5. Report it

```
## Task walk
| Task or question | Completed | Steps | Hesitations |
|---|---|---|---|
| Start a free trial | No: the button leads to the newsletter form (C3) | 1 | 2: two equal buttons (W2); label and destination differ (C3) |
| Reach Pricing on a phone | No: links hidden, no menu (C1) | - | 1 |
| What does it cost for a team of five? | No: prices are given per user and per month in two different sections (C4) | - | - |
```

Every "No" and every hesitation cites a finding ID; a hesitation with no registry row is not reported. A cell
you could not check reads "not checked", never a guessed pass. A "No" or a "not checked" in this table caps the
verdict at "Ship after fixing the top findings" (`reportcheck.py` computes it).
