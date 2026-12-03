# Resume here (updated 2026-12-03)

**Latest completed experiment:** [before/after results and new model paths](ad_dataset/screen_text_review/experiment_2026-12-03/README.md). All five requested stages completed in isolation: revised text features, evaluations, comparison, new models and demo data. Existing baseline artifacts/code and raw annotations preserved. Screen-only CV F1 0.8951 → 0.9094; TF-IDF+CLIP 0.9580 → 0.9592; e5+CLIP 0.9932 → 0.9916. Image-only identical; rebuilt fused model/demo 15/15 on the familiar frozen test. These are regression/comparison results, not a fresh blind evaluation. Older “not rerun” notes below describe the pre-experiment state. Use the new experiment report as the current handover.

**Latest follow-up:** a separate [revision package](ad_dataset/screen_text_review/revision_2026-12-03/README.md) now preserves the 798-row input and builds a 792-row candidate with source artifacts excluded, readable fine print completed and supported corrections logged. Existing baseline code, models and original annotation CSV were preserved. The candidate is not connected to training. Start with that package's remaining-evidence list; do not rerun the old commands below on the original workspace as a comparison experiment.

Read this first when resuming. Latest review: [December 3 review report](ad_dataset/screen_text_review/REVIEW_2026-12-03.md). Details of the earlier text changes are in [SCREEN_TEXT_IMPROVEMENT.md](SCREEN_TEXT_IMPROVEMENT.md). The project explained for beginners is in [TANVI_GUIDE.md](TANVI_GUIDE.md).

**Where things stand:** all 2,799 saved v2 frames for the 30 flagged ads have now received an AI review, including the ten previously unread ads. December 3 added 15 rows (783 to 798), preserving all existing bytes. This is sampled-image review, not complete continuous-video or human verification; unresolved items are listed in the report. **The models have not been re-run on it, so there is no new score yet.** Work is on the local branch `improve-screen-text`, not committed or pushed.

## 1. What we have done

### Understanding the project
- Pulled the latest `main` (Round 4 ads, new results, `REMAINING_WORK.md`).
- Wrote `TANVI_GUIDE.md`.
- Confirmed the architecture: TF-IDF on speech and screen text, CLIP on 5 frames, one Logistic Regression for each, probabilities averaged. The e5 + CLIP model is an experiment, not the saved demo model.
- Confirmed Round 4: the 11 usable ads are now part of cross-validation and `model_all.joblib`, not of `model_trainval.joblib`.
- Noted a shortcut risk: guessing from the product alone would be right on 93 of 112 ads (about 83%).
- Command-line demo works with `.venv-text` (15/15) and fails with plain `python`.

### Screen-text improvement
- [x] Checked that the old scores reproduce on this computer (on a copy of the project).
- [x] Step 1: `scripts/check_screen_text.py` flags problem ads.
- [x] Step 2: `scripts/extract_keyframes_v2.py` samples more frames; run on 30 flagged ads.
- [x] Step 3 (partial): read 20 ads; **95 rows added, 1 corrected** (`screen_text.csv`: 688 to 783 rows).
- [x] December 3 follow-up: scanned every saved v2 frame for all 30 ads; **15 further rows added** (`screen_text.csv`: 798 rows). Saved frame hashes, addition evidence and 27 pending review notes.
- [x] Step 4: language handling fixed in `scripts/step3b_screen_text_vlm.py`.
- [ ] Step 5 (stopped early): `scripts/second_ocr_check.py`.

## 2. What is remaining

### Next, in this order
- [x] A. Retain genuine visible subtitles, including B_0049, even when they repeat speech. Apply this consistently; do not choose text policy based on scores.
- [ ] Review the [pending items](ad_dataset/screen_text_review/pending_2026-12-03.csv): fine print, timing, production artifacts and consistent treatment of scene signs/props. Existing rows remain append-only; corrections need a versioned correction mechanism before a corrected training view is built.
- [ ] B. Optional: second OCR pass (about 1 hour).
- [x] C. Evaluations, new saved models and demo rebuilt in isolated experiment; candidate remains AI-reviewed with listed limits.
- [x] D. Comparison table filled; see experiment report for exact values and validation.
- [ ] E. Check the new rows against the videos (a person).
- [ ] F. Commit and push so teammates can see the work.

### Screen text coverage and remaining limits
- Previously unread A_0004, A_0005, A_0024, A_0028, A_0030, A_0037, A_0043, A_0052, A_0061 and A_0078: all 733 saved frames reviewed on December 3.
- The other 20 flagged ads: all 2,066 saved frames reviewed, closing the previous sheet omissions.
- Images between samples or removed by deduplication were not reviewed. Small text and exact appearance/disappearance times remain uncertain. Review notes do not certify every old CSV row as correct.
- The other usable ads were not re-checked. `speech.csv` was not touched.

### Project tasks (from `REMAINING_WORK.md`)
- [ ] Independent label check (30 ads). The person must not see labels, results or these notes.
- [ ] Update the paper (101 to 112 ads, both Round 4 numbers).
- [ ] Fill paper gaps: authors, related work, citations, license, maintainer.
- [ ] Choose license, maintainer and where to submit.
- [ ] Verify AI-filled details in `ads.csv`.
- [ ] Test message versus style (product-only baseline, leave one product out).
- [ ] Prepare the public release (labels and links, no videos).

## 3. Commands

Open PowerShell. Run these first, every time:

```powershell
cd "C:\Users\tanvi\OneDrive\Desktop\FINAL_PROJECT_INTERNSHIP\Add_Research-"
$py = ".\.venv-text\Scripts\python.exe"
$env:PYTHONIOENCODING = "utf-8"
$env:HF_HOME = "$env:LOCALAPPDATA\huggingface_cache"
git branch --show-current     # must say improve-screen-text
git status --short
```

Do not run `git pull` or switch branches before the work is committed.

### Check the screen text (safe, changes no data)
```powershell
& $py scripts\check_screen_text.py --out ad_dataset\screen_text_review\review_list_after.csv
```

### B. Second OCR (optional)
```powershell
& $py -u scripts\second_ocr_check.py
```
It starts again from the first ad and overwrites `second_ocr_leads.csv`. Results are leads to check, Latin script only.

### C. Re-run evaluations and models
Run after all text edits are final:
```powershell
& $py baselines\extract_text_embeddings.py
& $py baselines\text_baseline.py
& $py baselines\image_fusion_baseline.py
& $py baselines\text_embedding_comparison.py
& $py baselines\hard_subsets.py
& $py baselines\final_model.py
& $py baselines\build_demo_data.py
```
These overwrite result, feature and model files; `main` keeps the old ones.

### Demos
```powershell
& $py baselines\demo.py --test-set
& $py baselines\web_demo.py        # then open http://127.0.0.1:8765, Ctrl+C to stop
```

### F. Commit and push (only when you are happy with it)
```powershell
git add CLAUDE.md AGENTS.md PROJECT_STATUS.md REMAINING_WORK.md RESUME_HERE.md SCREEN_TEXT_IMPROVEMENT.md TANVI_GUIDE.md
git add baselines ad_dataset/annotations/screen_text.csv ad_dataset/screen_text_review ad_dataset/dataset_datasheet.md ad_dataset/labeling_guide.md scripts
git status
git commit -m "Improve screen text (partial AI re-read) and add checks"
git push -u origin improve-screen-text
```
Check `git status` before committing: no videos, `.venv-text/`, `.tmp/` or `.secrets/`. Pushing makes the files visible to everyone with access to the repository, including `TANVI_GUIDE.md`; leave it out of `git add` if it should stay private.

### Do not run
`ad_dataset/tools/make_splits.py`, `scripts/step3_assemble.py`, `scripts/step3b_screen_text_vlm.py`, `baselines/round4_eval.py`, `scripts/round4_build.py`. They overwrite data or results.

## 4. Score table (fill in after step C)

5x5 grouped cross-validation, macro-F1:

| Model | Before | After |
|---|---|---|
| Screen text only | 0.895 | 0.909 |
| TF-IDF speech + screen | 0.923 | 0.926 |
| CLIP image | 0.915 | 0.915 |
| TF-IDF + CLIP | 0.958 | 0.959 |
| e5 text | 0.941 | 0.939 |
| e5 + CLIP | 0.993 | 0.992 |

CLIP image should not change. When reporting "After", disclose the cumulative 110 added rows: 90 preventive and 20 promotional, read by AI without a human check (plus the one December 1 correction). A change in score may come from changed text coverage, not from a better model.

## 5. To continue with Claude Code

Open the `Add_Research-` folder and type:

> Read RESUME_HERE.md and the December 3 review report. Start with the pending fine-print, timing and source-artifact items. Tell me before committing or pushing.
