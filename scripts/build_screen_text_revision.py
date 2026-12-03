"""Build a separate, audited AI-reviewed text version; never edit raw inputs/models.

Run from repo root: .venv-text/Scripts/python.exe scripts/build_screen_text_revision.py
Output is NOT automatically consumed by existing baseline code.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import cv2

ROOT = Path(__file__).resolve().parents[1]
ANN = ROOT / 'ad_dataset/annotations'
OUT = ROOT / 'ad_dataset/screen_text_review/revision_2026-12-03'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_csv(path, fields, rows):
    s = io.StringIO(newline='')
    w = csv.DictWriter(s, fieldnames=fields, lineterminator='\r\n')
    w.writeheader()
    w.writerows(rows)
    path.write_bytes(s.getvalue().encode('utf-8'))


def main():
    # Guard every existing code/model/feature/result file, plus annotations.
    protected = list(ANN.glob('*.csv'))
    protected += [p for folder in ['baselines', 'scripts'] for p in (ROOT / folder).rglob('*')
                  if p.is_file() and '__pycache__' not in p.parts and p != Path(__file__).resolve()]
    hashes = {p: sha(p.read_bytes()) for p in protected}
    source = (ANN / 'screen_text.csv').read_bytes()
    rows = list(csv.DictReader(io.StringIO(source.decode('utf-8'), newline='')))
    fields = list(rows[0])
    assert len(rows) == 798, 'Input changed: review the revision rules before rebuilding.'
    OUT.mkdir(parents=True, exist_ok=True)
    snapshot = OUT / 'screen_text_before.csv'
    if snapshot.exists():
        assert snapshot.read_bytes() == source, 'Never replace an existing source snapshot.'
    else:
        snapshot.write_bytes(source)
    revised, changes = [], []
    def record(n, old, new, reason, evidence):
        changes.append({'source_csv_line': n, 'ad_id': old['ad_id'] if old else new['ad_id'],
                        'action': 'exclude' if new is None else ('add' if old is None else 'replace'),
                        'before': old, 'after': new, 'reason': reason, 'evidence': evidence,
                        'reviewer': 'Codex AI; no human verification'})

    excluded = {
        'A_0010': ['PAN VILAS NAWAB'],
        'A_0052': ['bagpiper soda / final audio'],
        'A_0058': ['EQUINOX', 'Client & Brand'],
        'A_0080': ['WILLS MUSIC VIDEO'],
        'B_0004': ['BEEP'],
        'B_0019': ['Dhuan / SmokeFree'],
    }
    for n, row in enumerate(rows, 2):
        ad, text = row['ad_id'], row['original_text']
        if any(prefix in text for prefix in excluded.get(ad, [])):
            record(n, row, None, 'Exclude source/production material under fixed transcription scope; preserve raw row.',
                   f'.tmp/keyframes_v2/{ad}/ (see review inventory)')
            continue
        new = dict(row)
        evidence, reason = [], []
        if ad == 'A_0004' and 'SINCE 1946' in text:
            new['original_text'] = text.replace('SINCE 1946', 'SINCE 1948')
            evidence.append('.tmp/keyframes_v2/A_0004/00004.0.jpg')
            reason.append('Visible logo reads 1948')
        if ad == 'A_0061' and row['text_type'] == 'disclaimer':
            new['original_text'] = 'विज्ञापन में दिखाए गए उत्पाद में सोडियम सैकरीन (INS 954), सुक्रालोज (INS 955) व नियोटेम (INS 961) मिली हुई है। बच्चों के लिए उचित नहीं। उत्पाद में चीनी नहीं मिलाई गई है, कैलोरी जागरूको के लिए कृत्रिम मिठास मिली हुई है।'
            evidence.append('.tmp/keyframes_v2/A_0061/00019.0.jpg')
            reason.append('Read final disclaimer clause from enlarged original; retain visible spelling जागरूको')
        # Conservative observed spans, not claimed frame-exact onset/offsets.
        spans = {}
        if ad == 'A_0028' and text == 'DIVIDED BY TEAMS': spans = {'start_second':'86.0', 'end_second':'87.0'}
        if ad == 'B_0049':
            spans = {
                'where in,': {'start_second':'4.5','end_second':'4.5'},
                'you have to hold on to the grass,': {'start_second':'5.0','end_second':'6.0'},
                'drink!': {'start_second':'23.0','end_second':'23.0'},
                'and after that': {'start_second':'23.5','end_second':'24.0'},
                '#Someoneiswaiting': {'start_second':'106.0','end_second':'106.0'},
            }.get(text, {})
        if spans:
            new.update(spans)
            reason.append('Use confirmed saved-frame visibility span; single instant does not imply zero display duration')
            evidence.extend(f'.tmp/keyframes_v2/{ad}/{float(t):07.1f}.jpg' for t in set(spans.values()))
        if new != row:
            new['correction_status'] = 'ai_reread'
            record(n, row, new, '; '.join(reason), evidence)
        revised.append(new)
    # Newly readable curved slogan; original images at both instants checked.
    new = dict(zip(fields, ['A_0010','58.0','59.0','बेमिसाल स्वाद और खुशबू','tagline','Hindi','ai_reread']))
    revised.append(new)
    record(None, None, new, 'Curved slogan confirmed by enlarged original',
           ['.tmp/keyframes_v2/A_0010/00058.0.jpg','.tmp/keyframes_v2/A_0010/00059.0.jpg'])
    # Probe actual local media independently; do not silently change ads.csv.
    media = []
    for p in sorted((ROOT / 'ad_dataset/videos').glob('*.mp4')):
        cap = cv2.VideoCapture(str(p))
        fps, frames = cap.get(cv2.CAP_PROP_FPS), cap.get(cv2.CAP_PROP_FRAME_COUNT)
        cap.release()
        if fps > 0 and frames > 0:
            media.append({'ad_id':p.stem,'local_duration_seconds':round(frames/fps,4),
                          'fps':fps,'frame_count':int(frames), 'path':p.relative_to(ROOT).as_posix()})
    durations = {r['ad_id']:float(r['local_duration_seconds']) for r in media}
    # Clip impossible end times only; retain start and flag if wholly outside.
    for row in revised:
        duration = durations.get(row['ad_id'])
        if duration and float(row['end_second']) > duration and float(row['start_second']) < duration:
            old = dict(row)
            row['end_second'] = str(round(duration,4))
            row['correction_status'] = 'ai_reread'
            record(None, old, dict(row), 'Clip end beyond local media duration; onset/offset still approximate', 'local media frame count / fps')
    for row in revised:
        assert set(row)==set(fields) and 0 <= float(row['start_second']) <= float(row['end_second'])
    output = OUT / 'screen_text_revised.csv'
    write_csv(output, fields, revised)
    write_csv(OUT/'local_media_durations.csv',list(media[0]), media)
    timing_flags = []
    for n, row in enumerate(revised,2):
        duration = durations.get(row['ad_id'])
        if duration and float(row['start_second']) >= duration:
            timing_flags.append({'revised_csv_line':n,'ad_id':row['ad_id'],
                                 'start_second':row['start_second'],'local_duration_seconds':duration,
                                 'issue':'Row starts at/after local video end; requires realignment, not clipping.'})
    write_csv(OUT/'timing_flags.csv', ['revised_csv_line','ad_id','start_second','local_duration_seconds','issue'],timing_flags)
    pending = list(csv.DictReader((ROOT/'ad_dataset/screen_text_review/pending_2026-12-03.csv').open(encoding='utf-8',newline='')))
    scope = {'A_0009','A_0082','B_0014'}
    status = []
    for item in pending:
        ad = item['ad_id']
        if ad in scope:
            state = 'scope_decided'
            note = 'Keep existing conservative scope: exclude scene signs and narrative props; retain pack text, message posters, subtitles and end cards.'
        elif ad in {'A_0010','A_0061'}:
            state = 'partly_resolved'
            note = 'Readable fine print/slogan resolved in revised CSV; other timing or source matters remain as noted.'
        else:
            state = 'reviewed_with_limits'
            note = 'Confirmed edits applied where supported; unresolved fine print and exact timing remain in original note. Do not infer unreadable words.'
        status.append({**item,'status':state,'resolution':note})
    write_csv(OUT/'review_status.csv',list(status[0]),status)
    for p,h in hashes.items():
        assert sha(p.read_bytes())==h, f'Protected file changed: {p}'
    audit = {'source_sha256':sha(source),'source_rows':len(rows),'revised_sha256':sha(output.read_bytes()),
             'revised_rows':len(revised),'changes':changes,'protected_files_verified':len(hashes),
             'protected_hashes':{p.relative_to(ROOT).as_posix():h for p,h in hashes.items()},
             'policy':'Conservative existing text scope; visible subtitles retained; source artifacts excluded in derived CSV only.',
             'limitations':['AI review only','Sample-derived timing except media-duration bounds','Unreadable fine print unresolved',
                            'Scene signs/props excluded consistently','No baseline/model reruns','No external OCR service used']}
    (OUT/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Built {len(revised)} revised rows from {len(rows)} raw rows; {len(changes)} logged operations; {len(hashes)} protected files unchanged.')


if __name__ == '__main__':
    main()
