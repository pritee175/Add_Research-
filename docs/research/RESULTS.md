# Verified research results

Historical reproduction: `runs/historical_v2`. Corrected protocol: `runs/corrected_v1`. All 33 saved historical CV statistics match exactly; original fixed-test metrics/confusions also match.

112 retained ads; 71 promotional, 41 preventive. Corrected evaluation: 71 connected groups, 5 repetitions x 5 folds, seeds 0-4. Both classes in every fold. No known connected-group overlap. No tuned settings or altered labels.

| Method | Historical macro-F1 | Corrected macro-F1 ± SD | Corrected accuracy |
|---|---:|---:|---:|
| tfidf | 0.9225 | 0.9487 ± 0.0478 | 95.49% |
| speech | 0.7496 | 0.7681 ± 0.0841 | 78.57% |
| screen | 0.8951 | 0.9037 ± 0.0725 | 91.23% |
| screen_no_cues | 0.8460 | 0.8643 ± 0.0667 | 87.11% |
| clip | 0.9146 | 0.9216 ± 0.0709 | 92.70% |
| embed | 0.9410 | 0.9600 ± 0.0354 | 96.43% |
| tfidf+clip | 0.9580 | 0.9735 ± 0.0362 | 97.66% |
| embed+clip | 0.9932 | 0.9900 ± 0.0199 | 99.10% |
| tfidf+embed | 0.9536 | 0.9616 ± 0.0367 | 96.59% |
| tfidf+embed+clip | 0.9702 | 0.9836 ± 0.0318 | 98.55% |
| majority | 0.3787 | 0.3880 ± 0.0053 | 63.40% |
| product_only | not recorded | 0.8191 ± 0.0963 | 83.00% |
| source_only | not recorded | 0.8622 ± 0.0490 | 88.41% |

SD describes fold variation, not a confidence interval. Historical and corrected protocols have different folds; their difference is not a paired estimate of leakage impact. Most scores rise after balancing folds, while E5+CLIP decreases slightly. Do not attribute either change solely to one correction.

Product/source diagnostics show the dataset is strongly separable using metadata alone. These fields are absent from the main classifiers; the diagnostics establish available shortcuts, not proof of which cues an encoder used.

## Corrected hard subset

| Method | Ads | Repeated OOF accuracy |
|---|---:|---:|
| tfidf | 13 | 0.7385 |
| clip | 13 | 0.8462 |
| tfidf+clip | 13 | 0.8462 |
| embed+clip | 13 | 0.9538 |

## Confusions and class metrics

Rows = true preventive/promotional; columns = predicted preventive/promotional. Counts below pool 560 repeated predictions from 112 ads and are NOT 560 independent cases. Complete per-fold class metrics are in `runs/corrected_v1/fold_metrics.json`.

- tfidf: [[182, 23], [2, 353]]
- clip: [[186, 19], [22, 333]]
- embed: [[186, 19], [1, 354]]
- tfidf+clip: [[192, 13], [0, 355]]
- embed+clip: [[200, 5], [0, 355]]
- product_only: [[165, 40], [55, 300]]
- source_only: [[140, 65], [0, 355]]

## Preserved external checks

- Existing frozen train+validation model: fusion and image 15/15, text 14/15. Historical small test; not a newly untouched holdout.
- Original Round 4: fused 12/14, text 10/14, image 10/14. Filtering original recorded predictions after post-result language exclusions yields 11/11, 9/11, 9/11. No Round 4 result was rerun or overwritten.
- CNN comparisons: unsupported in the available repository/history; do not present 0.75/0.76 as verified results.
- Human agreement: pending. Independent labels and fresh frozen holdout remain required.
- Known metadata groups only: absent raw videos prevent complete content/campaign deduplication. Prior post-result exclusions, AI-assisted labels, source/style/product confounding and small subgroup sizes still limit interpretation.
