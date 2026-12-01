# Dataset Datasheet: Indian Addiction-Related Video Ads (v1.1)

## 1. Motivation

To study whether Indian video advertisements related to alcohol, tobacco and pan masala are promotional or preventive, including surrogate advertising. We are not aware of a public dataset with this labeling for Indian video ads.

## 2. Composition

- 134 rows in `annotations/ads.csv`; 113 usable; 21 excluded or unavailable (removed from YouTube, not Indian, not ads, amateur or incomplete films, duplicates, or Round 4 language exclusions).
- Labels of usable ads: 71 promotional, 41 preventive, 1 unclear_mixed.
- Products: tobacco 44, alcohol 37, pan masala 29, elaichi 3.
- Preventive by product: tobacco 33, alcohol 8, pan masala 0. Promotional by product: pan masala 29, alcohol 28, tobacco 11, elaichi 3.
- Languages: mainly Hindi, English and code-mixed Hindi-English; a few Tamil, Bengali, Marathi and unknown.
- Splits: train 70, validation 16, test 15, grouped by campaign or brand and stratified by collection target (seed 42). The 11 usable Round 4 ads are marked `round4` and are used in cross-validation only.
- Per-ad material: speech (`speech.csv`), on-screen text (`screen_text.csv`), sampled frames (`frames.csv`), evidence notes (`evidence.csv`) and audio.

## 3. Collection process

- Manual, individually reviewed selection of YouTube videos found through brand and campaign searches, downloaded with yt-dlp. No automated bulk scraping.
- Collected in late October and November 2026 in four rounds, so there is little time spread.
- Identifiers: `A_` marks a promotional-targeted search and `B_` a preventive-targeted search. The prefix is not the label.
- Round 4 added 15 videos. One was excluded as not Indian (A_0081). Three Tamil and Telugu ads (B_0050, B_0051, B_0052) were excluded by the project owner **after** model results on them were known. Earlier rounds keep their Tamil, Bengali and Marathi ads.
- Only public advertising content was collected.

## 4. Processing and labeling

### Processing

- Speech: Sarvam `saaras:v4`; only audio was uploaded. Automatic and not corrected.
- On-screen text: read from keyframes by an AI vision-language model (Claude). EasyOCR was tried first and dropped. Automatic and not corrected; text is partial for long Round 4 ads.
- Metadata fields (`promotion_type`, `surrogate_basis`, shown and implied product, warnings, celebrity, language) were filled by AI and are largely unverified. A statutory warning marked "no" means none was seen in sampled frames.

### Labels

- `ann1` and `ai_draft`: one AI pass over the first 70 ads.
- `ai_ann2`: a second AI pass over all ads (kappa 0.866 against `ann1`).
- `ann2`: annotator labels for 103 v1 ads. **AI was used for these labels and reasons.** The output was approved by two project team members who watched the full videos. Whether each reviewed all ads or a part is not recorded.
- Agreement between `ann2` and `ai_ann2`: 98 of 103 (95.1%), Cohen's kappa 0.902. **This is agreement with an AI reference, not human-human agreement.**
- The five disagreements (A_0015, B_0016, B_0017, B_0027, B_0030) were adjudicated by an AI model (Claude) with the project owner's approval.
- Round 4: AI labels (`ai_ann2`). The project owner reported on 2026-11-28 that two team members watched the videos and approved the labels. A second label file supplied by the owner appeared to be AI-written and is not counted as an annotator. No kappa is reported.
- **No independent human annotation has been done.** A 30-ad sample sheet (`annotation_sheet_human1.html`, ids in `annotations/sample_ids_human1.txt`) is provided for it.

## 5. Uses

- Intended: training and evaluating promotional-versus-preventive classifiers, and studying shortcut learning.
- Not intended: legal or regulatory decisions about surrogate advertising.

## 6. Distribution

- Release annotations and source links. Video files are third-party content and are not distributed.
- License: not yet decided.

## 7. Maintenance

- Maintainer: the project team (contact to be added).
- Versions: git tags `v1.0-labels` (101 binary ads) and `v1.1-round4` (112 binary ads).

## 8. Known limitations

- Small dataset with class and product imbalance; no preventive pan masala ads.
- Labels are AI-assisted and were set largely from the same transcript and screen text the text models read (circularity).
- Style and class are confounded.
- Some videos are third-party re-uploads and some have since been removed from YouTube.
- Findings are specific to India and may not transfer to other regulatory settings.
