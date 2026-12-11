# Verified presentation and paper statements

## Problem and contribution

Classify promotional versus preventive stance in a small collected set of Indian
addiction-related advertisements. This is a dataset-and-evaluation baseline using
existing pretrained encoders and simple classifiers, not a new foundation model or
a demonstrated state-of-the-art result. "Surrogate" is a content annotation here,
not a legal determination.

## Architecture

```mermaid
flowchart LR
    A[Ad video] --> B[Speech and on-screen text]
    A --> C[Sampled frames]
    B --> D[Train-fold TF-IDF vocabulary and IDF]
    D --> E[Balanced logistic regression]
    C --> F[Frozen CLIP ViT-L/14]
    F --> G[Mean pool and L2 normalize]
    G --> H[Balanced logistic regression]
    E --> I[Average two promotional probabilities]
    H --> I
    I --> J[Greater than 0.5: promotional]
    I --> K[Otherwise: preventive]
```

TF-IDF uses word 1-2 and character 2-5 grams. Existing E5 cached text embeddings
provide an alternative text branch; they do not replace the declared main model
after seeing results. Frozen encoders are not fine-tuned. Cached experiments rerun
classifiers, not original video decoding, ASR, screen-text extraction or encoder
feature generation. Live text uses the existing all-112-ad model; stored test cards
use historical train+validation predictions. Neither is a new holdout evaluation.

## Slide-ready result table

Macro-F1 is the mean across 25 folds; corrected SD is descriptive fold variation.

| Existing model | Historical F1 | Corrected F1 ± SD | Corrected accuracy |
|---|---:|---:|---:|
| TF-IDF | 0.9225 | 0.9487 ± 0.0478 | 95.49% |
| CLIP | 0.9146 | 0.9216 ± 0.0709 | 92.70% |
| E5 | 0.9410 | 0.9600 ± 0.0354 | 96.43% |
| TF-IDF + CLIP (main) | 0.9580 | 0.9735 ± 0.0362 | 97.66% |
| E5 + CLIP (comparison) | 0.9932 | 0.9900 ± 0.0199 | 99.10% |
| Product-only diagnostic | — | 0.8191 ± 0.0963 | 83.00% |
| Source-only diagnostic | — | 0.8622 ± 0.0490 | 88.41% |

All original 33 recorded CV statistics reproduce exactly. All corrected methods
share the same pre-frozen folds: 112 ads (71 promotional, 41 preventive), 71 known
connected groups, seeds 0-4, five folds per seed. Both classes appear in every fold,
with zero overlap of known connected groups. Settings and exclusions were not tuned
after corrected results. Full methods, per-class scores and confusions are in
`RESULTS.md` and `runs/corrected_v1/fold_metrics.json`; CSVs are under `tables/`.

Original Round 4 remains 12/14 for fusion. The later 11/11 omits three languages
after observing errors and must never be substituted for the original result.
The historical 15-ad test is 15/15 for fusion, but is small and no longer untouched.

## Evidence-backed conclusion suitable for a draft

“Using the retained 112-ad collection and fixed cached representations, TF-IDF–CLIP
late fusion achieved mean macro-F1 0.9735 (fold SD 0.0362) under five repetitions of
five-fold cross-validation with connected brand, campaign and recorded-duplicate
groups. E5–CLIP achieved 0.9900 (SD 0.0199). Product-only and source-only diagnostics
achieved 0.8191 and 0.8622, indicating substantial dataset separability from metadata.
These findings describe internal performance on AI-assisted reference labels;
independent human annotation and a genuinely unseen group-disjoint test set remain
necessary before claims of generalization.”

Do not claim statistical superiority: folds and repetitions share observations.
Do not infer that grouping repairs caused improvement: both grouping and fold balance
changed. E5–CLIP decreased slightly, and this result is retained. Metadata diagnostics
identify available shortcuts, not proof that a specific encoder used them.

## Limitations and future work

1. AI-assisted labels and automatic text can create label/text circularity. Team review
   is reported in project records; independent human ground truth is not established.
   Complete the prepared blind video annotation and pre-adjudication agreement first.
2. Small, uneven data and missing class/product combinations restrict conclusions.
   Preventive non-institutional ads remain harder: main-model repeated OOF accuracy
   is 0.8462 on 13 ads. The 65 repeated predictions are not 65 independent cases.
3. Brand/campaign links are metadata-based. Raw videos were absent during corrected evaluation. They are now restored with
   decoded-media checks and candidate duplicate reports; human near-duplicate and
   campaign clearance remains pending. Review actual clips and document aliases.
4. Retained data inherit post-result language exclusions and collection/source/style
   biases. Freeze a diverse fresh holdout before predictions; do not tune on it.
5. Probabilities are not calibrated confidence. No deployment, legal, cross-country,
   cross-time or broad multilingual validity has been demonstrated.
6. CNN numbers in the paper (approximately 0.75/0.76) lack recoverable project code,
   predictions, checkpoints and evaluation evidence. The filename search across all
   fetched Git history found no CNN/ResNet/EfficientNet artifacts. Literature mentions
   are not project experiments. Remove the comparison or label it unsupported until
   its actual evidence is supplied; do not manufacture a replacement run.
7. The cited reference [3] manuscript/claim verification remains a team/mentor task.
   Verify the actual source and relevance before paper submission.

Priority is stronger labels, duplicate review and a genuinely unseen test, not adding
more models. No fresh-video or human-agreement performance is reported here.

## Restored-video demonstration update

All 112 required originals (131 total supplied files) are restored and three existing
blind packets now contain real videos. The separate CPU video runtime uses the exact
CLIP revision, with real image-only/fused smoke checks and a successful browser upload.
This does not add independent accuracy evidence: the live saved classifier was trained
on all 112 ads. Different live frame sampling explains observed differences from cached
embeddings. No historical results, labels, models, thresholds or folds were changed.
See `media_restore_v1/live_comparison.csv` and `DEMO_GUIDE.md`.
