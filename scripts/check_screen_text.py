"""Structural checks on screen_text.csv. Reads the data only; writes a review list.
A flag means "look at this ad", not "this ad is wrong".
Usage (repo root): python scripts/check_screen_text.py [--out FILE]"""
import argparse, collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
ANN = ROOT / 'ad_dataset' / 'annotations'
LANGS = {'English', 'Hindi', 'Mixed', 'Marathi', 'Bengali', 'Tamil', 'Telugu', 'Kannada', 'Malayalam',
         'Gujarati', 'Punjabi', 'unknown'}
FEW_ROWS, LONG_S, LONG_FEW_ROWS, SLACK_S = 2, 60, 5, 3

ap = argparse.ArgumentParser()
ap.add_argument('--out', default=str(ROOT / 'ad_dataset' / 'screen_text_review' / 'review_list.csv'))
args = ap.parse_args()


def rd(name):
    return list(csv.DictReader(open(ANN / name, encoding='utf-8')))


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


ads = {a['ad_id']: a for a in rd('ads.csv')}
usable = [i for i, a in ads.items() if a['main_label'] in ('promotional', 'preventive', 'unclear_mixed')]
rows = rd('screen_text.csv')
by = collections.defaultdict(list)
for r in rows:
    by[r['ad_id']].append(r)

flags = collections.defaultdict(list)   # ad_id -> [(priority, text)]
for ad in usable:
    n, dur = len(by[ad]), num(ads[ad]['duration_seconds'])
    if n == 0:
        flags[ad].append((1, 'no screen text'))
    elif dur and dur > LONG_S and n <= LONG_FEW_ROWS:
        flags[ad].append((1, f'long ad ({dur:.0f}s) with only {n} rows'))
    elif n <= FEW_ROWS:
        flags[ad].append((2, f'only {n} rows'))
    if dur is None:
        flags[ad].append((4, 'duration unknown, times not checked against length'))
seen = collections.Counter()
for r in rows:
    ad = r['ad_id']
    if ad not in ads:
        flags[ad].append((1, 'unknown ad_id'))
        continue
    s, e, dur = num(r['start_second']), num(r['end_second']), num(ads[ad]['duration_seconds'])
    if not r['original_text'].strip():
        flags[ad].append((2, 'empty text'))
    if s is None or e is None or s < 0 or e < s:
        flags[ad].append((2, 'invalid start/end time'))
    elif dur and e > dur + SLACK_S:
        flags[ad].append((2, 'text time past video length'))
    if r['language'] not in LANGS:
        flags[ad].append((3, f'unexpected language value: {r["language"]}'))
    seen[tuple(r.values())] += 1
for key, c in seen.items():
    if c > 1:
        flags[key[0]].append((2, 'exact duplicate row'))

out = pathlib.Path(args.out)
out.parent.mkdir(parents=True, exist_ok=True)
table = []
for ad, f in flags.items():
    a = ads.get(ad, {})
    problems = collections.Counter(t for _, t in f)
    table.append([min(p for p, _ in f), ad, a.get('main_label', ''), a.get('duration_seconds', ''), len(by[ad]),
                  '; '.join(t + (f' (x{c})' if c > 1 else '') for t, c in problems.items())])
table.sort()
with open(out, 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['priority', 'ad_id', 'label', 'duration_seconds', 'rows', 'problems'])
    w.writerows(table)
print(f'{len(rows)} rows, {len(usable)} usable ads, {len(table)} ads flagged -> {out}')
print('by priority:', dict(sorted(collections.Counter(t[0] for t in table).items())))
for t in table:
    if t[0] <= 2:
        print(t[0], t[1], t[2], t[3], t[4], t[5])
