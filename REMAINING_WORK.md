# What is done and what is remaining (as of 2026-11-28)

> **Update 2026-12-01 (work paused).** Task 7 (correct the automatic text) is **started, not finished**, for screen text only. Still open from it: re-run evaluations, second OCR pass, human check of new rows, ads not yet read, and all of `speech.csv`. Tasks 1-5 are unchanged. (Independent labeler: the warning below still applies; do not open the linked file.) Full record, commands and remaining tasks: `RESUME_HERE.md`.


Read this first. It is the current to-do list. Background and rules are in `PROJECT_STATUS.md`.

**Warning for the person doing the independent label check (task 1):** stop here. Do not read the rest of this file, `PROJECT_STATUS.md`, `baselines/` or any CSV in `ad_dataset/` until you have finished labeling.

## Done

- [x] Dataset collected: 134 videos, 113 usable. 112 are used by the models (71 promotional, 41 preventive); 1 is unclear_mixed.
- [x] Speech transcripts, on-screen text and sampled frames for the ads (automatic, not corrected).
- [x] Labels: AI-assisted, then approved by two teammates who watched the full videos. This includes the 11 Round 4 ads (as reported by the project owner on 2026-11-28).
- [x] Round 4 added: 11 usable ads (8 promotional, 3 preventive).
- [x] Models trained and evaluated again on 112 ads.
- [x] Web demo updated (`python baselines/web_demo.py`, then open http://127.0.0.1:8765). The page was not visually checked in a browser after the update.
- [x] Pushed to GitHub. Tags: `v1.0-labels` (101 ads), `v1.1-round4` (112 ads; the Round 4 review note was added after this tag).

## Current results (5x5 grouped cross-validation, macro-F1, 112 ads)

| Model | Score |
|---|---|
| Always guess the larger class | 0.38 |
| Speech transcript only | 0.75 |
| On-screen text only | 0.90 |
| TF-IDF text (speech + screen) | 0.92 |
| CLIP images | 0.91 |
| TF-IDF text + CLIP images | 0.96 |
| E5 text | 0.94 |
| E5 text + CLIP images | 0.99 |

- Frozen test set (15 ads): TF-IDF + CLIP 15/15. Too small to be the main result.
- Round 4, model trained before these ads were added: **12 of 14**. After three Tamil/Telugu ads were removed (decided **after** seeing the results): **11 of 11**. Always report both.
- Weakest point: preventive ads that are not in an official NGO or government style (13 ads, TF-IDF + CLIP accuracy 0.77).

## Remaining: must do before submitting

- [ ] **1. Independent label check.** Needs a person who has **not** seen any labels or results (so not either of the two reviewers), with no AI help.
  1. Get the 30 videos listed in `ad_dataset/annotations/sample_ids_human1.txt` from the project owner (videos are not in GitHub). Put them in `ad_dataset/videos/`.
  2. Open `ad_dataset/annotation_sheet_human1.html` in Chrome or Edge, label all 30, then click **Export CSV**.
  3. Send the CSV to the project owner. To add it and get the agreement score: `python ad_dataset/tools/merge_ann2.py <export.csv> human1 ann2`
- [ ] **2. Update the paper** from 101 to 112 ads, add Round 4 (both numbers), and describe the labeling honestly. The paper draft is **not in GitHub**; it is on the project owner's computer.
- [ ] **3. Fill the gaps in the paper:** authors, related work, law citations, license and maintainer, and whether each of the two reviewers checked all ads or only a part. Verify every citation against its source.
- [ ] **4. Choose a license and a maintainer** for the dataset (ask the guide). Then fill `ad_dataset/dataset_datasheet.md`.
- [ ] **5. Choose where to submit.** Check page limit, deadline and rules on AI use.

## Remaining: should do, to make it stronger

- [ ] **6. Check the AI-filled details** in `ads.csv`: ad type (direct or surrogate), brand, year, health warnings. Do not save `ads.csv` from Excel.
- [ ] **7. Correct the automatic text** in `speech.csv` and `screen_text.csv`, starting with brand names and warnings. On-screen text for long Round 4 ads is incomplete.
- [ ] **8. Test message versus style:** does the model understand the message, or only whether the video looks like a public campaign or a commercial?
- [ ] **9. Prepare the public release:** labels, video links and a download script. No video files.
- [ ] **10. Clean up the datasheet:** its earlier sections still show old counts; section 9 is the current one.

## Limitations to state in the paper

- No preventive pan masala ads (none suitable were found).
- Small dataset.
- No independent human agreement score yet.
- Labels were set partly from the same text the text model reads.
- Preventive and promotional ads usually look different, so high scores may partly reflect style.
- Round 4 exclusion of Tamil and Telugu ads happened after results were known; the earlier data still contains Tamil, Bengali and Marathi ads.
- Some Wills ads can appear on both sides of a cross-validation fold.

## Suggested order

Start task 1 now, because it depends on another person. Meanwhile do tasks 2, 9 and 10. Discuss tasks 4 and 5 with the guide.

## Rules

- Do not run `ad_dataset/tools/make_splits.py` or `scripts/step3_assemble.py`; they overwrite the splits and text files.
- Do not commit videos, `.secrets/` or `.hf_cache/`.
- Edit CSV files with Python or a text editor, not Excel.
