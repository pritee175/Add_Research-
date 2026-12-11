# Promotional or Preventive? A Multimodal Study of Addiction-Related Video Advertisements in India

**Final internship manuscript for mentor review, 8 December 2026. IEEE-style presentation; author/affiliation and venue approval remain pending. No independent validation is claimed.**

Pritee Karpe, Tanvi Mulik, Ankita Lomte; Rashmi Apte (project guide, authorship role to be confirmed). Author names are retained from the supplied manuscript. Affiliations, corresponding-author details, contribution statements and final author order require author confirmation. No IEEE venue or official venue template has been selected.

## Abstract

Addiction-related advertisements may promote a product or discourage its use even when they show similar objects. We examine this distinction at the video level using a convenience collection of 112 Indian advertisements with AI-assisted reference labels subsequently reported as manually verified by the project team: 71 promotional and 41 preventive. Frozen visual and multilingual text representations are combined with logistic regression and probability averaging. We preserve the original evaluation and report a separate corrected evaluation using 71 connected groups and five repetitions of five-fold cross-validation. Under the corrected protocol, TF-IDF text, CLIP images and their equal-weight fusion achieve mean macro-F1 scores of 0.9487, 0.9216 and 0.9735, respectively. A multilingual E5 plus CLIP comparison achieves 0.9900. Product-only and source-only diagnostics achieve 0.8191 and 0.8622, indicating substantial dataset confounding. These results measure consistency with existing labels within this collection; they do not establish independent generalization, causal understanding of persuasion or suitability for regulatory decisions. We document grouping corrections, post-result exclusions, automatic text provenance and a historical/live frame-sampling mismatch. Individual independent annotation records are unavailable. Independent unseen-video evaluation and integrated automatic speech/screen-text extraction remain future work.

**Index Terms:** multimodal classification, video advertisements, promotional intent, preventive messages, dataset bias, grouped evaluation, Indian advertising.

## I. Introduction

The presence of tobacco or alcohol in a video does not uniquely determine its message. A cessation advertisement may show consumption to explain its consequences, whereas a brand-building advertisement may avoid displaying the associated product. Identifying promotional versus preventive purpose therefore requires a different target from detecting a substance or logo.

This study asks whether text and sampled images can reproduce purpose labels for a small collection of Indian advertisements. The unit of prediction is an advertisement, not an individual frame. The task is deliberately limited to a binary operational label; it is neither a determination of legal compliance nor a measurement of viewer persuasion. Ambiguous or mixed-purpose material should not be forced into either category merely to simplify evaluation.

Small datasets can produce high measured performance when product, source, style and reference labels share recognizable cues. Our emphasis is consequently on traceable evaluation and the limits of the evidence. We distinguish previously reported results from a corrected grouped evaluation and from a prospective independent evaluation that has not yet been completed.

## II. Related Work

Bonela et al. [1] studied zero-shot CLIP for alcohol-image recognition and found performance comparable to a task-specific network on two of three tasks, with weaker fine-grained beverage discrimination. Lakatos et al. [2] studied multimodal smoking detection under limited labeled data. These presence-oriented tasks differ from advertisement-level purpose classification. Their reported performance cannot be directly compared with ours because the datasets, targets and evaluation units differ.

Purpose and persuasion have also been studied more broadly. Elmitwalli et al. [3] investigated tobacco-related sentiment and intent in tweets. Hussain et al. [4] introduced image and video advertisement datasets with annotations concerning topics, sentiments, requested actions and supporting reasons. Thus, advertisement understanding and intent recognition are established research areas. The present study addresses a narrower combination of geography, product context and binary purpose labels.

CLIP [5] supplies the frozen visual representation. Multilingual E5 [6] supplies an alternative frozen text representation. We train supervised classification heads on these features; this is not zero-shot classification and does not introduce a new pretrained architecture. The literature search was targeted rather than systematic, so no first-ever or state-of-the-art claim is made.

## III. Research Gap and Contributions

The practical gap addressed here is a documented small-data baseline for distinguishing promotional and preventive messages in Indian addiction-related video advertisements. The contributions are: (i) a provenance-bearing collection with explicit reference-label limitations; (ii) reproducible text, image and fusion comparisons under preserved historical and corrected known-group-disjoint protocols; and (iii) diagnostics exposing product/source shortcuts and deployment preprocessing differences.

An earlier project stage reportedly used frame-level CNN experiments. The supplied documents also assert pooled ResNet-50 and EfficientNet-B0 comparisons, but corresponding features, splits, logs and predictions are unavailable. We therefore report no CNN numbers or superiority claim. Frame-level and video-level studies would require controlled ad-level splits and compatible aggregation before a meaningful comparison.

## IV. Dataset and Annotation Methodology

### A. Collection and scope

The register contains 134 candidate entries collected in staged searches during late 2026. Existing records identify 113 usable items, including one unclear/mixed item; 112 binary-labeled items form the analyzed set. The register records source URLs, brands, campaigns, product categories and exclusion reasons. The collection is a convenience sample and does not represent the prevalence or full diversity of Indian advertising.

The retained set contains 71 promotional and 41 preventive ads. A separate media-restoration milestone recovered all 112 required originals and 131 MP4 files in total, including material outside the retained subset. Restoring a file does not reverse its historical exclusion. Three Tamil/Telugu items in the later collection were excluded after model results were seen; the original 14-item evaluation is retained and reported separately.

**Table I. Product distribution of the 112 retained advertisements.**

| Product | Promotional | Preventive | Total |
|---|---:|---:|---:|
| Tobacco | 11 | 33 | 44 |
| Alcohol | 28 | 8 | 36 |
| Pan masala | 29 | 0 | 29 |
| Elaichi | 3 | 0 | 3 |
| Total | 71 | 41 | 112 |

Language metadata lists Hindi 52, English 42, Hindi-English 10, Tamil 2, Bengali 1, Marathi 1 and unknown 4. Government and NGO sources account for 28 ads, all preventive. Brand sources contain 18 promotional and 3 preventive ads; the remaining source category contains 53 promotional and 10 preventive ads. These relationships are central limitations, not merely descriptive background.

### B. Label definitions and provenance

A promotional label denotes a dominant message that builds product/brand appeal, encourages consumption or normalizes use. A preventive label denotes a dominant message that warns of harm, discourages use or supports quitting. A small disclaimer alone does not determine the label. The surrogate tag records a research interpretation of brand association and is not a legal finding.

The reference labels originated through AI-assisted annotation. The team explicitly reported manually verifying all 112 labels and confirming them without corrections. This is documented as a team-reported verification, not independently blinded human ground truth. The available record does not provide individual reviewer responses, actual verification dates, reviewer identities or a documented independence procedure. Label decisions partly draw on transcripts and screen text also available to the text classifiers, creating possible circularity. No inter-annotator agreement score is available from a genuine independent labeling exercise.

**Verification record and agreement:** the contemporaneous project record preserves the team statement and records zero reported label changes. Separate independent response exports were not supplied; available blank templates and a software smoke-test export are not annotation evidence. Consequently no Cohen/Fleiss kappa, inter-rater reliability, percentage agreement or unanimous reviewer count is reported. A future independent study should preserve original responses before adjudication. The existing neutral-ID packets are retained as preparation only.

### C. Derived representations

Historical speech extraction code specifies Sarvam saaras:v4. Screen text was assembled from VLM-read keyframes. The retained data include 320 speech segments covering 106 ads and 617 screen-text rows covering all 112 ads; these rows are marked automatic. Missing speech rows are not proof of recognition failure because some videos may contain little or no speech. Exact original cloud responses and VLM prompt/version evidence are not available in the local checkout, and no transcript-error rate has been measured.

The retained frame manifest contains 562 entries, approximately five per ad, including repeated end-frame instances preserved for historical equivalence. Label reasons, search targets and product/source metadata are not feature inputs to the main classifiers. Metadata are used only in separately identified diagnostics.

## V. Proposed Methodology

### A. Text branch

Speech segments and screen text are ordered by recorded start time, joined within each source, and concatenated using a fixed separator. The main text representation concatenates word unigram/bigram TF-IDF and character-within-word TF-IDF with lengths two through five. Both use sublinear term frequency and minimum document frequency two; character features are capped at 60,000. Vocabularies and inverse-document-frequency weights are fitted only on training folds.

The comparison representation uses frozen multilingual-e5-base at revision `d128750597153bb5987e10b1c3493a34e5a4502a`. It applies the recorded `query: ` prefix, mean token pooling and normalization. Text exceeding the 512-token input limit is chunked accounting for special/prefix tokens; normalized chunk vectors are combined with token-length weights and normalized again. Eight ads needed multiple chunks, with an observed maximum of three. The implementation does not impose a three-chunk truncation cap.

### B. Visual branch

Each historical sampled JPEG is encoded by the frozen CLIP ViT-L/14 image tower at revision `32bd64288804d66eefd0ccbe215aa642df71cc41`. Each 768-dimensional projected frame embedding is L2-normalized. For K frame vectors e_k, the ad representation is

`v = normalize((1/K) sum_k e_k)`.

This representation discards temporal order and contains no explicit acoustic features. Sparse frame aggregation should not be described as full-video temporal understanding.

### C. Classification and fusion

Each branch uses logistic regression with C=10, balanced class weights and maximum 2,000 iterations. No encoder is fine-tuned. The main multimodal model averages promotional-class probabilities:

`p_fused = (p_text + p_image) / 2`.

The prediction is promotional when p_fused is strictly greater than 0.5 and preventive otherwise. Settings are fixed in the available implementation; several feature combinations were compared, which still creates model-selection optimism. The main model remains TF-IDF+CLIP, while E5 combinations remain comparisons.

**Figure 1. Architecture.** Frozen image features and text features feed separate logistic regressions; their probabilities are averaged. Historical text is cached automatic extraction; live fusion requires manually supplied text. Metadata diagnostics are separate from this classifier.

## VI. Experimental Setup

### A. Preserved historical evaluation

The original repeated grouped evaluation uses five seeds and five folds per seed. Its group construction can split connected brand/campaign relations, and its scikit-learn 1.6.1 shuffled group assignment is affected by the documented permutation issue. These settings were retained only for historical reproduction. All 33 recorded historical summary statistics across 11 methods matched the completed reproduction. This review did not repeat those experiments.

### B. Corrected grouped evaluation

The corrected protocol uses the same 112 ads, reference labels, text and cached features. Connected groups combine documented brand aliases, campaign identity, repeated source-video IDs and recorded duplicate relations. There are 71 groups, ranging from one to six ads. Group-permutation handling is corrected before fold assignment. Seeds 0-4 produce 25 folds of 22-23 test ads; both classes are present and no known connected group appears in both training and testing.

Folds were frozen before corrected fitting. The fold-manifest SHA-256 is `6f7a29502484dc9f03b2a561ed94b84d96eaeea7048a84de2a770e1ab742e9f6`. The correction covers known relations, not all possible semantic duplicates. Five subsequently detected visual-similarity pairs await human review; the only pair whose two members are retained already belongs to one frozen group.

### C. Metrics and diagnostic baselines

We report mean macro-F1, descriptive population SD across 25 folds and mean accuracy, with individual predictions and class reports retained. The folds overlap in training data and every ad is tested five times; 25 folds and 560 predictions must not be treated as independent samples. No significance claim follows from fold SD or fold-win counts.

Product-only and source-only diagnostics use training-fold-fitted one-hot encoding and balanced logistic regression on the identical corrected folds. These variables are never included in the main classifier. Speech-only, screen-only and screen-text cue-removal ablations use the existing protocol. The original 15-item fixed test and 14-item later collection are historical checks, not a fresh prospective holdout.

## VII. Results and Analysis

**Table II. Historical versus corrected results. All values are macro-F1 except the final column. Corrected SD is descriptive.**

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

The main fusion has a higher corrected mean than either of its individual modalities. E5+CLIP has the highest observed corrected mean among the compared representations. These descriptive comparisons do not establish population-level superiority. Historical and corrected folds differ, so score changes cannot isolate the causal effect of removing leakage. All methods are shown to avoid selective reporting of the strongest result.

The metadata diagnostics and empty product/source cells demonstrate substantial confounding. Screen text is more predictive than speech within this dataset, and removing cue categories reduces its mean score. These observations are compatible with reliance on source/style or warning cues but do not establish which cues an individual encoder used.

On the 13 non-institutional preventive ads, corrected repeated-OOF accuracy is .7385 for TF-IDF, .8462 for CLIP, .8462 for main fusion and .9538 for E5+CLIP. These 65 repeated predictions represent 13 ads, not 65 independent observations. The subgroup is too small and selectively constructed to establish robust style generalization.

**Table III. Preserved historical checks; counts, not independent-validation claims.**

| Check | Text | Image | Main fusion |
|---|---:|---:|---:|
| Historical fixed test, model trained on 70+16 | 14/15 | 15/15 | 15/15 |
| Original later-collected Round4 | 10/14 | 10/14 | 12/14 |
| Post-result language-filtered Round4 | 9/11 | 9/11 | 11/11 |

The original 14-item result is the less selective Round4 figure. The filtered result must not replace it. Neither perfect result establishes perfect generalization, and binomial intervals would not remove selection or group-dependence limitations.

**Independent holdout results: not conducted (future work).** No agreement score, independently relabeled model evaluation or prospective 20-30-ad holdout result is available. Team verification did not change the labels, so the existing experimental results are preserved without retraining.

## VIII. Discussion

The study demonstrates that established frozen representations and simple classifiers can closely reproduce existing labels in this collection. The stronger fusion means are useful descriptive findings, but the product/source diagnostics limit any interpretation as understanding persuasive purpose. Independent labels and intentionally difficult, genuinely unseen ads are needed to distinguish label consistency from broader generalization.

The restored-video demonstration also exposes a deployment distinction. Historical embeddings use recorded manifest JPEGs/timestamps, while live inference samples raw RGB frames at 10%,30%,50%,70% and 90% of frame count. Existing tests on three selected originals yielded live/cache cosine similarities .9127,.9549 and .9919; encoding the same historical JPEGs yielded .999994-.999998. Thus the measured discrepancy primarily concerns sampled content, with smaller seek/JPEG differences. It does not justify changing model weights. Standardizing extraction would require a separately approved, versioned experiment.

The live demo performs actual image inference, with fusion only when text is supplied by the user. It does not automatically transcribe speech or read screen text. A prior browser request completed within an observed approximately 154-second interval on CPU; this is a single functional observation, not a controlled latency benchmark. Stored historical predictions remain a separately labeled offline fallback. Demonstrating an original training-set video is a functionality check, not an accuracy experiment.

## IX. Limitations and Ethical Considerations

The small convenience sample, class imbalance, narrow language coverage, missing product/class combinations and source/style confounding limit external validity. The team reports completed manual label verification, but reviewer independence is undocumented and derived text has not been independently validated. Post-result language exclusions and reuse of development data may inflate estimates. Connected grouping reduces known leakage but cannot certify absence of unrecognized campaign relations, re-edits or pretrained-model exposure. The original cloud/VLM provenance is incomplete, and historical/live sampling differs.

Publicly accessible videos remain third-party material. Public access does not itself grant redistribution rights. Internal review packets, any public examples and a future dataset release require institutional and rights review. No public media release is implied. Reviewers should be informed about potentially distressing health imagery and permitted to stop. Brand mentions and surrogate tags are research descriptors, not allegations of unlawful conduct. The prototype supports exploratory human review and should not decide regulatory violations or health interventions.

## X. Conclusion and Future Work

This work provides a reproducible exploratory comparison for promotional/preventive classification of Indian addiction-related video advertisements. Corrected known-group-disjoint evaluation yields main-fusion macro-F1 .9735, while metadata-only diagnostics expose substantial shortcuts. The evidence supports a transparent baseline, not independently validated intent understanding.

Future work includes independent blinded annotation with original reviewer records, human duplicate/campaign review, a common versioned preprocessing policy, automatic speech recognition and screen-text extraction with measured quality, and a frozen group-disjoint unseen-video evaluation. Larger multilingual and product/style-controlled studies are also needed. Acquisition and additional research execution have stopped for this internship handover. Unsupported CNN claims are excluded.

## Data, Code and Disclosure Status

Code and evidence currently reside on the local `codex/research-validation` branch based on commit `ddeff13312228ba917350f596d16c3f1352e695b`. Changes have not been pushed or merged. Cached results, frozen fold manifests and individual predictions are retained; media/private labels/model weights are not proposed as a public release. The local internship package includes implementation and evidence locators. It is for private mentor review; third-party media and model assets are not bundled for public redistribution.

Draft AI-use disclosure for author review: OpenAI Codex was used for repository verification, assistance with software corrections, evidence-table/figure generation code and drafting/revising this manuscript. The present draft has not yet received final human author verification. Authors must identify the actual systems/versions used for historical AI annotation and VLM screen-text extraction, specify affected sections and complete responsibility/approval statements. The reported team label verification does not establish final author verification of this manuscript. This draft requires disclosure beyond grammar editing under IEEE guidance.

## References

[1] A. A. Bonela, A. Nibali, Z. He, B. Riordan, D. Anderson-Luxford, and E. Kuntsche, "The promise of zero-shot learning for alcohol image detection: Comparison with a task-specific deep learning algorithm," *Scientific Reports*, vol. 13, art. 11891, 2023. doi: [10.1038/s41598-023-39169-4](https://www.nature.com/articles/s41598-023-39169-4).

[2] R. Lakatos, P. Pollner, A. Hajdu, and T. Joó, "A multimodal deep learning architecture for smoking detection with a small data approach," *Frontiers in Artificial Intelligence*, vol. 7, art. 1326050, 2024. doi: [10.3389/frai.2024.1326050](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1326050/full).

[3] S. Elmitwalli, J. Mehegan, A. Gallagher, and R. Alebshehy, "Enhancing sentiment and intent analysis in public health via fine-tuned Large Language Models on tobacco and e-cigarette-related tweets," *Frontiers in Big Data*, vol. 7, art. 1501154, 2024. doi: [10.3389/fdata.2024.1501154](https://www.frontiersin.org/journals/big-data/articles/10.3389/fdata.2024.1501154/full).

[4] Z. Hussain, M. Zhang, X. Zhang, K. Ye, C. Thomas, Z. Agha, N. Ong, and A. Kovashka, "Automatic Understanding of Image and Video Advertisements," in *Proc. IEEE CVPR*, 2017. [Original CVF paper](https://openaccess.thecvf.com/content_cvpr_2017/papers/Hussain_Automatic_Understanding_of_CVPR_2017_paper.pdf).

[5] A. Radford et al., "Learning Transferable Visual Models From Natural Language Supervision," in *Proc. 38th ICML*, PMLR 139, pp. 8748-8763, 2021. [Original proceedings](https://proceedings.mlr.press/v139/radford21a.html).

[6] L. Wang, N. Yang, X. Huang, L. Yang, R. Majumder, and F. Wei, "Multilingual E5 Text Embeddings: A Technical Report," arXiv: 2402.05672, 2024. [Author technical report](https://arxiv.org/abs/2402.05672).

Project evidence is indexed in the accompanying handover. Final author details, disclosure wording, institutional permissions and the chosen venue template require mentor review before submission.
