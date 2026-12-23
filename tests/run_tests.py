#!/usr/bin/env python3
"""Acceptance tests for ui-ux-audit/scripts/uicheck.py and reportcheck.py. For maintaining the scripts:
the folder is not part of the installed skill.    python3 tests/run_tests.py

1  fixture-a          the switch outgrows its padded box once the missing house font is replaced by a wider one
2  fixture-b          a fixed panel scrolls by accident; the hidden texts are named as the cause; the nested scroller is listed
3  fixture-b-fixed    the repaired panel: no unexpected scroll, no nested scroll
4  --baseline         the switch is reported as having left its box since the run before the padded box was added
5  fixture-b-clipped  overflow: hidden alone still leaves a stretched panel, and it is reported
6  fixture-c          --views auto finds the two views beside the opening one and measures each as its own screen
7  fixture-c          four correct layouts are not reported: buttons in a closed menu, marks under a pinned column,
                      a wrapping chart key, a date inside a wrapping sentence
8  fixture-c#reviews  eight rows share two outgoing links: link-generic, reported by the view that draws the list
9  fixture-d          the real forms of the same faults are still reported, with page depth and stops under a bar
10 fixture-c          the click census reports links to views as opening views, none as a broken anchor
11 reportcheck        a task or question that was not completed caps the verdict
12 fixture-e          ornamental wording is counted in the census, and its look-alikes are not
13 fixture-f          names that leave out the visible words, content outside page regions, lists and tables built wrong;
                      none of them on fixture-e, whose markup is right
14 fixture-f          a price and a name shown in three sections are listed once each, a name shown in two is not
"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); UIC = os.path.join(HERE, '..', 'ui-ux-audit', 'scripts', 'uicheck.py'); TMP = tempfile.mkdtemp(prefix='uicheck-tests-')


def run(page, name, *extra):
    js = os.path.join(TMP, name + '.json')
    p = subprocess.run([sys.executable, UIC, os.path.join(HERE, page), '--widths', '1280', '--height', '917', '--no-walk', '--quiet', '--json', js, *extra], capture_output=True, text=True)
    if not os.path.exists(js):
        sys.exit('uicheck did not run: ' + (p.stderr or p.stdout)[-300:])
    return json.load(open(js, encoding='utf-8'))


def items(res, check):
    return [(name, i) for rec in res['pages'].values() for name, r in rec['passes'].items() for i in r.get(check, [])]


results = []
def test(n, title, ok, detail):
    results.append(ok); print(f"{'PASS' if ok else 'FAIL' if ok is False else 'SKIP'}  {n}  {title}: {detail}")


a = run('fixture-a.html', 'a'); fit = next(iter(a['pages'].values()))['fit']; hits = [(n, i) for n, i in items(a, 'control-overflow') + items(a, 'content-cut-off') if 'seg' in i.get('sel', '')]
if 'Arial Nova' not in fit['fonts_not_available']:
    test(1, 'switch outgrows its box with the real font', None, 'Arial Nova is installed on this machine, so the main pass already measures the real font')
elif not any(fit['font_pass'].values()) and not hits:
    test(1, 'switch outgrows its box with the real font', None, 'no wide font (DejaVu Sans, Verdana) is installed here to stand in for Arial Nova')
else:
    test(1, 'switch outgrows its box with the real font', bool(hits), '; '.join(f"{n}: {i['over_px'] if 'over_px' in i else i['cut_px']}px past {i.get('box') or i.get('cut_by')}" for n, i in hits) or 'not reported')

b = run('fixture-b.html', 'b'); su = [i for _, i in items(b, 'scroll-unexpected') if 'side' in i['sel']]; sn = [i for _, i in items(b, 'scroll-nested')]
test(2, 'accidental scroll of the fixed panel', bool(su) and any('sr-only' in c for i in su for c in i.get('stretched_by_unseen_elements', [])) and bool(sn),
     (f"{su[0]['sel']} scrolls {su[0]['scroll_height']}px in {su[0]['client_height']}px, stretched by {su[0]['stretched_by_unseen_elements']}; nested: {[(i['inner'], i['outer']) for i in sn]}" if su else 'not reported'))

f = run('fixture-b-fixed.html', 'b-fixed'); left = items(f, 'scroll-unexpected') + items(f, 'scroll-nested')
test(3, 'repaired panel is clean', not left, 'no unexpected scroll, no nested scroll' if not left else str(left)[:200])

run('fixture-a-before.html', 'a-before'); r = run('fixture-a.html', 'a-after', '--baseline', os.path.join(TMP, 'a-before.json')); g = next(iter(r['regression'].values()))
moved = [c for c in g.get('control_left_its_box', []) if 'Gautoms' in c['control']]
test(4, 'regression pass sees the switch leave its box', (bool(moved) if any(fit['font_pass'].values()) or hits else None),
     (f"{moved[0]['now']} (before: {moved[0]['before']}) in {moved[0]['passes']}" if moved else 'not reported' if any(fit['font_pass'].values()) else 'needs the wide-font pass, which could not run here'))

c = run('fixture-b-clipped.html', 'b-clipped'); st = [i for _, i in items(c, 'scroll-unexpected') if 'side' in i['sel']]
test(5, 'clipped panel that is still stretched', bool(st), (f"{st[0]['sel']}: {st[0].get('stray_px')}px stretched by {st[0]['stretched_by_unseen_elements']}" if st else 'not reported'))


# ---- views, look-alikes and their real forms (3.1.0)
RPC = os.path.join(HERE, '..', 'ui-ux-audit', 'scripts', 'reportcheck.py')
def run2(page, name, *extra):
    js = os.path.join(TMP, name + '.json')
    p = subprocess.run([sys.executable, UIC, os.path.join(HERE, page), '--quiet', '--json', js, *extra], capture_output=True, text=True)
    if not os.path.exists(js):
        sys.exit('uicheck did not run: ' + (p.stderr or p.stdout)[-300:])
    return json.load(open(js, encoding='utf-8')), p.stdout

v, _ = run2('fixture-c.html', 'c-views', '--views', 'auto', '--widths', '360,768,1280', '--no-walk'); names = list(v['pages']); found = sorted(n.rsplit('#', 1)[1] for n in names if '#' in os.path.basename(n))
test(6, 'views found and measured', len(names) == 3 and found == ['prices', 'reviews'], f"{len(names)} screens measured; views beside the opening one: {found}")

alike = {k: items(v, k) for k in ('focus-missing', 'control-obscured', 'grid-lone-item', 'card-rows')}; listed = {k: i for k, i in alike.items() if i}
test(7, 'correct layouts are not reported', not listed, 'none of the four is listed' if not listed else str(listed)[:220])

lg = {n: [i for r in rec['passes'].values() for i in r.get('link-generic', [])] for n, rec in v['pages'].items()}; where = sorted(os.path.basename(n) for n, i in lg.items() if i); rows = {i['rows_with_no_link_of_their_own'] for i in lg.get(next((n for n in names if n.endswith('#reviews')), ''), [])}
test(8, 'rows that share a link', where == ['fixture-c.html#reviews'] and rows == {8}, f"listed by {where}; rows with no link of their own: {sorted(rows)}")

d, _ = run2('fixture-d.html', 'd', '--widths', '360,768,1280', '--no-walk'); dp = next(iter(d['pages'].values()))['passes']
parts = {i.get('part') for _, i in items(d, 'card-rows')}; tw = dp['1280'].get('_tab_walk', {})
real = {'grid-lone-item': any('tiles' in i['sel'] for _, i in items(d, 'grid-lone-item')), 'card-rows (button and amount)': {'a.btn', 'span.amount'} <= parts,
        'focus-missing': any(str(i).startswith('button.quiet') for _, i in items(d, 'focus-missing')), 'control-obscured': any('bar' in i.get('covered_by', '') for i in dp['360'].get('control-obscured', [])),
        'scroll-depth': any('Terms and conditions' in i.get('examples', []) for _, i in items(d, 'scroll-depth')), 'stops under the bar': bool(tw.get('stops_under_a_bar')), 'no link-generic': not items(d, 'link-generic')}
test(9, 'real faults are still reported', all(real.values()), 'all seven hold' if all(real.values()) else 'missing: ' + ', '.join(k for k, ok in real.items() if not ok))

w, out = run2('fixture-c.html', 'c-walk', '--widths', '1280'); walk = next(iter(w['pages'].values())).get('walk', [])
opens = [x for x in walk if x.get('opens_view')]; broken = [x for x in walk if x.get('broken_anchor')]; stuck = [x for x in walk if 'Timeout' in (x.get('not_operated') or '')]
test(10, 'links to views in the click census', bool(opens) and not broken and not stuck and 'views NOT measured' in out, f"{len(opens)} links open a view, {len(broken)} broken anchors, {len(stuck)} controls that could not be pressed; without --views the output says the views were not measured: {'views NOT measured' in out}")

draft = lambda verdict: f"""# UI audit: fixture
**Score:** 100 − (0×12) − (1×8) − (0×4) − min(5, 0) = 92/100
**Verdict:** {verdict}
**Profile:** Monitoring digest. **Style:** none given
**Checked:** no browser: estimates only
**Visual quality:** Competent but forgettable: platform defaults
**Top 3:** C1 show the reviews of competitors

## Critical (1)
**C1 [question-unanswered] Reviews of competitors are shown nowhere** (`#reviews`)
**Found:** the data file holds 60 reviews of competitors; the page shows none.
**Why:** the reader cannot compare.
**Fix:** one list of every review with a filter for whose it is.
## Task walk
| Task or question | Completed | Steps | Hesitations |
|---|---|---|---|
| See what is new | Yes | 1 | 0 |
| What do customers say about competitors? | No: their reviews are shown nowhere (C1) | - | - |
"""
def rc(text):
    return subprocess.run([sys.executable, RPC, '-'], input=text, capture_output=True, text=True)
a1, a2 = rc(draft('Ready to ship')), rc(draft('Ship after fixing the top findings'))
test(11, 'a failed question caps the verdict', a1.returncode == 1 and 'Ship after fixing the top findings' in a1.stdout and a2.returncode == 0 and a2.stdout.startswith('OK'),
     f"score 92 with one question not answered: 'Ready to ship' is {'refused' if a1.returncode == 1 else 'accepted'}, 'Ship after fixing the top findings' is {'accepted' if a2.returncode == 0 else 'refused: ' + a2.stdout[:120]}")

e, _ = run2('fixture-e.html', 'e', '--widths', '360,1280', '--no-walk'); ep = next(iter(e['pages'].values()))['passes']
want = {'arrow_labels': 4, 'dot_joined_lines': 3, 'dash_labels': 2, 'headings_with_accented_word': 2}; got = {w: {k: ep[w]['_census']['decoration'].get(k) for k in want} for w in ('360', '1280')}
test(12, 'ornamental wording in the census', all(g == want for g in got.values()), f"counted {got['1280']}" if all(g == want for g in got.values()) else f"wanted {want}, counted {got}")

f2, _ = run2('fixture-f.html', 'f', '--widths', '1280', '--no-walk'); fp = next(iter(f2['pages'].values()))['passes']['1280']; NEW = ('name-mismatch', 'landmark-missing', 'markup-structure')
names13 = sorted(i['sel'] for i in fp['name-mismatch']); marks = sorted(i.get('issue') or i['sel'] for i in fp['markup-structure']); loose = [i.get('elements_outside_every_region') for i in fp['landmark-missing']]; clean = [k for k in NEW if ep['1280'].get(k)]
ok13 = names13 == ['#wrong-name'] and marks == ['#wrong-dl', '#wrong-ul', 'header cell with no text'] and loose == [1] and not clean
test(13, 'names, page regions and lists', ok13, 'one name, one loose paragraph, three lists or tables; none on fixture-e' if ok13 else f"names {names13}, markup {marks}, loose {loose}, on fixture-e {clean}")
rep = {x['shown']: x['sections'] for x in fp['_census']['repeated_in_sections']}
test(14, 'facts shown in three sections', rep == {'€24': 3, 'Harbour Road': 3}, f"listed {rep}")

bad = [r for r in results if r is False]
print(f"{len([r for r in results if r])} passed, {len(bad)} failed, {len([r for r in results if r is None])} skipped"); sys.exit(1 if bad else 0)
