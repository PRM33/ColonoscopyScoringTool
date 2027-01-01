# Colonoscopy Scoring Tool

**Author: Pooja Rani Mina** ([ORCID 0000-0003-2471-4967](https://orcid.org/0000-0003-2471-4967))

Independent Researcher, formerly Vanderbilt University Medical Center

A scoring tool for colonoscopy images and videos with **two separate
sections — mouse and human**. A researcher feeds in raw colonoscopy
image/video data and the tool examines it against the previous dataset for
that section and returns a score with confidence, so scoring does not need
long hours of manual analysis. The researcher confirms or edits the score.

> **Status: prototype (v0.1.2, 1 January 2027).** Human model is ready for
> pilot evaluation. Mouse model is a proof of concept and is **not yet
> reliable on data from a new lab** — see accuracy below. This tool does not
> replace expert scoring.

This is a separate tool. It is not part of
[ColitisLab](https://github.com/PRM33/Colitislab).

## Links
- Repository: https://github.com/PRM33/ColonoscopyScoringTool
- Release v0.1.2: https://github.com/PRM33/ColonoscopyScoringTool/releases/tag/v0.1.2
- DOI: https://doi.org/10.5281/zenodo.25857329
-  Web page: https://prm33.github.io/ColonoscopyScoringTool/
- JOSS preparation: [`JOSS_READY.md`](JOSS_READY.md) (not submitted)

## Two sections, no mixing
Mouse and human data and models are kept completely separate. They are never
mixed in training or testing.

| Section | Dataset | Scoring | Held-out accuracy (90/10) |
|---|---|---|---|
| Human | 697 LIMUC images (CC BY 4.0 subset) | Mayo 0–3; binary normal/mild vs moderate–severe | **85.7%** binary (test n=70), AUC 0.938; repeated splits 86.6% ± 3.5%; exact Mayo 64.3%, ~95% within one grade |
| Mouse | 27 CC BY literature panels | Kodani-style: perianal, transparency, bleeding, focal lesions, decimal identifier, tumour map (subscores user-confirmed) | **70.4%** leave-one-out (n=27), AUC 0.767; **48.1% leave-one-paper-out** — prototype only |

Full numbers, methods, outlier handling, and limitations:
[`docs/MODEL_RESULTS.md`](docs/MODEL_RESULTS.md).

## How it works
1. Choose the Mouse or Human section.
2. Upload raw colonoscopy image(s) or video (videos are frame-sampled).
3. The tool returns predicted category/score and confidence, with nearest
   reference panels from that section's dataset.
4. Edit ID/group/day, confirm or correct the score in the results table.
5. Save records and export CSV.

## Data
- Human: LIMUC, Zenodo record 5827695, CC BY 4.0 (697-image subset used).
- Mouse: 27 panels cropped from six CC BY papers. Every image, source,
  label, and licence is listed in [`manifest.csv`](manifest.csv).
- Sources, licences, exclusions, and download instructions:
  [`docs/DATA_SOURCES_AND_LICENSES.md`](docs/DATA_SOURCES_AND_LICENSES.md)
  and [`data/README.md`](data/README.md).
- No private experiment data are included.

## Reproduce the models
```bash
pip install -r requirements.txt
python3 train_models.py      # v1 colour baseline, human/mouse/mixed comparison
python3 train_v2.py          # v2 CNN features + augmentation + outliers + TTA
python3 train_v2b.py         # gentle outliers, ensemble, nested tuning
python3 train_v2c_checks.py  # repeated splits, leave-one-paper-out
```
Split: 90% train / 10% test-validation, stratified, seed 42, same test sets
across variants. Outliers were removed from training data only; test data
were never removed. CNN weights are not in this repository (large);
download instructions are in `docs/MODEL_RESULTS.md`.

## Limitations
- Mouse data are scarce: no bulk public mouse colonoscopy dataset with
  per-image scores exists. 27 weak-label literature panels cannot support
  reliable subscore prediction or 85–90% accuracy claims.
- Mouse leave-one-paper-out accuracy is 48.1%. The binding constraint is
  data: 200–500 scored mouse videos/images, split by mouse/paper, are the
  target for a reliable version.
- Perianal score cannot be read from a lumen image; it is user-entered or
  from a separate photo.
- Human results are on a 697-image subset of LIMUC, not the full dataset,
  and are not a clinical validation.

## Citation
If you use this tool, please cite it using [`CITATION.cff`](CITATION.cff).

## Licence
MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 Pooja Rani Mina.
Dataset images remain under their original CC BY licences; see
`docs/DATA_SOURCES_AND_LICENSES.md`.
