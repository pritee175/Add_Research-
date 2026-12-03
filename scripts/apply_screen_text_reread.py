"""Apply the 2026-12-01 AI re-read of screen text. Appends missing rows and fixes one wrong row; rows are marked
ai_reread (read by an AI from video pictures, NOT checked by a person). Writes the change log first. Safe to run twice.
Rule used: captions/subtitles, end cards, slogans, warnings, pack brand text and message posters are added; incidental
scenery (shop signs, newspaper props, caps, timecodes) is not.
Usage (repo root): python scripts/apply_screen_text_reread.py"""
import csv, io, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ad_dataset' / 'annotations' / 'screen_text.csv'
LOG = ROOT / 'ad_dataset' / 'screen_text_review' / 'changes_2026-12-01.csv'
STATUS = 'ai_reread'

new = []


def add(ad, start, end, text, kind, lang='English'):
    new.append([ad, float(start), float(end), text, kind, lang, STATUS])


# B_0049: full subtitle track, read from enlarged bottom strips of all kept pictures
# (three lines already in the file are not repeated). Spelling is kept as shown on screen.
SUBS = """0.5|Drunk
2|as described by the urban dictionary
3|refers to a state
4.5|where in,
7|to keep from falling of the earth
8.5|sounds hilarious
10|doesn't it?
10.5|it's equally fun
11|to be drunk too
13|try it,
13.5|drink
15|feel your body
16|from your nose
17|to your toes
19|like a whirlpool
20|of colours and laughter
21.5|go on
23|drink!
25|one great session
26|with your buddies
27|take a few more shots
28|before picking up your car keys
29.5|yes
31|do so
32|why not?
33|we are young and wild and free,
34|right?
35|get into that driver's seat
37|and rear up the engine
37.5|pump up the music
39|and add to the high
40|roll down those windows
42|and just live,
43|live
44|and breathe
45|that moment
45.5|that one moment
47|of perfection and true meaning
49|and while you are
50|truly living
51.5|watch your car
53|go out of control
55|let the bellowing screams
56|of your passengers
58|blow out all the noises
59|from your head
59.5|fall into a pool
61|of nothingness
61.5|see a brief glimps
64|of your mother's face flicker
65|just like those lights
66|that fascinated you
68|realise,
69|in that one split second
70|that you've given all you had
73|one night
75|remember
76|how you will never see
77|your girlfriend smile again
79|how your brother
80|is going to secretly
81|lie awake
82|under his blanket
83.5|waiting for you
85|how your parents
86|are going to hate
87|having to lose
88|the most precious sign
89|of their love
91|and your dreams of
92|a big job and good education
93|are all going to drown
95|just as you yourself
96|are struggling to breath
97.5|close our eyes
101|and think twice
102|before picking up those car keys
105|trust your better judgment"""
times = [float(l.split('|')[0]) for l in SUBS.splitlines()]
for i, line in enumerate(SUBS.splitlines()):
    t, text = line.split('|', 1)
    end = min(times[i + 1] if i + 1 < len(times) else float(t) + 1, float(t) + 3)
    add('B_0049', t, end, text, 'caption')

# B_0004: end card was missing
add('B_0004', 60.5, 62, 'ज़िन्दगी चुनिए मौत नहीं', 'tagline', 'Hindi')
add('B_0004', 60.5, 62, 'Issued in public interest by', 'disclaimer')
add('B_0004', 60.5, 62, 'स्वास्थ्य एवं परिवार कल्याण मंत्रालय', 'credit', 'Hindi')
add('B_0004', 60.5, 62, 'National Health Mission', 'credit')
add('B_0004', 60.5, 62, 'National Tobacco Control Program', 'credit')
# B_0019: message posters and end-card lines
add('B_0019', 15, 16, 'SMOKEFREE', 'caption')
add('B_0019', 24.5, 25, 'Second-hand smoke kills', 'warning')
add('B_0019', 24.5, 25, 'Smoking is banned at all public places / Penalties apply', 'caption')
add('B_0019', 20.5, 29, 'No Smoking Area / Smoking here is an offence', 'caption')
add('B_0019', 31.5, 35, 'www.secondhandsmokekills.in', 'other')
add('B_0019', 31.5, 35, 'धूम्रपान पड़ेगा महंगा', 'tagline', 'Hindi')
# A_0051: surrogate end card was missing
add('A_0051', 81.5, 82.5, 'BAGPIPER CLUB SODA', 'brand')
add('A_0051', 81.5, 82.5, 'खूब जमेगा रंग...', 'tagline', 'Hindi')
# smaller gaps on packs and end cards
add('A_0041', 44, 44.5, 'SUPER STRONG BEER', 'other')
add('A_0041', 56.5, 57, 'EXTRA STRONG BEER', 'other')
add('A_0064', 9.5, 10.5, 'Tulsi mix', 'brand')
add('A_0077', 35.5, 36, 'CHARMS', 'brand')
add('A_0082', 174, 176, 'SUBMIT ENTRIES AT LARGESHORTFILMS.COM', 'other')

# one wrong existing row: (ad, start, old text, new text)
FIX = ('A_0009', '44.0', 'Oonchi Swad', 'Ooncha Swad')

raw = TARGET.read_bytes()
nl = '\r\n' if b'\r\n' in raw else '\n'
lines = raw.decode('utf-8').split(nl)
rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8'), newline='')))
have = {(r['ad_id'], r['original_text']) for r in rows}
todo = [r for r in new if (r[0], r[3]) not in have]


def as_line(values):
    buf = io.StringIO()
    csv.writer(buf, lineterminator='').writerow(values)
    return buf.getvalue()


changes = []
for i, line in enumerate(lines):
    cells = next(csv.reader([line]), [])
    if len(cells) == 7 and cells[0] == FIX[0] and cells[1] == FIX[1] and cells[3] == FIX[2]:
        cells[3], cells[6] = FIX[3], STATUS
        lines[i] = as_line(cells)
        changes.append(['corrected', cells[0], cells[1], FIX[2], FIX[3]])
changes += [['added', r[0], r[1], '', r[3]] for r in todo]

if not changes:
    print('nothing to change (already applied)')
else:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['action', 'ad_id', 'start_second', 'old_text', 'new_text'])
        w.writerows(changes)
    if lines and lines[-1] == '':
        lines.pop()
    lines += [as_line(r) for r in todo]
    TARGET.write_bytes((nl.join(lines) + nl).encode('utf-8'))
    print(f'added {len(todo)} rows, corrected {len(changes) - len(todo)} -> {TARGET.name}; log: {LOG.name}')
