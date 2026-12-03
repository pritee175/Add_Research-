"""Apply the 2026-12-03 visual review, preserving every existing CSV byte.

Default: validate and preview. --apply appends missing rows and writes the audit.
Text was read by AI from local saved frames, not independently human verified.
"""
import argparse
import collections
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'ad_dataset/annotations/screen_text.csv'
OUT = ROOT / 'ad_dataset/screen_text_review'
FIELDS = ['ad_id', 'start_second', 'end_second', 'original_text', 'text_type', 'language', 'correction_status']
# Times are observed frame timestamps, NOT exact onset/offset measurements.
# A single observed instant has start == end; do not invent a duration.
ADDITIONS = [
    ('A_0005', 1.5, 1.5, 'NO SMOKING', 'warning', 'English'),
    ('A_0009', 13, 13, 'गोवा पान मसाला', 'brand', 'Hindi'),
    ('A_0009', 13, 13, 'केसर युक्त', 'caption', 'Hindi'),
    ('A_0009', 13, 13, 'न्यू पैक... नये स्वाद के साथ', 'tagline', 'Hindi'),
    ('A_0010', 58, 59, '0% तम्बाकू / NO ADDED MAGNESIUM CARBONATE', 'caption', 'Mixed'),
    ('A_0028', 87.5, 88.5, 'KINGFISHER PREMIUM Calendar', 'brand', 'English'),
    ('A_0028', 87.5, 87.5, '#UNITEDBYKINGFISHER', 'tagline', 'English'),
    ('A_0028', 88.5, 88.5, 'GOOD TIMES PARTNER', 'tagline', 'English'),
    ('A_0065', 56, 56, 'केसर युक्त', 'caption', 'Hindi'),
    ('A_0065', 35, 35, 'GOA 1000 PAN MASALA', 'brand', 'English'),
    ('A_0068', 29, 29, '24 कैरेट खरा', 'tagline', 'Hindi'),
    ('A_0068', 40.5, 40.5, 'GOA GUTKHA', 'brand', 'English'),
    ('A_0078', 47, 47, 'Apparel & Accessories available at select Club Stores', 'caption', 'English'),
    ('A_0082', 170, 170, '10 PERFECT SHORT FILMS WILL BE SHOWCASED AT THE MUMBAI FILM FESTIVAL', 'caption', 'English'),
    ('B_0004', 32, 32, '100% सुरक्षित / ५ पैड', 'caption', 'Hindi'),
]
TEN = 'A_0004 A_0005 A_0024 A_0028 A_0030 A_0037 A_0043 A_0052 A_0061 A_0078'.split()
OTHERS = 'A_0009 A_0010 A_0041 A_0051 A_0054 A_0058 A_0064 A_0065 A_0066 A_0068 A_0075 A_0077 A_0080 A_0082 B_0004 B_0014 B_0019 B_0021 B_0042 B_0049'.split()
ISSUES = [
    ('A_0004', 'wording', '4;28', 'Existing TRDP logo rows say SINCE 1946; frame at 4 reads SINCE 1948. Propose correction in a future version; do not append contradictory replacement.'),
    ('A_0004', 'timing_metadata', '4;28', 'Local video about 30 seconds vs register 22; old rows end at 32. Align source duration and row times.'),
    ('A_0005', 'unreadable', '1.5', 'Hindi wording above NO SMOKING is too small. MINORES in the existing warning matches the video spelling; retain it.'),
    ('A_0009', 'scope', '0', 'NEW PACK NEW TASTE is readable on the branded shop sign. Not appended under the existing shop-sign exclusion; decide scene-sign scope consistently.'),
    ('A_0010', 'source_artifact', '1.5', 'Existing PAN VILAS NAWAB production slate should be separated from genuine ad text in a future version.'),
    ('A_0010', 'unreadable', '58;59', 'Curved Hindi slogan above the cans needs a better source or human reading. Do not guess.'),
    ('A_0024', 'timing_unreadable', '54;58', 'Pack fine print unresolved. Existing WILLS 51-54 and Made for each other 57-60 have approximate times; observed pack 53-54, slogan 58-60.5. Source watermark/licensing card excluded.'),
    ('A_0028', 'timing', '86;87', 'DIVIDED BY TEAMS observed before new end card; existing 87-90 range extends into different text. Team logos and jersey sponsors not transcribed under existing incidental-text scope.'),
    ('A_0030', 'timing_unreadable', '89', 'Tiny bottle-label wording unresolved; existing 87-93 range exceeds local video length (about 90).'),
    ('A_0037', 'timing_unreadable', '23;29.5', 'LP slogan and London Pilsner already represented; old 30-32 timings need checking against local video. Small bottle descriptor unresolved.'),
    ('A_0043', 'unreadable', '48', 'Main Imperial Blue brand and slogan represented; tiny bottle descriptor not reliable enough to transcribe.'),
    ('A_0052', 'source_artifact_timing', '0;41.5', 'Existing bagpiper soda/final audio/opt1/22/12/05 is a production slate. End card starts around 41.5, old rows 42-44 extend beyond the local video.'),
    ('A_0058', 'source_artifact', '3;92.5', 'Existing EQUINOX watermark and production-crew credit row need provenance/scope review. They were not deleted.'),
    ('A_0061', 'missing_fine_print', '18;19;19.5', 'Disclaimer has a final clause about artificial sweetener for calorie-conscious consumers absent from existing row. Candidate: कैलोरी जागरूको के लिए कृत्रिम मिठास मिली हुई है। Verify exact letters before adding; also verify ingredient spelling in old row.'),
    ('A_0064', 'unreadable', '29;62', 'Second neon word beneath Tulsi appears to read रिमझिम; needs clearer/human verification. Not added as confirmed text.'),
    ('A_0066', 'timing', '55.5;58;59.5', 'End card observed 55.5-59.5 and warning around 58; old 60-63 rows start near/after fade to black. Correct in a versioned timing pass.'),
    ('A_0068', 'wording_review', '40.5', 'Actual pack says GOA GUTKHA, now added. Existing PAN MASALA wording elsewhere must be checked against the corresponding frames; no product label was changed.'),
    ('A_0075', 'timing', '56;58.5', 'Brand and slogan already represented; observed roughly 56-57 and 58.5-60.5, earlier than old row ranges.'),
    ('A_0077', 'coverage_unreadable', '3.5;35.5;76.5', 'CHARMS is visible repeatedly before the old 78-80 row. Main wording represented; small pack descriptor unresolved. No duplicate brand occurrences appended.'),
    ('A_0080', 'source_artifact_scope', '0;52;93;101', 'Only existing row is WILLS MUSIC VIDEO 14-4-99 production slate. Genuine WILLS appears on jerseys and stadium boards. Clothing/stadium-sign scope needs a consistent decision; no source timecodes, scoreboards or slate text added.'),
    ('A_0082', 'scope', '1;55;57;132.5', 'Opening film credits, foreground phone message and tattoo signs not appended under conservative existing scope. Phone message is readable; decide whether narrative props should be included consistently. Dedup leaves sparse end-card samples.'),
    ('B_0004', 'scope_unreadable_timing', '3.5;29;31.5;55;60.5', 'Health-centre sign readable, small background health posters partly unreadable. Decide scene-sign scope consistently. Pack appears at 31.5-32 and 41.5-43 as well as 59-60; old warning starts before its observed 29-30 appearance. BEEP is an opening production cue.'),
    ('B_0014', 'scope', '83.5;84', 'Happy Birthday Boss cake and incidental clothes/signs excluded as props; end-card text already represented.'),
    ('B_0019', 'source_artifact_timing', '0;14.5;15.5;24.5;25', 'Dhuan/SmokeFree/Hindi/30 sec is a slate. Existing SMOKEFREE 15-16 includes a shot without text; warning row 24.5-25 includes next scene. Poster fine print remains unresolved.'),
    ('B_0021', 'timing', '47;47.5', 'CPAA credit observed by 47.5, earlier than existing 48-50 row. Newspaper/bus props not transcribed.'),
    ('B_0042', 'scope_timing', '2;53;60;68;73', 'End-card wording represented; full sentences animate in after old start times, final slogan remains at 73. Hospital registration signs excluded as scene signs; tiny poster text unresolved.'),
    ('B_0049', 'timing', '4.5;5;6;7;23.5;24;25;106', 'All visible saved-frame subtitle wording represented and retained, including source misspellings. Correct timing overlaps: where in extends into grass line, grass old 6-10 covers following lines, drink!/and after that overlap, hashtag visible at 106 before old start 108. Exact subtitle boundaries require continuous video review.'),
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def csv_bytes(fields, rows, header=True):
    s = io.StringIO(newline='')
    writer = csv.DictWriter(s, fieldnames=fields, lineterminator='\r\n')
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return s.getvalue().encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    before = TARGET.read_bytes()
    reader = csv.DictReader(io.StringIO(before.decode('utf-8'), newline=''))
    old = list(reader)
    assert reader.fieldnames == FIELDS
    assert before.endswith(b'\r\n') and before.count(b'\n') == before.count(b'\r\n')
    proposed = []
    evidence = []
    for ad, start, end, wording, kind, lang in ADDITIONS:
        row = dict(zip(FIELDS, [ad, str(float(start)), str(float(end)), wording, kind, lang, 'ai_reread']))
        assert 0 <= start <= end
        frames = []
        for t in sorted(set([start, end])):
            p = ROOT / '.tmp/keyframes_v2' / ad / f'{t:07.1f}.jpg'
            frames.append({'path': p.relative_to(ROOT).as_posix(), 'sha256': digest(p.read_bytes())})
        evidence.append({'row': row, 'evidence_frames': frames, 'time_basis': 'observed sampled-frame timestamps, not exact boundaries'})
        if row not in old:
            assert not any(r['ad_id'] == ad and r['original_text'] == wording for r in old), (ad, wording)
            proposed.append(row)
    coverage = []
    for ad in sorted(TEN + OTHERS):
        paths = sorted((ROOT / '.tmp/keyframes_v2' / ad).glob('*.jpg'))
        assert paths
        coverage.append({'ad_id': ad, 'previously_unread': ad in TEN,
                         'saved_frames_reviewed': len(paths), 'review_method': 'AI contact-sheet scan; selected originals enlarged',
                         'continuous_video_review': False,
                         'frames': [{'path': p.relative_to(ROOT).as_posix(), 'sha256': digest(p.read_bytes())} for p in paths]})
    assert sum(c['saved_frames_reviewed'] for c in coverage) == 2799
    print(f'Existing rows: {len(old)}; proposed additions: {len(proposed)}; reviewed: 30 ads / 2799 saved frames')
    if not args.apply:
        return
    OUT.mkdir(exist_ok=True)
    receipt = OUT / 'audit_2026-12-03.json'
    if receipt.exists():
        assert not proposed, 'Audit already exists but additions differ; investigate before applying.'
        print('Already applied; existing audit retained.')
        return
    backup = ROOT / '.tmp/screen_text_before_2026-12-03.csv'
    assert not backup.exists() or backup.read_bytes() == before
    backup.write_bytes(before)
    payload = csv_bytes(FIELDS, proposed, header=False)
    assert TARGET.read_bytes() == before, 'CSV changed while reviewing.'
    with TARGET.open('ab') as handle:
        handle.write(payload)
    after = TARGET.read_bytes()
    assert after == before + payload, 'Existing bytes must remain unchanged.'
    (OUT / 'changes_2026-12-03.csv').write_bytes(csv_bytes(FIELDS, proposed))
    issue_fields = ['ad_id', 'issue_type', 'observed_seconds', 'review_note']
    (OUT / 'pending_2026-12-03.csv').write_bytes(csv_bytes(issue_fields, [dict(zip(issue_fields, x)) for x in ISSUES]))
    audit = {'date': '2026-12-03', 'reviewer': 'Codex AI; not human verified',
             'before_rows': len(old), 'after_rows': len(old) + len(proposed),
             'before_sha256': digest(before), 'after_sha256': digest(after),
             'before_bytes': len(before), 'existing_prefix_preserved': True, 'line_endings': 'CRLF',
             'scope': 'All 2799 saved v2 frames for 30 ads; not all video frames. Dedup/sampling and small print can still miss text.',
             'additions': evidence, 'coverage': coverage,
             'limitations': ['Existing rows are append-only; known corrections remain pending.', 'No exact onset/offset alignment.',
                             'No human verification.', 'Other ads were not rereviewed.', 'Models and scores not rerun.']}
    receipt.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Appended {len(proposed)} rows. Existing bytes and CRLF preserved. Audit: {receipt.relative_to(ROOT)}')
    print('New rows by ad:', dict(collections.Counter(r['ad_id'] for r in proposed)))


if __name__ == '__main__':
    main()
