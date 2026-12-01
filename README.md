# Promotional or Preventive? Indian Alcohol, Tobacco and Pan Masala Video Ads

A research dataset of Indian video advertisements and a set of baseline classifiers that predict whether an ad is **promotional** (makes the product or brand attractive) or **preventive** (warns against use). Surrogate advertising, where a brand name is used to push another product, is included as a hard case.

## Dataset

| | Count |
|---|---|
| Videos collected | 134 |
| Usable | 113 |
| Used for the binary task | 112 (71 promotional, 41 preventive) |
| Unclear or mixed | 1 |

Products (usable ads): tobacco 44, alcohol 37, pan masala 29, elaichi 3. Languages are mainly Hindi and English, with a few Tamil, Bengali and Marathi ads.

For each ad the repository holds the source link, labels, speech transcript, on-screen text and sampled frames. Video files are not distributed. See [the datasheet](ad_dataset/dataset_datasheet.md) and [the labeling guide](ad_dataset/labeling_guide.md).

## Method

- **Text:** TF-IDF (word and character n-grams) or frozen multilingual E5 embeddings, from speech and on-screen text.
- **Image:** frozen CLIP ViT-L/14 embeddings of sampled frames.
- **Classifier:** logistic regression for each branch; fusion averages the two probabilities.
- **Evaluation:** 5x5 grouped cross-validation, grouped by campaign or brand.

## Results

Cross-validation on 112 ads:

| Model | Macro-F1 (mean +/- SD) |
|---|---|
| Majority class | 0.38 +/- 0.04 |
| Speech transcript only | 0.75 +/- 0.09 |
| On-screen text only | 0.90 +/- 0.08 |
| TF-IDF text | 0.92 +/- 0.08 |
| CLIP image | 0.91 +/- 0.07 |
| TF-IDF text + CLIP image | 0.96 +/- 0.07 |
| E5 text | 0.94 +/- 0.06 |
| E5 text + CLIP image | 0.99 +/- 0.02 |

- **Fixed test set (15 ads):** TF-IDF + CLIP is correct on 15. This is too few to be a main result.
- **Later ads (Round 4), model trained before they were added:** correct on 12 of 14. After three Tamil and Telugu ads were excluded, a decision made after seeing these results, it is correct on 11 of 11.
- **Weakest case:** preventive ads that are not in an official NGO or government style (13 ads, accuracy 0.77 for TF-IDF + CLIP).

Full tables are in [baselines/README.md](baselines/README.md).

## Limitations

- Small dataset; no preventive pan masala ads were found.
- No independent human-human agreement score.
- Labels were set partly from the same text the text models read.
- Preventive and promotional ads usually differ in visual style, so high scores may partly reflect style rather than message.
- Speech, on-screen text and several metadata fields are automatic and not fully verified.
- "Surrogate" is a content-based research label, not a legal finding.

## Use of AI tools

AI tools were used in this project:

- **Labeling:** AI produced draft and reference labels. The annotator labels for the original ads were AI-assisted, and five disagreements were adjudicated by an AI model with the project owner's approval. The Round 4 labels are AI labels. Two team members watched the videos and approved the labels; this was a review, not independent labeling.
- **Data processing:** speech was transcribed by an automatic speech recognition service, and on-screen text and several metadata fields were produced by an AI vision-language model.
- **Development:** code and documentation were written with AI assistance.

## Running the project

Requires Python 3.10 or later. Run commands from the repository root.

```
pip install -r requirements.txt
python baselines/web_demo.py          # web demo at http://127.0.0.1:8765
python baselines/demo.py --test-set   # predictions for the 15 test ads
```

To reproduce the results:

```
python baselines/extract_clip_features.py
python baselines/extract_text_embeddings.py
python baselines/text_baseline.py
python baselines/image_fusion_baseline.py
python baselines/final_model.py
python baselines/hard_subsets.py
python baselines/text_embedding_comparison.py
python baselines/build_demo_data.py
```

The first two steps download the pretrained models. Features are already included, so they can be skipped.

## Repository layout

| Path | Contents |
|---|---|
| `ad_dataset/annotations/` | Ads, labels, speech, on-screen text, frame and evidence tables |
| `ad_dataset/audio/`, `ad_dataset/frames/` | Extracted audio and sampled frames |
| `ad_dataset/round4/` | Round 4 ads as first collected |
| `ad_dataset/candidates/` | Candidate videos considered |
| `ad_dataset/tools/` | Annotation sheet, label merging and split tools |
| `baselines/` | Models, features, results and web demo |
| `scripts/` | Data collection and processing pipeline |
| `research_notes/` | Background research |

## Future work

1. Independent labeling of a 30-ad sample (`ad_dataset/annotation_sheet_human1.html`) to measure agreement.
2. Verification of metadata and correction of automatic text.
3. Experiments that separate message from visual style.
4. More ads, especially preventive alcohol and pan masala.
5. A public release of labels and links with a license.

## Working rules

- Never use label, annotator or search-target columns as model input.
- Keep the train, validation and test splits frozen; do not re-run `make_splits.py` or `step3_assemble.py` on the existing data.
- Do not commit videos or secrets. Edit CSV files with Python or a text editor, not Excel.
