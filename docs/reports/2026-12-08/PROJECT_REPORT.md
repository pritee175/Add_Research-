# Final Internship Project Report

Promotional versus Preventive Classification of Indian Addiction-Related Video Advertisements

Final local handover for mentor review - 8 December 2026

## 1. Outcome and scope

The project delivers a working local research prototype and reproducible internal comparisons on the existing 112-ad dataset. The main TF-IDF plus CLIP model achieves corrected repeated-grouped-CV macro-F1 0.9735 and mean accuracy 0.9766. This is internal label consistency, not independent generalization. No new experiments, labels or videos are needed to present this completed internship work honestly.

Dataset searches and acquisition are stopped by team instruction. The unfinished unseen collection is retained as historical preparation, not a completed test dataset. The handover is complete within available technical evidence; manuscript approval and authorship details remain human responsibilities.

## 2. Dataset and team verification

The full register has 134 entries; 112 binary-labeled ads are analyzed: 71 promotional and 41 preventive. All 112 required original videos have been restored. The earlier restoration found 131 supplied MP4 files including excluded/out-of-scope entries; restoration did not change inclusion decisions.

The team stated: "Our team has manually verified all 112 advertisement labels and confirmed that they are correct." The contemporaneous record is included as team_verification_record.json. There were zero reported corrections. Reviewer names, actual verification dates and individual independent responses were not provided. Therefore the package records completed team-reported verification but no independent agreement score. Blank annotation templates and software smoke-test exports are not human evidence.

The labels began as AI-assisted references. Team verification does not erase the possible dependence between label decisions and transcripts/screen text used as classifier inputs.

## 3. Methodology and implementation

The prediction unit is an advertisement. Historical speech and screen text feed word/character TF-IDF with training-fold-only vocabulary fitting. Frozen CLIP ViT-L/14 produces normalized 768-dimensional frame embeddings; their mean is normalized. Balanced logistic regressions use C=10 and at most 2,000 iterations. The main fusion averages promotional probabilities and predicts promotional only above 0.5. Encoders are not fine-tuned. Multilingual E5 and other combinations are retained as comparisons, not new deployed architectures.

Figure 1. Architecture. Historical text extraction and live manually supplied text are distinguished.

## 4. Evaluation and results

Historical results were reproduced previously. Corrected evaluation uses 71 connected groups and five repetitions of five folds, frozen before fitting. All 25 test folds contain both classes and have zero overlap of known connected groups. Unknown semantic relationships may remain. Every ad is tested five times, so 560 repeated predictions are not 560 independent ads. Fold SD is descriptive rather than a confidence interval.

| Method | Historical F1 | Corrected F1 | SD | Corrected accuracy |
|---|---:|---:|---:|---:|
| Majority | .3787 | .3880 | .0053 | .6340 |
| Speech TF-IDF | .7496 | .7681 | .0841 | .7857 |
| Screen TF-IDF | .8951 | .9037 | .0725 | .9123 |
| Screen without cue categories | .8460 | .8643 | .0667 | .8711 |
| Combined TF-IDF | .9225 | .9487 | .0478 | .9549 |
| CLIP | .9146 | .9216 | .0709 | .9270 |
| E5 | .9410 | .9600 | .0354 | .9643 |
| TF-IDF+CLIP (main) | .9580 | .9735 | .0362 | .9766 |
| E5+CLIP | .9932 | .9900 | .0199 | .9910 |
| TF-IDF+E5 | .9536 | .9616 | .0367 | .9659 |
| TF-IDF+E5+CLIP | .9702 | .9836 | .0318 | .9855 |
| Product-only diagnostic | not recorded | .8191 | .0963 | .8300 |
| Source-only diagnostic | not recorded | .8622 | .0490 | .8841 |

The main fusion exceeds either individual modality descriptively. E5 plus CLIP is the highest observed comparison, but no significance or state-of-the-art claim is warranted. Product-only and source-only scores of 0.8191 and 0.8622 expose confounding. Product/source metadata are not final classifier inputs.

The original 14-ad Round 4 result remains 10/14 text, 10/14 image and 12/14 fusion. The post-result language-filtered subset gives 9/11, 9/11 and 11/11; it is explicitly selective and does not replace the original. The 15-ad historical fixed test gives 14/15, 15/15 and 15/15; it is not an independent prospective holdout.

## 5. Working application

The local web app provides stored historical cards, a genuine live text branch, optional live image/fused video inference, video playback and a stored-only offline fallback. The saved live classifier was trained on all 112 ads; demonstrations on those originals are functional checks. Entering transcript/screen text is manual. Automatic ASR/OCR is not integrated into this live workflow.

The current runtime starts the preserved video environment successfully. The final browser smoke check displayed corrected metrics, returned preventive with P(promotional)=0.41 for a short software-test sentence, loaded the A_0004 video (30.58068 seconds, readyState 4), revealed its stored output and loaded the offline page. This test sentence is not a new dataset observation. Existing image-only/fused inference evidence is preserved rather than rerun unnecessarily.

## 6. Discussion and limitations

The prototype shows that simple heads over frozen features can reproduce this collection's labels. Small sample size, source/product shortcuts, narrow language coverage and absent product/class cells limit interpretation. Unsupported CNN comparisons have been removed. No independent unseen-video score, human agreement coefficient or guarantee of publication readiness is claimed.

Historical cached images and live fraction-based frame sampling differ. Prior checks reproduced cache embeddings above 0.99999 cosine on identical historical JPEGs, while selected live/cache comparisons were 0.9127, 0.9549 and 0.9919. This is a preprocessing/deployment limitation, not evidence to tune model weights. The deterministic prospective pipeline is prepared but not used to rewrite historical results.

## 7. Future work

Future research may evaluate a permitted, genuinely unseen group-disjoint holdout; obtain independent original reviewer records; resolve duplicate/campaign candidates; and standardize preprocessing under an approved protocol. Automatic speech recognition and screen-text extraction need language-quality assessment, provenance and runtime testing before becoming an integrated application feature. These are future work, not internship completion claims. No acquisition is active.

## 8. Conclusion

The internship outcome is a functioning, documented multimodal research prototype with preserved historical evidence and corrected internal evaluation. The strongest defensible conclusion is high agreement with team-verified, initially AI-assisted labels on this convenience sample. External validity remains unestablished. The final manuscript and package are prepared for mentor review, not guaranteed publication acceptance.

## 9. Handover and evidence

Read README_HANDOVER.md and DEMONSTRATION.md first. The working application remains in the existing Add_Research checkout on codex/research-validation. RESEARCH_PAPER.pdf and RESEARCH_PAPER.tex provide an IEEE-style review copy and editable IEEEtran source. verified_results.csv retains exact values. The repository's research_audit/runs/historical_v2 and corrected_v1 retain complete predictions, metrics and run fingerprints; research_audit/folds/corrected_v1 retains frozen folds. Existing private media, annotation mappings, encoder weights and credentials must stay local unless rights and sharing are approved.
