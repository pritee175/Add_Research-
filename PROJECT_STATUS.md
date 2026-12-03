# Project Status and Handover - Indian Addiction-Ad Dataset (v1)

> **Latest experiment 2026-12-03:** revised text features, all baseline comparisons, separate TF-IDF+CLIP models and demo data rebuilt in isolation. Original baseline artifacts/code preserved. Screen-only CV F1 0.8951 → 0.9094, TF-IDF+CLIP 0.9580 → 0.9592, e5+CLIP 0.9932 → 0.9916; image-only unchanged. New fused model/demo: 15/15 on the familiar frozen test (regression check). Current report: `ad_dataset/screen_text_review/experiment_2026-12-03/README.md`. Earlier “not rerun” statements describe the preserved main-baseline state.

> **Update 2026-12-03.** Done: CSV checks, denser frame sampling, language fix, and AI review of all 2,799 saved v2 frames for 30 flagged ads. December 1 added 95 rows and corrected 1; December 3 appended 15 more, preserving existing bytes (798 screen-text rows now). Pending: fine print, timing and source-artifact review, human checks, evaluations, optional second OCR, commit. The counts and scores below describe the data before these changes. Full record: `RESUME_HERE.md` and `ad_dataset/screen_text_review/REVIEW_2026-12-03.md`.


Status as of 2026-11-28 (Round 4 added). Sections 0 and 5 are current; other sections keep the v1 history.

## 0. START HERE (teammates and AI agents)

**What this repo is.** A research dataset of Indian video ads for alcohol, tobacco and pan masala, labeled promotional vs preventive (with surrogate ads as a hard case), plus baseline classifiers. Target: a pilot paper and a released annotations-and-links dataset.

**Where it stands (2026-11-28, git tag `v1.1-round4`; v1 stays reproducible at `v1.0-labels`).**
- **Data:** 134 collected, **113 usable** (21 excluded or unavailable). Final labels in `ads.csv` `main_label`: 71 promotional, 41 preventive, 1 unclear_mixed (B_0016). Products: tobacco 44, alcohol 37, pan masala 29, elaichi 3. Preventive by product: tobacco 33, alcohol 8, **pan masala 0**. Promotional tobacco: 11.
- **Per-ad features (all automatic, not human-corrected):** speech (`speech.csv`, 391 rows), on-screen text (`screen_text.csv`, 688 rows; partial for long Round 4 ads), 5 sampled frames (`frames.csv`, `ad_dataset/frames/`), evidence notes (`evidence.csv`), AI-filled metadata in `ads.csv`.
- **Labels:** `ann1` and `ai_draft` (AI, same pass), `ai_ann2` (second AI pass, all ads), `ann2` (a teammate, all ads; matches `ai_ann2` on 98 of 103, kappa 0.902). Five disagreements (A_0015, B_0016, B_0017, B_0027, B_0030) were adjudicated by Claude with the project owner's approval (`adjudicator_id` = `claude_adj (approved by project owner)`). The project owner then accepted `ann2` as the final human annotator.
- **Splits:** train 70 / val 16 / test 15 (binary ads, frozen at `v1.0-labels`) plus 11 ads with `split = round4`. The round4 ads take part in cross-validation but not in the frozen train/val/test results.
- **Baselines (5x5 grouped CV, macro-F1, 112 binary ads):** majority 0.38, transcript 0.75, screen text 0.90, TF-IDF text 0.92, CLIP image 0.91, TF-IDF+CLIP **0.96**, e5 text 0.94, e5+CLIP 0.99. Weak spot: preventive messages in non-institutional style (13 ads: TF-IDF+CLIP accuracy 0.77). Details: `baselines/README.md`, last section.

**Model and demo.** Saved models in `baselines/models/` (`model_trainval.joblib`: 86 ads, unchanged; `model_all.joblib`: retrained 2026-11-28 on 112 ads). `python baselines/demo.py --test-set` shows the 15 held-out ads (15/15, interval 0.80-1.00; the main result is the grouped CV). Web demo: `python baselines/web_demo.py`, then open http://127.0.0.1:8765.

**Round 4 (done 2026-11-28).** 15 videos collected; 11 usable (8 promotional, 3 preventive), 4 excluded (A_0081 not Indian; B_0050-B_0052 Tamil/Telugu, removed by the project owner **after** model results were known). The frozen model scored **12/14** on all labelled Round 4 ads and **11/11** after that removal; report both. Labels are AI labels (`ai_ann2`) accepted as final by the project owner, who supplied a label file described as human-assisted; the file reads as AI-written and matched the AI labels on the 11 shared ads, so it is **not** independent human agreement. Reported by the project owner on 2026-11-28: two teammates also watched the full Round 4 videos and approved the labels. This is a human review, not independent labeling, and there is no agreement score. Metadata: only the visible cigarette or pack in A_0077 and A_0079 was confirmed by the owner. Round 4 audio wavs are not in git.

**Progress by part (estimates).** Background research ~80%; dataset v1 ~85%; labels (single annotator, frozen) ~80%; baselines and analysis ~30%; dataset expansion ~10%; paper and release ~5%.

**Caveats you must not lose.**
1. Only one human labeled the ads. There is **no human-human kappa**. The 0.902 is `ann2` vs an AI. Say "single-annotator labels with an AI cross-check".
2. `ann2`'s reasons look AI-assisted (they quote YouTube descriptions the sheet hides). Unresolved: ask her and record the answer (Section 7, item 1).
3. Labels were set largely from the same transcript and screen text the models read, so high scores partly reflect circularity.
4. Style and class are confounded (all preventive ads look like PSAs or films, all promotional ones like commercials). Do not claim the models understand persuasion.
5. 15 test ads is too few for single-split claims; report grouped CV.
6. AI-filled metadata (`promotion_type`, `surrogate_basis`, warning `no` = not seen in sampled frames) is a suggestion, not ground truth. Surrogate labels are a content-based research proxy, not a legal finding.

**Current to-do list (done and remaining): see `REMAINING_WORK.md`.** The notes below are older.

**What needs to be done next, in order.**
1. **Human check (done for v1):** two project teammates watched the whole videos and approved the AI-assisted `ann2` labels. This is a human review, not independent labeling, so there is no human-human kappa. Reported by the project owner on 2026-11-28: the same kind of review is also done for the 11 Round 4 ads. Optional later: blind labeling with `ad_dataset/annotation_sheet_human1.html` to get a kappa.
2. **Verify AI-filled metadata** for Round 4 (brand, year, `promotion_type`, warnings) and complete missing on-screen text. Preventive pan masala is still 0.
3. **Optional human check:** a person with no AI help labels the 30 ads in `ad_dataset/annotation_sheet_human1.html` (ids in `ad_dataset/annotations/sample_ids_human1.txt`; they need those 30 videos), then `python ad_dataset/tools/merge_ann2.py annotators_human1.csv human1 ann2`.
4. **Clean the automatic data:** warning, brand and helpline rows in `screen_text.csv`; worst speech rows; verify the AI-filled metadata.
5. **Stronger models and analysis:** fine-tuned or multimodal models, per-class errors, ablations that separate style from message.
6. **Write the paper**, fill the datasheet placeholders (license, maintainer, update plan), and release annotations and links only.

**Rules for any agent working here.**
- Never use `main_label`, `final_reason`, `exclude_reason`, `label_confidence`, annotator columns, `search_target`, `source_type` or `evidence.direction` as model input (they leak the answer). They may define subsets for analysis only.
- Splits are frozen at `v1.0-labels`. Re-run `make_splits.py` only if the data changes, and then tag a new version.
- Do not regenerate `speech.csv` or `screen_text.csv`; append only. Do not commit videos, `.secrets/` or `.hf_cache/`.
- Edit CSVs with Python and keep each file's line endings; never save `ads.csv` from Excel.
- Report results honestly: say what the number does and does not show, and keep the caveats above next to any claim.
- Legacy clutter that can be deleted: `ad_dataset/ann2_backup.json` and `ad_dataset/annotation_sheet.before_edit.html` (a teammate's backup and an old sheet copy).
- Reproduce the baselines: `python baselines/extract_clip_features.py` (downloads CLIP to `.hf_cache/`; the saved features are already in `baselines/features/`), then `python baselines/text_baseline.py`, `python baselines/image_fusion_baseline.py`, `python baselines/hard_subsets.py`.

## 1. In one minute

**Goal.** Build a labeled video dataset of Indian ads for alcohol, tobacco and pan masala, so a model can learn to tell **promotional** ads (make the product attractive) from **preventive** ones (warn against use), including **surrogate advertising** (for example a "music CD" or "soda" ad that really sells whisky).

**Where we are.**
- 119 videos collected, **102 usable** (17 excluded: removed from YouTube, not Indian, not ads, amateur films or duplicates).
- Each usable video has speech transcripts. On-screen text exists for all 102 (round 1 earlier, rounds 2 and 3 on 2026-11-06).
- **All AI work is done:** every usable ad has an AI label (`ai_ann2`), speech, screen text, frame and evidence rows, and AI-filled metadata. **Labels are FINAL for v1 (decision of the project owner, 2026-11-20):** `ann2`, a teammate, is the accepted human annotator, and the 5 disagreements with the AI were adjudicated. Limitations: only one human labeled; her labels match `ai_ann2` on 98 of 103 ads and her reasons look AI-assisted; there is no human-human kappa. So the labels are drafts, not ground truth, and there is **no valid inter-annotator agreement number**.
- The data is **imbalanced**: 63 promotional-targeted vs 39 preventive-targeted (final labels: 63 promotional, 38 preventive, 1 unclear_mixed). Preventive alcohol has 5 ads (plus 1 unclear_mixed) and preventive pan masala has **0**. Round 3 added 13 preventive ads; further YouTube searches found no more usable ones, so this gap is documented, not fixed.

**The three things that matter most next:**
1. v1 labels are frozen (git tag `v1.0-labels`). Optional later: an independent human labels the 30-ad sample (`ad_dataset/annotation_sheet_human1.html`, ids in `annotations/sample_ids_human1.txt`) to get a human-human kappa.
2. Check the AI-filled metadata (Section 7, item 8) while labeling.
3. Do not report the 0.902 kappa as human-human agreement (it is `ann2` vs an AI). Describe the labels as single-annotator labels with an AI cross-check.

## 2. The project in plain terms

- **Scope (v1).** Video ads only: commercial ads and public-health campaign videos. Excluded: static images, hoardings, movie scenes, news clips, ordinary user posts. India only. Product focus: alcohol, tobacco (cigarettes and smokeless) and pan masala.
- **Labels.**
  - `promotional` - main message makes the product or brand attractive, encourages trial or purchase, or normalizes use. A small required warning does not change this.
  - `preventive` - main message warns about harm, discourages use, or supports quitting.
  - `unclear_mixed` - substantial messages in both directions, or purpose genuinely unclear. Reason must be recorded.
  - `excluded` - not an ad or campaign, duplicate, incomplete, or too poor to judge. Reason must be recorded.
- **Hard cases** (full text in `ad_dataset/labeling_guide.md`): "drink responsibly" corporate ads, surrogate advertising (`surrogate_verified` vs `surrogate_possible`; our surrogate label is a content-based research proxy, not a legal finding), and pan masala ads that are not automatically gutka ads.
- **Intended process (from the project guide).** Two annotators label every ad independently and blind. A third person adjudicates disagreements. Cohen's kappa is computed on the two original labels before adjudication. Both original answers are always kept.

## 3. Repo map

| Path | What it is |
|---|---|
| `ad_dataset/annotations/ads.csv` | **Main table**, one row per ad (31 columns: metadata, product, brand, label fields, split). |
| `.../annotators.csv` | Every annotator's label per ad (`ann1`, `ai_draft`, `ai_ann2`, `ann2`) with `agreed_flag`, `final_label`, `adjudicator_id`. |
| `.../speech.csv` | Speech transcripts, timestamped (Sarvam ASR). |
| `.../screen_text.csv` | On-screen text read from keyframes, typed (brand, warning, helpline, tagline...). |
| `.../frames.csv`, `.../evidence.csv` | Sampled frame list (5 per ad, in `ad_dataset/frames/`) and evidence notes. Round 1 notes were written by hand; rounds 2-3 notes are generated from screen text and speech. |
| `ad_dataset/annotation_sheet.html` | Blind labeling tool for human annotators (see Section 8). |
| `ad_dataset/candidates/candidates_all.csv` | Every candidate YouTube link found by search (rounds 1-3, 299 rows) with the review `decision`. Record of what was considered; downloaded ads are in `ads.csv`. |
| `ad_dataset/tools/` | `build_annotation_sheet.py`, `merge_ann2.py`, `make_splits.py`. |
| `scripts/` | Pipeline scripts for ASR, OCR and keyframes. |
| `ad_dataset/labeling_guide.md`, `dataset_datasheet.md` | Label rules, and the dataset description (a living document). |
| `research_notes/` | Background research (existing datasets, Indian regulation and surrogate ads, stance methods, venues). |
| `ad_dataset/audio/`, `ad_dataset/frames/` | 16 kHz wavs (243 MB) and sampled frames (40 MB). In git. |
| `ad_dataset/videos/` | **NOT in git** (1.7 GB, over GitHub's file limit). See Section 9. |

## 4. How the data was built (pipeline)

IDs: `A_xxxx` = commercial/promotional-targeted search, `B_xxxx` = public-health/preventive-targeted search. The prefix reflects how we searched, not the final label.

1. **Collect.** Manually found YouTube links (collectors "A" and "B"), recorded in the register, then in `ads.csv`. Round 1: 70 ads (`A_0001-A_0037`, `B_0001-B_0033`). Round 2: 36 ads (`A_0038-A_0073`) found by brand-name search. Round 3: 13 preventive ads (`B_0034-B_0046`) chosen from the preventive candidate list.
2. **Download.** `yt-dlp`, max 720p, to `ad_dataset/videos/<ad_id>.mp4`. Three videos had been removed from YouTube (A_0020, B_0024, A_0057).
3. **Audio.** `ffmpeg` to 16 kHz mono wav in `ad_dataset/audio/`.
4. **Speech to text.** Sarvam `saaras:v4` (cloud, **audio only is uploaded, never video**), in silence-aware chunks of 10-25 s, per-segment language. An API key is needed (`.secrets/speech_key.txt`, git-ignored). Script: `scripts/step2d_asr_sarvam.py`. Whisper variants exist as fallback. Output rows are marked `automatic`.
5. **Screen text.** Keyframes every 2 s (every 3 s or more for ads over 60 s), deduplicated by image difference (`scripts/extract_keyframes.py`), then read by a vision-language model (Claude) into typed rows. Output rows marked `automatic`. This replaced an earlier noisier EasyOCR pass.
6. **Labels (draft).** Claude labeled the first 70 ads in one pass (`ann1` and `ai_draft` are the same pass, not independent). A second Claude pass (`ai_ann2`) was run later on the round 1-2 ads, and extended to the 8 round-3 ads on 2026-11-06.
7. **Pre-filled field.** `statutory_warning_present = yes` was set for 12 pan masala ads where a "chewing of pan masala is injurious to health" warning was read from frames. Marked as an automatic suggestion for annotators to confirm.
8. **Splits.** `make_splits.py` assigns train/val/test grouped by campaign or brand so near-copies never straddle splits, stratified by search target, fixed seed 42. Current: **train 71 / val 16 / test 15**.

## 5. Current numbers (113 usable ads)

| | Count |
|---|---|
| Total rows in `ads.csv` | 134 |
| Usable | 113 |
| Excluded or unavailable | 21 (includes A_0081, B_0050, B_0051, B_0052 from Round 4) |
| By product (usable) | tobacco 44, alcohol 37, pan masala 29, elaichi 3 |
| Final labels | promotional 71, preventive 41, unclear_mixed 1 |
| Preventive by product | tobacco 33, **alcohol 8**, pan masala 0 |
| Promotional by product | pan masala 29, alcohol 28, tobacco 11, elaichi 3 |
| Speech coverage | all usable ads except a few music-only ones |
| Screen-text coverage | 688 rows incl. excluded ads, all `automatic`; partial for long Round 4 ads |
| AI labels | `ai_ann2` covers the v1 ads and 14 Round 4 ads |
| Human labels | v1: `ann2` (AI-assisted, approved by two human reviewers). Round 4: AI labels, approved by two teammates who watched the videos (not independent) |

Why the first nine were excluded: three videos were removed from YouTube; A_0040 is a Pakistani Gold Flake pack (Urdu script); A_0063 is likely a Pakistani ad; A_0039 is a VHS rip of unverified origin; A_0070, A_0071 and A_0073 are explainer videos, not ads. B_0034 and B_0036 are duplicates of B_0019 and B_0003 (transcript match). Rows were kept, not deleted, with `exclude_reason` filled.

## 6. What has been DONE (chronological)

1. Collected and downloaded round 1 (70 ads); extracted audio, ASR, keyframes and screen text.
2. Moved screen text from noisy OCR to VLM-read text (456 rows, 67 ads); documented the method in the datasheet.
3. Pre-filled `statutory_warning_present` for 12 ads.
4. Built the **blind human annotation sheet** and its generator.
5. Ran an AI second pass (`ai_ann2`), wrote `merge_ann2.py` (merge an annotator export and compute kappa).
6. Handled the two failed downloads; filled in the Product focus placeholder in the guide.
7. Built the grouped train/val/test splits.
8. Round 2: searched by brand, reviewed candidates, downloaded 35 ads, added metadata and speech, removed 6 doubtful ones, fixed metadata errors (for example A_0059 is Kamla Pasand pan masala, not alcohol), added `ai_ann2` labels.
9. Updated the datasheet counts and limitations.
10. Built the preventive candidate list; round 3 downloaded the 13 accepted ones (B_0034-B_0046), added speech, found 2 duplicates, rebuilt splits and the sheet.
11. Searched for more preventive alcohol and pan masala ads (111 candidates). Four were accepted, but on checking none was Indian and on-topic, so none was added.
12. Screen text for the 41 round-2 and round-3 ads (188 rows); `statutory_warning_present = yes` set for 9 pan masala ads where the warning text was read (A_0054, A_0059, A_0060, A_0064-A_0069).
13. Excluded A_0031 (a review, not an ad), A_0062 (likely Pakistani), B_0039 and B_0046 (amateur films), B_0043 (cut off). `build_annotation_sheet.py` now skips excluded ads (103 in the sheet).
14. AI work finished (2026-11-06): `ai_ann2` labels for the 8 round-3 ads; frames (5 per ad, `frames/review_r23/`) and evidence rows for the 36 ads that lacked them; metadata filled for all 103 ads (`promotion_type`, `shown_product`, `implied_product`, `surrogate_basis`, `statutory_warning_present`, `responsible_message_present`, `celebrity_present` where known, `language_summary`).
15. Second annotator and adjudication (2026-11-20): `ann2` (a teammate, 103 ads) merged into `annotators.csv`; agreement with `ai_ann2` 95.1%, kappa 0.902 (an AI reference, so not human agreement). The 5 disagreements were adjudicated by Claude with the project owner's approval: A_0015 promotional, B_0016 unclear_mixed, B_0027 preventive, B_0030 preventive, B_0017 excluded as a duplicate of B_0002 (same video). `final_label` copied to `main_label` with `final_reason` and `label_confidence`; B_0037 moved into B_0002's campaign group so the Hindi and English versions share a split; splits rebuilt.
16. Decision (2026-11-20): the project owner accepted `ann2` as the final labels; the independent 30-ad human sample was not run (the sheet and sample ids are kept for later). Baselines were run (`baselines/`: text, CLIP image, fusion, style-vs-message subsets). v1 tagged `v1.0-labels`.
17. Cleanup: merged the candidate lists into `candidates_all.csv`; removed the old register, the merged `ai_ann2` export, caches and logs.

## 7. What is REMAINING

**A. Needs a human (blocking for any credible result).**
1. **Real annotators.** The guide requires two independent human annotators and an adjudicator. `ann1`, `ai_draft` and `ai_ann2` are AI. `ann2` (103 ads) agrees with `ai_ann2` on 98 and its reasons look AI-assisted (they quote YouTube descriptions the sheet hides). The project owner accepted `ann2` as final on 2026-11-20, so v1 is single-human-annotated with this caveat. **Answer recorded 2026-11-23 (from the project owner): AI was used for `ann2`'s labels and reasons, and the AI output was approved by two human reviewers.** The two reviewers are project teammates and they watched the whole videos (project owner, 2026-11-23). Still to record: whether each reviewed all ads or a split. Report this as an AI-assisted process with two-human approval, NOT as independent human-human agreement; the 0.902 stays AI-vs-annotator agreement.
2. **Adjudication** was done on 2026-11-20 by Claude, approved by the project owner (`adjudicator_id` = `claude_adj (approved by project owner)`). A human adjudicator may still revisit A_0015, B_0016, B_0017, B_0027 and B_0030.

**B. Data gaps I can do once decisions are made.**
4. **Class balance.** 63 promotional-targeted vs 39 preventive-targeted. Alcohol-preventive (5) is thin and pan masala preventive (0) does not exist. Preventive pan masala ads are almost absent on YouTube; state this in the paper. Promotional tobacco has only 4.
5. **Round 2 and 3 completeness.** Screen text is done for both (read from contact sheets of deduplicated keyframes, built with `scripts/make_contact_sheets.py`). Frame and evidence rows are also done. A_0062 (likely Pakistani), A_0031 (a review, not an ad), B_0039 and B_0046 (amateur films) and B_0043 (cut off) were excluded on 2026-11-06. Four ads have no speech (A_0041, A_0047 and others), possibly music-only.
6. **Weak round-2 labels.** 26 of the 29 round-2 `ai_ann2` labels were first made from title, brand and transcript only (confidence medium); on 2026-11-06 they were checked against the on-screen text and no contradiction was found, and the reason says so. They are all "promotional", partly because we searched by commercial brand. Do not treat them as evidence.
7. **No `unclear_mixed` ground truth yet.** Final labels contain only 1 (B_0016). Diageo and Pernod Ricard "responsible drinking" candidates are the best source of real mixed cases.
8. **AI-filled metadata to verify.** These are suggestions, not ground truth: `promotion_type` (direct 41, surrogate_verified 19, surrogate_possible 2, uncertain 1 [A_0017], not_applicable 40) and `surrogate_basis` (22 ads; verified = same brand name/logo as the restricted product, a content proxy only). `statutory_warning_present = no` means no warning was seen in sampled frames, so verify it, especially A_0009 and A_0007. `responsible_message_present` is yes for 6 ads and left blank for preventive ads. `celebrity_present` is yes for 16 and still `unknown` for 57. `shown_product` is unknown only for A_0016 and A_0017. `main_label`, `final_reason`, `label_confidence` are blank on purpose: they come from the human labels. `year` is unknown for nearly all ads.
9. **Cleaning.** Speech and screen text are automatic and noisy (long ads have few, long speech rows). Priority: correct warning, brand and helpline rows.
10. **Register.** The original register was removed; `ads.csv` is now the only register.

**C. Dataset-level.**
11. Small test set (15 ads). Metrics will be very noisy.
12. Everything was collected over a few days (2026-10-29 to 2026-11-01), so no time spread.
13. The datasheet still has `[FILL IN]` placeholders for pilot kappa and full-set agreement.
14. **Licensing.** Videos are third-party YouTube uploads, many re-uploads of old TVCs. Plan to release annotations and links only, not the video files.

## 8. The plan, step by step

**Phase 1 - Rebalance (done for now; kept for reference).**
1. Open `ad_dataset/candidates/candidates_all.csv`. Change `keep?` to `keep it` or `reject`; decide the `maybe` rows (duplicates and language variants: take few; corporate "responsible drinking" ads: keep a handful). Target at least 15 alcohol-preventive.
2. Download the accepted ones: `yt-dlp -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 --ffmpeg-location .tmp/bin -o "ad_dataset/videos/<ad_id>.mp4" <url>`. New IDs continue as `B_0034...`. Add a row to `ads.csv` per ad (same columns as round 2; `search_target = preventive`).
3. Extract audio, run Sarvam ASR, extract keyframes, read screen text, and append (do **not** regenerate) the new rows in `speech.csv` and `screen_text.csv`, so existing corrections are not overwritten.
4. Re-run `python ad_dataset/tools/make_splits.py`. **Do this only before any model is trained.** After that, freeze the split.

**Phase 2 - Finish round-2 and round-3 data (DONE on 2026-11-06).** Screen text, frames and evidence rows now exist for every usable ad.

**Phase 3 - Human labeling (DONE for v1: `ann2` accepted as final on 2026-11-20; an independent 30-ad human check is optional and the sheet is ready).**
1. Rebuild the sheet after Phase 1: `python ad_dataset/tools/build_annotation_sheet.py`.
2. Annotator 1 and annotator 2 each open `ad_dataset/annotation_sheet.html` in Chrome or Edge, **without looking at `annotators.csv`**, label every ad (label, confidence, one-line reason) and click **Export CSV**. The sheet hides existing labels, source type, title and search target. Progress saves in the browser. It needs the `videos/` folder next to it.
3. Merge each export: `python ad_dataset/tools/merge_ann2.py <export.csv> <annotator_id>`. Usage: `merge_ann2.py export.csv <annotator_id> <reference_id>`; the script now takes the reference annotator (default `ai_ann2`).
4. Report kappa on the two original human labels, before adjudication.

**Phase 4 - Adjudication and final fields (labels DONE 2026-11-20; metadata checks remain).**
1. Third person resolves every disagreement; record `adjudicator_id` and `final_label` in `annotators.csv`.
2. Copy final labels into `main_label`; fill `final_reason`, `exclude_reason`, `label_confidence`.
3. Confirm or correct the AI-suggested `promotion_type` and `surrogate_basis` using the guide's rules (`surrogate_verified` only with a documented brand or logo link; otherwise `surrogate_possible`).
4. Fill `statutory_warning_present`, `celebrity_present`, `responsible_message_present`.

**Phase 5 - Clean and freeze.** Correct warning/brand/helpline rows in screen text and the worst speech rows. Fill the datasheet placeholders. Tag a release (annotations and links only).

**Phase 6 - Baselines (text baselines DONE 2026-11-20, see `baselines/README.md`; CV macro-F1 0.93 text, 0.94 CLIP image, 0.96 fused; see `baselines/README.md`).** Train simple classifiers on transcript, screen text and frames using the frozen splits, report per-class results, and be explicit about the small test set. Fields never to use as model input: `main_label`, `final_reason`, `exclude_reason`, annotator decisions, `evidence.direction`.

## 9. How to work with this repo

- **Videos are not in git.** Get them from the project owner's machine (`E:\Research_FF\ad_dataset\videos`, 1.6 GB), or re-download from the `source_url` column. Three are gone from YouTube.
- **Secrets.** Never commit `.secrets/` (Sarvam API key). It is git-ignored. Ask the owner for a key if you need to run ASR.
- **Environment.** Scripts expect a Python venv with `opencv-python`, `easyocr`, `requests`, `imageio-ffmpeg`, plus `yt-dlp` and `ffmpeg`. The venv itself is not in git. Paths in `scripts/` are hard-coded to `E:\Research_FF` and need adjusting on another machine.
- **Editing CSVs.** Use Python or a spreadsheet that keeps UTF-8; many fields are Hindi, Tamil, Bengali and Marathi. Files use CRLF line endings. Close a CSV in Excel before scripts write to it (a locked file causes write errors).
- **Run everything from the repo root** (`python baselines/text_baseline.py`). In Git Bash, `python` needs `E:/...` paths, not `/e/...`. Set `PYTHONIOENCODING=utf-8` when printing Hindi. Model weights are cached on the project disk in `.hf_cache/` (git-ignored; set `HF_HOME` to change it).
- **Never open `ads.csv` in Excel and save it.** That once rewrote every `date_collected` to `DD-MM-YYYY`. Edit with Python (keep the file's line endings) or a text editor.
- **Sheet builder options:** `python ad_dataset/tools/build_annotation_sheet.py [--id NAME] [--sample N --seed S] [--out FILE]`. The export uses `--id` as `annotator_id`, and each id has its own browser storage, so keep the same browser and file path while labeling.
- **Do not regenerate `speech.csv` or `screen_text.csv` wholesale.** The assemble scripts rebuild them from scratch and would erase manual corrections. Append new ads only.

## 10. Risks and caveats to keep in mind

- **Label circularity.** All current labels come from the same AI family. Agreement between them (kappa 0.866 between `ann1` and `ai_ann2` on the 68 first-round ads with video, 0.902 between `ann2` and `ai_ann2` on 102+1 ads) measures self-consistency, not reliability. Do not cite it.
- **Class and product skew.** Promotional ads are mostly pan masala and alcohol; preventive ads are almost all tobacco. A model could learn the product, not the stance. This is why alcohol-preventive and tobacco-promotional ads matter.
- **Small data.** 102 ads against a plan of 150-200 for the pilot and 300-500 per class later.
- **External processing.** Audio went to Sarvam, and frames were read by Claude. Mention this in any ethics or data statement.
- **Wellbeing.** Content includes addiction-promoting material. Annotators should take breaks and may flag distressing ads instead of forcing a label.

## 11. Open questions for the team

1. Did the second annotator (`ann2`) use any AI tool or look the videos up? Record her answer in Section 7, item 1. Who will do the optional independent 30-ad check, and by when?
2. Accept that preventive pan masala ads are not available, or source them manually (state tobacco-control cell sites, Doordarshan archives)?
3. Do we collect more promotional tobacco ads (only 4 now) in the same round?
4. Release plan: annotations and links only, or request permission for videos?
