# Model results summary

Author: Pooja Rani Mina. Date: 30 December 2026.
Two sections, mouse and human, kept separate, no mixing. 90% train / 10% test-validation.

**Headline:** Human **85.7%** held-out test accuracy (repeated 86.6% ± 3.5%).
Mouse **70.4%** leave-one-out (n=27), **48.1% leave-one-paper-out — prototype only,
does not yet generalise to a new lab. Do not claim 85–90% mouse accuracy.**

---

# Colonoscopy model v2 — CNN features + augmentation + outlier removal (no new data)

Date: 30 Dec 2026. Separate tool, not ColitisLab. **Human and mouse kept separate, no mixing.**
Same data as v1: 697 human LIMUC images, 27 mouse literature panels. Same 90/10 stratified
split, seed 42, same test sets as v1. Binary task: 0 = normal/mild, 1 = moderate–severe
(human Mayo 2–3; mouse weak group label). All variants reported — no cherry-picking.

## Bottom line

- **Human: big improvement without more data.** 72.9% (v1 color) → **85.7%** test accuracy,
  AUC 0.787 → **0.938** (CNN + augmentation + gentle outlier removal + TTA).
  Repeated 90/10 splits (5 seeds): **86.6% ± 3.5%**, AUC 0.928, vs color 69.1% ± 4.5%.
  Mayo 0–3 accuracy: 41.4% → **62.9%** CNN (64.3% with aug/outlier/TTA), within-one-grade ~95%.
- **Mouse: CNN did NOT beat the simple color model.** Leave-one-out (n=27): color **70.4%**,
  best CNN (aug+TTA) 63.0%, color+CNN ensemble 66.7% (best AUC 0.783 vs color 0.767),
  nested-tuned CNN 63.0%. Mouse test n=3 is meaningless (1 image = 33 points); do not quote it.
- **Mouse leave-one-paper-out is poor for every model** (color 48.1%, CNN 37.0%, ensemble 33.3%):
  the mouse model does not yet generalise to a new paper/lab/camera. Same-paper panels inflate
  leave-one-out. This, not the headline LOO number, is the real mouse limitation.
- **Outlier removal: gentle helps human slightly, aggressive hurts both, any removal hurts mouse.**
  See below. Outliers were removed from **train only**; test/held-out images were never removed,
  and results with and without removal are both reported.

## Method

- Pretrained CNN features (frozen, ImageNet): MobileNetV2 (1280-d) + ResNet50 (2048-d) via
  ONNX Runtime (no torch in environment; ONNX models from the ONNX Model Zoo, penultimate
  feature layer exposed as output). Center-crop 70% (same as v1), 224×224, ImageNet normalisation.
- Classifier: StandardScaler → PCA (human 100, mouse 15) → logistic regression, class-balanced.
- Augmentation (train only, 8 views/image): original, h-flip, v-flip, rot90/180/270, 80% crop,
  brightness/contrast. Human train 627 → 5,016 views; mouse train 24 → 192 views.
- TTA: mean predicted probability over the 8 views of a test image.
- Outlier removal, two definitions, both train-only:
  - *Aggressive*: IsolationForest (5% contamination, on PCA features) **OR** confident label
    disagreement (cross-validated probability of the true label < 0.15).
  - *Gentle*: IsolationForest 5% only.
- Mouse nested LOO tuning: outer leave-one-out; inner LOO on the other 26 chose among
  feature-set {both, MobileNet} × PCA {3,5,10} × C {0.01,0.1,1} (aug+TTA). Held-out untouched.
- Ensemble: mean of color-model and CNN aug+TTA probabilities.
- Video: no videos in this dataset, so frame methods could not be tested. For video input the
  analogue is frame sampling + quality filter + median/mean probability over frames (like TTA),
  and splitting train/test **by video/mouse**, never by frame (frames from one video are correlated).

## Results — human (test n=70, majority baseline 57.1%)

| Variant | Train rows | Accuracy | AUC |
|---|---|---|---|
| v1 color baseline | 627 | 72.9% | 0.787 |
| Color only (sklearn, check) | 627 | 74.3% | 0.785 |
| CNN | 627 | 82.9% | 0.893 |
| CNN + aug | 627 (5,016 views) | 84.3% | 0.940 |
| CNN + aug + TTA | 627 | 84.3% | 0.937 |
| **CNN + aug + gentle outlier + TTA** | 595 | **85.7%** | 0.938 |
| CNN + aggressive outlier | 560 | 77.1% | 0.892 |
| CNN + aug + aggressive outlier | 560 | 81.4% | 0.933 |
| CNN + aug + aggressive outlier + TTA | 560 | 81.4% | 0.936 |
| Ensemble color+CNN aug+TTA | 627 | 80.0% | 0.907 |

Repeated 90/10, seeds 1–5 (mean ± sd): final pipeline **86.6% ± 3.5%** (AUC 0.928),
CNN+aug+TTA 85.7% ± 4.4% (AUC 0.928), color 69.1% ± 4.5% (AUC 0.735).
So the human gain is stable across splits, not one lucky split. Gentle outlier removal adds
~+0.9 points on average; aggressive removal clearly hurts (removes hard-but-valid borderline
Mayo 1/2 images the model needs to learn from).

Human Mayo 0–3 (test n=70, baseline 28.6%): v1 41.4% → CNN 62.9%, CNN+aug+aggressive-outlier+TTA
64.3%; within-one-grade 95.7% / 94.3%.

## Results — mouse (test n=3 not interpretable; leave-one-out n=27, baseline 55.6%)

| Variant | Test n=3 | LOO accuracy | LOO AUC |
|---|---|---|---|
| v1 color baseline | 66.7% | **70.4%** | 0.767 |
| CNN | 66.7% | 44.4% | 0.494 |
| CNN + aug | 66.7% | 55.6% | 0.578 |
| CNN + aug + TTA | 66.7% | 63.0% | 0.694 |
| CNN + aggressive outlier | 66.7% | 51.9% | 0.544 |
| CNN + aug + aggressive outlier (+TTA) | 66.7% | 48.1% (51.9%) | 0.550 (0.583) |
| CNN + aug + gentle outlier + TTA | 66.7% | 51.9% | 0.644 |
| Ensemble color+CNN aug+TTA | 100% (n=3!) | 66.7% | **0.783** |
| Nested-LOO tuned CNN | — | 63.0% | 0.606 |

Augmentation (+11 points LOO) and TTA (+7) help mouse a lot relative to raw CNN, but not enough
to beat color features (redness/bleeding signal is direct; 3,328 CNN dims vs 24 train panels
overfits, ImageNet features are off-domain, panels contain figure labels/arrows, and labels mix
inflammation with tumor burden). Nested tuning chose mostly MobileNet+PCA3+C=0.01 (strong
regularisation); inner-LOO estimates (~73%) were optimistic vs outer 63% — tuning on n=27 overfits.

**Leave-one-paper-out (6 papers, n=27): color 48.1% / AUC 0.611, CNN aug+TTA 37.0% / 0.294,
ensemble 33.3% / 0.417.** No variant generalises to an unseen paper. Per-paper detail in
`results_v2.json`. Do not claim 85–90% mouse accuracy from this data.

## Outliers removed (train only; test never touched)

Aggressive definition removed **67/627 human (10.7%)** — IsolationForest 32, confident-disagreement
39 (4 both); by label 37 negative / 30 positive (Mayo 0:17, 1:20, 2:23, 3:7) — and **9/24 mouse
(37.5%)**. That is far too much for mouse: the "confident disagreement" rule mostly flags panels
the weak CNN already gets wrong, i.e. hard valid examples, and removing them hurt every metric.
Gentle (IsolationForest only) removed **32/627 human** and **2/24 mouse**.

Mouse aggressive outliers (file, label, score, reason):
- mouse_010.jpg, 0, Il10rb+/- score~0, CV true-label prob 0.022
- mouse_013.jpg, 0, AOM/DSS Gfap-tk tumor low, CV prob 0.074
- mouse_005.jpg, 0, ABX WT DSS score~3, CV prob 0.000
- mouse_022.jpg, 0, Untreated row3, CV prob 0.000
- mouse_020.jpg, 1, WT-DSS row2, IsolationForest −0.004 *(also gentle)*
- mouse_017.jpg, 1, WT-DSS row1, IsolationForest −0.002 *(also gentle)*
- mouse_018.jpg, 1, SPARC KO-DSS row1, CV prob 0.027
- mouse_009.jpg, 1, Cx3cr1 dCommd10 DSS score~8, CV prob 0.007
- mouse_004.jpg, 1, Day8 MEICS~8, CV prob 0.010

Full human outlier lists with per-image reasons/scores: `results_v2.json`
(`human.outliers_removed` aggressive 67; `v2b_extra.human.gentle_outliers_removed` 32).
Gentle human files: limuc_mayo0_029, _066, _010, _064, _089, _103, _062, _092, _041, _134, _028,
_174, _003, _015 (Mayo 0); limuc_mayo1_091, _191, _035, _108 (Mayo 1);
limuc_mayo2_046, _114, _030, _059, _057, _082, _170 (Mayo 2);
limuc_mayo3_014, _054, _063, _069, _100, _030, _034 (Mayo 3). All `.jpg` in `data/human_limuc/`.

## Recommendation for the tool

- **Human section:** CNN + aug + gentle outlier removal + TTA. ~86% binary, ~63% exact Mayo,
  ~95% within one grade. Show confidence; user confirms.
- **Mouse section:** keep color model (best LOO accuracy) or color+CNN ensemble (best AUC);
  do **not** use CNN alone, do **not** remove outliers. Label clearly as prototype:
  same-paper LOO ~70%, new-paper ~48%. Accuracy claim of 85–90% is not supported for mouse.
- Next efficacy steps without new data: end-to-end fine-tuning (needs torch; human and mouse
  separately), tighter panel cropping to remove figure text/arrows, ordinal (Mayo) regression,
  threshold/calibration chosen by train CV, video frame aggregation. The binding constraint
  remains mouse data: 200–500 scored mouse videos/images from the user's own lab, split by
  mouse/paper, is what would move mouse accuracy — no modelling trick substitutes for it.

## Files / rerun

- `results_v2.json` — all metrics, confusion matrices, outlier lists, chosen nested configs,
  repeated-split and leave-one-paper-out results.
- `train_v2.py` (CNN/aug/outlier/TTA + Mayo-4), `train_v2b.py` (gentle outlier, ensemble,
  nested tuning), `train_v2c_checks.py` (repeated splits, leave-one-paper-out).
- Needs: numpy, pillow, scikit-learn, onnxruntime. CNN weights not in zip (large): download
  MobileNetV2 `mobilenetv2-12.onnx` and ResNet50 `resnet50-v2-7.onnx` from
  https://github.com/onnx/models (validated/vision/classification), expose penultimate layer
  (`472` / `resnetv24_flatten0_reshape0`) as an extra graph output, save as
  `models/mobilenetv2_feat.onnx` / `models/resnet50_feat.onnx`. Feature cache
  (`features_v2_cache.npz`, 5,792 views) is regenerated automatically if absent.


---

# Mouse Colonoscopy Scoring Tool — prototype dataset + three test models
Date: 30 Dec 2026. Separate tool, not ColitisLab.

## What was built
Three models compared, as requested:
1. **Human only**
2. **Mouse only**
3. **Mixed human + mouse** (mouse samples upweighted ×20 so 24 mouse panels are not drowned by 627 human images)

Split: **90% train / 10% test-validation**, stratified by label, seed 42. Same held-out mouse test set (n=3) and human test set (n=70) used for all three models.
Because mouse test n=3 is too small to judge, mouse **leave-one-out cross-validation (n=27)** is also reported. That is the fairer mouse number.

## Common task (so human and mouse can be compared)
Binary: **0 = normal/mild, 1 = moderate–severe**
- Human: Mayo 0–1 = 0, Mayo 2–3 = 1
- Mouse: weak label from paper group/day/score — MEICS/endoscopy score >~5, DSS WT/KO severe panels, or high tumor burden = 1; control/day-0/low score/low tumor = 0. See `manifest.csv` score_label per image. This is **not** Kodani subscore prediction yet.

## Data actually used (openly licensed only)
- **Human: 697 images** — LIMUC (Zenodo 5827695, **CC BY 4.0**), `test_set.zip` only (286.8 MB, MD5 bdd42cff6307ce5d2ebcc3faf31c2d2a verified), not the full 3.8 GB. Subset: up to 200 per Mayo class (Mayo 0:200, 1:200, 2:177, 3:120; test_set contains 1,686 images total), resized to ≤160 px JPG. Binary positive (Mayo 2–3): 297.
- **Mouse: 27 panels** cropped from CC BY figures only:
  - Mielke et al. 2015, PMC5803490, Fig 2C, CC BY 4.0 — 4 panels (Day 0/3/5/8, MEICS ~0/0.7/2/8)
  - TLR4/Akkermansia, Microbiome 2022, PMC9235089, Fig 1k, CC BY 4.0 — 2 panels (score ~3)
  - COMMD10, Front Immunol 2018, PMC6246736, Fig 5A, CC BY — 3 panels (score ~7/10/8)
  - Redhu et al., eLife 2017, PMC5531923, Fig 1-figsupp1A, CC BY — 2 panels (score ~0 / ~6)
  - Enteric glia, Front Oncol 2020, PMC7691584, Fig 1, CC BY — 4 panels (AOM/DSS tumor high/low)
  - Ng et al., PLoS ONE 2013, PMC3804578, Fig 2, CC BY — 12 panels (Untreated / WT-DSS / SPARC KO-DSS)
  - Binary positive: 15, negative: 12.
- Excluded: JoVE/Gut/Oxford copyrighted, CC BY-NC and CC BY-NC-ND papers (e.g. S1PR1 PMC11842847 is CC BY-NC-ND — not cropped). No bulk copyrighted download.
- `manifest.csv`: file, source, species, label_binary, score_label, license for all 724 images.

## Method
Simple baseline, no deep learning (no torch/sklearn in environment): center-crop 70% (removes most figure labels), 64×64, color/texture features (RGB mean/std, redness, color histograms, gradient, dark/bright fraction, quadrant means; near-black borders masked), logistic regression in numpy, class-balanced. Code: `train_models.py`. Raw numbers: `results.json`.

## Results (held-out test, 90/10)
| Model | Train n | Human test (n=70) acc / AUC | Mouse test (n=3) acc | Mouse leave-one-out (n=27) acc / AUC |
|---|---|---|---|---|
| 1 Human only | 627 | **72.9% / 0.79** | 33.3% (1/3) | 63.0% / 0.71 on all 27 mouse (never trained on mouse, so this is external) |
| 2 Mouse only | 24 | 42.9% / 0.43 | 66.7% (2/3) | **70.4% / 0.77** |
| 3 Mixed human+mouse | 651 | 65.7% / 0.69 | 33.3% (1/3) | 51.9% / 0.70 |

Majority-class baselines: human test 57.1%, mouse 55.6%.
Secondary: human-only 4-class Mayo accuracy 41.4% (test n=70, baseline 28.6%).

## Honest interpretation
- Human-only learns human severity reasonably for a color baseline (72.9%) and transfers partly to mouse (63.0% on all mouse panels, AUC 0.71).
- Mouse-only leave-one-out 70.4% is the best mouse number, but n=27 weak-label panels from 6 papers — panels from same figure/paper are correlated, labels are group-level, some panels contain arrows/labels. **Not reliable accuracy.**
- Mixed model did **worse** on mouse leave-one-out (51.9%) and human test (65.7%) with this simple feature model and ×20 mouse weight. Mixing as-is does not help yet; proper transfer learning (pretrain human → fine-tune mouse with a CNN) is different from mixing in one logistic model.
- Mouse test n=3 (90/10 of 27) cannot distinguish models — 1 image = 33 points. Do not quote it alone.
- This predicts coarse normal/mild vs moderate–severe only. No transparency/bleeding/focal-lesion/perianal subscores, no tumor count, no Kodani total/decimal identifier yet.

## Next steps
1. More mouse data is the bottleneck: user's own scored mouse videos/images (target 200–500), plus systematic CC BY figure mining (~100–300 panels estimated in search report).
2. CNN transfer learning: pretrain on full LIMUC/HyperKvasir, fine-tune on mouse, split by paper/mouse (not random panel).
3. Then multi-task subscores (transparency, bleeding, focal lesions, tumor) with user confirmation in the tool; perianal score user-entered/separate photo.
4. Video: frame sampling + quality filter + median aggregation.

## Files
- `manifest.csv` — 724 rows with source/license
- `data/human_limuc/` — 697 JPG, `data/mouse_panels/` — 27 JPG
- `train_models.py` — rerun: `python3 train_models.py`
- `results.json` — full metrics incl. confusion matrices
