# Screen text improvement (updated 2026-12-03)

**December 3 follow-up:** AI review now covers all 2,799 saved v2 images for the 30 flagged ads. Added 15 rows, preserving the existing 783 rows byte-for-byte; current total **798 rows** (687 `automatic`, 111 `ai_reread`). See [review report](ad_dataset/screen_text_review/REVIEW_2026-12-03.md), addition evidence and pending corrections. This closes the unread-image backlog, not the need for human checks, continuous-video coverage or timing corrections. The December 1 record below is historical where it describes unread ads/sheets.

**Status: unfinished. The scores have NOT been re-run on the new text.** Every score in `baselines/` still belongs to the old `screen_text.csv`. Do not report any improvement yet.

Work is on the local branch `improve-screen-text`. Nothing is committed or pushed.

## Progress

| Step | State |
|---|---|
| 1. Flag problems in the CSV | Done |
| 2. Better frame sampling | Done for 30 flagged ads |
| 3. Higher-resolution reading | All saved v2 frames scanned December 3; fine print, timing and human verification remain |
| 4. Language handling fix | Done |
| 5. Second OCR check | Stopped early, to be run again |
| Re-run evaluations and saved models | **Not done** |

## What changed

| File | Change |
|---|---|
| `ad_dataset/annotations/screen_text.csv` | 95 rows added, 1 corrected (688 to 783 rows) |
| `scripts/step3b_screen_text_vlm.py` | Keeps the real language, or `unknown`, instead of defaulting to `English`. Not run |
| `scripts/check_screen_text.py` | New: structural checks, writes a review list |
| `scripts/extract_keyframes_v2.py` | New: denser frame sampling |
| `scripts/make_reading_sheets.py` | New: sheets of up to 24 pictures per ad |
| `scripts/apply_screen_text_reread.py` | New: applies the changes above (safe to run twice) |
| `scripts/second_ocr_check.py` | New: compares RapidOCR output with the CSV |
| `ad_dataset/screen_text_review/` | New: review lists before and after, change log, partial OCR leads |

`frames.csv`, CLIP features, speech, labels and splits were not changed.

## Added and corrected text

| Ad | Label | What |
|---|---|---|
| B_0049 | preventive | 78 subtitle lines |
| B_0019 | preventive | 6 rows: no-smoking posters and end-card lines |
| B_0004 | preventive | 5 rows: the whole end card was missing |
| A_0051 | promotional | 2 rows: "Bagpiper Club Soda" end card and slogan |
| A_0041 | promotional | 2 rows: text on bottle labels |
| A_0064, A_0082 | promotional | 1 row each |
| A_0009 | promotional | corrected "Oonchi Swad" to "Ooncha Swad" |

Full list: `ad_dataset/screen_text_review/changes_2026-12-01.csv`.

New and corrected rows are marked `ai_reread`: **an AI read them and no person has checked them.**

**Rule used:** captions, end cards, slogans, warnings, pack brand text and message posters were added. Shop signs, newspaper props, caps and timecodes were not.

## Findings

- The first check flagged 30 ads for review (priority 1 and 2). After the changes, 25 are still flagged. Few rows does not prove text is missing.
- The new sampler kept 2,799 pictures for the 30 ads, several times more than the old method.
- Some video lengths differ from `ads.csv` (for example A_0004: video about 30 s, file says 22 s). `ads.csv` was not changed.
- Before any change, the evaluations were re-run on a copy of the project, and the cross-validation macro-F1 values compared (text, image, fusion and e5 files) matched the saved ones.

## Not covered

- **Reading:** 20 ads were read, at most 24 pictures each, so most kept pictures were not read. 11 of the 60 sheets were not viewed (A_0009_00, A_0051_00, A_0054_01, A_0064_01, A_0065_00, A_0065_01, A_0066_00, A_0066_01, A_0068_00, A_0068_01, A_0075_00). B_0049 subtitles were read from all kept pictures.
- **Not read at all:** A_0004, A_0005, A_0024, A_0028, A_0030, A_0037, A_0043, A_0052, A_0061, A_0078.
- **Other ads:** the remaining usable ads were not re-checked.

## Before trusting any new score

- **The additions are one-sided:** 89 of the 95 new rows are in preventive ads, mostly one ad. A score change may come from this uneven re-reading, not from a better model.
- B_0049 subtitles repeat what is spoken, so the text model now sees much of that wording twice.
- December 3 policy: keep genuine visible subtitles, including B_0049, even if they repeat speech; apply the same rule to all ads. Do not select the policy based on score changes.
- A person should check the new rows against the videos.

## To finish

Open PowerShell in the `Add_Research-` folder.

```powershell
git branch --show-current      # should say improve-screen-text
$py = ".\.venv-text\Scripts\python.exe"
$env:PYTHONIOENCODING = "utf-8"
$env:HF_HOME = "$env:LOCALAPPDATA\huggingface_cache"
```

**1. Second OCR (optional, about 1 hour, starts again from the first ad)**

```powershell
& $py -u scripts\second_ocr_check.py
```

Results go to `ad_dataset\screen_text_review\second_ocr_leads.csv`. They are leads to check, not confirmed misses, and only Latin script is covered. Finish any text edits before step 2.

**2. Re-run the evaluations and saved models (about 10 minutes)**

```powershell
& $py baselines\extract_text_embeddings.py
& $py baselines\text_baseline.py
& $py baselines\image_fusion_baseline.py
& $py baselines\text_embedding_comparison.py
& $py baselines\hard_subsets.py
& $py baselines\final_model.py
& $py baselines\build_demo_data.py
```

These overwrite result, feature and model files. The old versions stay on `main`. All but the last were test-run on the copy. Do not run `round4_eval.py`.

**3. Fill in the comparison**

| 5x5 grouped CV macro-F1 | Before | After |
|---|---|---|
| Screen text only | 0.895 | |
| TF-IDF speech + screen | 0.923 | |
| CLIP image | 0.915 | (should not change) |
| TF-IDF + CLIP | 0.958 | |
| e5 text | 0.941 | |
| e5 + CLIP | 0.993 | |

## Notes for another computer

- Videos are not in git. This computer now has 30 of them in `ad_dataset/videos/`, **without sound**, downloaded only for reading text. Do not use them for speech work, and expect silent playback in the web demo.
- Packages added to `.venv-text`: `yt-dlp`, `opencv-python-headless`, `imageio-ffmpeg`, `rapidocr-onnxruntime`.
- Temporary pictures are in `.tmp/` (git-ignored).
