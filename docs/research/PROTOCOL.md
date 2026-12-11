# Corrected evaluation protocol v1

Frozen before corrected predictions on 2026-12-04. This is an internal protocol
freeze, not an external preregistration. No performance-guided seeds or exclusions.

- Same 112 retained binary ads, labels, text and frozen CLIP/E5 caches as history.
- Five repeats of five folds, seeds 0,1,2,3,4. Classification threshold >0.5.
- Main model remains TF-IDF + CLIP. E5 + CLIP remains a comparison.
- Reproduce all seven previously evaluated combinations; retain majority, speech,
  screen and screen-without-cues ablations. Report every method, not just the winner.
- C=10, balanced logistic regression, max_iter=2000. No parameter search.
- Vocabulary/IDF, classifiers and diagnostic one-hot encoders fit training folds only.
- Connected groups combine brand, campaign and recorded duplicate/YouTube links.
  Normalize punctuation/case/spacing in names, preserve case in YouTube IDs.
  DB Siggnature (Dilbagh) links to Dilbagh based on existing brand/title metadata;
  Wills campaign and brand branches connect. Unknown values do not join unrelated ads.
- Correct group permutation before SGKF assignment, matching upstream #32540 logic.
  Use the original 1.6.1 environment through shuffle=False after remapping group codes.
  Regression dataset tested across 100 seeds; these test seeds do not select experiment seeds.
- Store and hash `folds/corrected_v1/folds.json` before evaluating any corrected model.
  Reject changed inputs/rules/implementation, overlapping groups or missing classes.
- Product-only and source-only: separate train-only OneHotEncoder + balanced LR
  diagnostic classifiers on exactly the same folds. Never feed metadata to main models.
- Report per-fold and per-ad probabilities, fixed-label confusion matrices, both class
  precision/recall/F1, accuracy, macro-F1, fold mean and descriptive population SD.
  Pooled repeated predictions are not independent observations; no naive fold SE,
  p-value or inference from non-overlapping SDs. No calibrated-confidence claim.
- Preserve historical post-result exclusions and 14-ad Round 4 record. Corrected CV
  still inherits selection bias from the retained dataset. A new untouched holdout,
  independent video labels and human metadata/campaign review remain necessary.
- Preserve two duplicated end-frame instances in historical caches. Cache keys and
  multiplicities are checked against manifests; changing extraction would be a separate experiment.
- No video-content deduplication claim: raw videos absent. Known relationships only.

Implementation reference: https://github.com/scikit-learn/scikit-learn/pull/32540

Observed connected-group merges before fitting: B_0002/B_0037 (passive-smoke campaign previously split by the duplicate special case); A_0005/A_0008/A_0035 (Dilbagh extension); all five Wills ads. No other unobserved aliases were invented.
