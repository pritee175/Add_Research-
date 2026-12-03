# Separate screen-text revision for comparison

Prepared December 3, 2026. This is an **AI-reviewed candidate version**, not human-verified final data. Existing models and baseline code still use the original annotation path. No models, features or scores were regenerated.

## Files

| File | Purpose |
|---|---|
| `screen_text_before.csv` | Exact snapshot of the 798-row input, including CRLF endings |
| `screen_text_revised.csv` | Separate 792-row candidate version |
| `audit.json` | Every edit/exclusion/addition, original row values, evidence paths, hashes and protected-file checks |
| `local_media_durations.csv` | Duration measured from each of the 30 local videos using frame count / fps; does not overwrite register metadata |
| `timing_flags.csv` | Rows starting beyond local video length; currently empty apart from header |
| `review_status.csv` | Disposition of all 27 earlier notes, retaining original notes and outstanding limits |

## What changed

- Excluded seven production/source rows in this derived version: A_0010 slate; A_0052 slate; A_0058 watermark and production credits; A_0080 slate; B_0004 BEEP cue; B_0019 slate. Raw rows remain in the snapshot and original CSV.
- Corrected two A_0004 logo readings from 1946 to visible 1948.
- Completed A_0061's disclaimer, including its last artificial-sweetener clause. The original image was enlarged to read it; source spelling is retained. This still needs a fluent human check.
- Added A_0010's visible curved slogan: `बेमिसाल स्वाद और खुशबू`.
- Replaced six timing spans with confirmed sampled-frame spans: A_0028's DIVIDED BY TEAMS and five B_0049 lines. These conservative spans locate known evidence; they do not measure exact video boundaries.
- Clipped 26 ends beyond measured local media length. This fixes impossible endpoints only; it does not establish the correct onset/offset. All 43 operations, including sequential edits to a row, are recorded in the audit.

Arithmetic: 798 original rows − 7 excluded rows + 1 added row = **792 rows**. Replacements do not change row counts.

## Text scope fixed before evaluation

Keep genuine visible subtitles, captions, end cards, slogans, pack wording and explicit message posters. Exclude source overlays, technical slates, production credits, incidental scene/shop/hospital/stadium signage, clothing text and narrative props such as phones, newspapers or cakes. A film-festival sponsor end card is campaign content and stays included. A no-smoking message poster stays included even when it is part of the scene.

This retains the conservative scope already used in the prior review. It resolves the scene-sign/prop questions without choosing inclusions based on model scores. Accordingly the shop sign in A_0009, scene signs/jerseys in A_0080, phone/tattoo signs in A_0082, health-centre signage in B_0004 and cake text in B_0014 are excluded. A_0080 consequently has no eligible text in this candidate version; do not put its excluded production slate back merely to fill an empty entry.

## Remaining work requiring better evidence or people

- Read blurred Hindi poster text in A_0005, bottle/pack fine print in A_0024, A_0030, A_0037, A_0043 and A_0077, and neon lettering in A_0064 from a clearer source or with a fluent reviewer. Enlarging pixels cannot restore missing detail. Do not guess.
- Review exact text appearance/disappearance in continuous videos. Most old row times remain approximate; clipping to video length only addresses impossible endpoints. Priority examples: A_0052, A_0066, A_0075, B_0004, B_0019, B_0021, B_0042 and B_0049. The original pending notes retain the observed evidence times.
- Check A_0068's old PAN MASALA wording against its corresponding frames: a different shot clearly says GOA GUTKHA. Product metadata was not changed from this visual observation alone.
- Reconcile local source durations against register durations before changing `ads.csv`; preserve which media copy was reviewed. The duration table supplies the measurements.
- A person must verify new and revised text; no AI run can supply independent human verification. Other dataset ads and text between saved samples remain unchecked.

The optional Latin OCR pass was not run. It cannot settle Hindi fine print or provide independent human verification; it remains an optional source of leads, not a prerequisite to using this comparison package.

## Rebuild and compare

From the repository root:

```powershell
& .\.venv-text\Scripts\python.exe scripts\build_screen_text_revision.py
```

The new standalone builder leaves original annotations and existing processing code intact. It refuses a source with a different row count or a snapshot with different bytes and verifies hashes of protected annotations/code/baseline files after building. Detailed provenance is in `audit.json`. Media evidence remains local under `.tmp/keyframes_v2/`; keep it available for review.

For the next stage, use an isolated copy of the project with an explicitly selected candidate CSV and new result/model output paths. Preserve the original baseline artifacts and frozen splits. The candidate has **not** yet been wired into training, evaluated or declared more accurate. Comparing it with the original 688-row git version, the December 1 783-row version and the 798-row snapshot distinguishes the stages of text work.
