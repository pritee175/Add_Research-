"""Second opinion on screen text: run RapidOCR over keyframes_v2 pictures and list text it sees (in 2 or more pictures)
that has no close match in screen_text.csv. Latin script only, so Hindi, Tamil etc. are NOT checked.
A listed line is a lead to review, not a confirmed miss; an unlisted ad is not proven complete.
Writes ad_dataset/screen_text_review/second_ocr_leads.csv. Needs: pip install rapidocr-onnxruntime
Usage (repo root): python scripts/second_ocr_check.py [AD_ID ...]   (default: every ad with keyframes_v2 pictures)"""
import collections, csv, difflib, pathlib, re, sys
from rapidocr_onnxruntime import RapidOCR

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / '.tmp' / 'keyframes_v2'
OUT = ROOT / 'ad_dataset' / 'screen_text_review' / 'second_ocr_leads.csv'


def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def known(text, blob):
    if text in blob:
        return True
    m = difflib.SequenceMatcher(None, text, blob, autojunk=False)
    return sum(b.size for b in m.get_matching_blocks() if b.size >= 3) / len(text) >= 0.75


have = collections.defaultdict(str)
for r in csv.DictReader(open(ROOT / 'ad_dataset' / 'annotations' / 'screen_text.csv', encoding='utf-8')):
    have[r['ad_id']] += norm(r['original_text']) + '|'
ocr = RapidOCR()
ads = sys.argv[1:] or sorted(p.name for p in SRC.iterdir() if p.is_dir())
found = []
for ad in ads:
    seen = {}
    for f in sorted((SRC / ad).glob('*.jpg')):
        result, _ = ocr(str(f))
        for _, text, score in result or []:
            key = norm(text)
            if float(score) >= 0.8 and len(key) >= 5 and not key.isdigit():
                e = seen.setdefault(key, [text, float(f.stem), 0])
                e[2] += 1
    leads = [(ad, t0, n, text) for key, (text, t0, n) in seen.items() if n >= 2 and not known(key, have[ad])]
    found += leads
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['ad_id', 'first_second', 'pictures', 'ocr_text'])
        w.writerows(found)
    print(ad, 'leads', len(leads), flush=True)
print('total leads', len(found), 'over', len(ads), 'ads ->', OUT)
