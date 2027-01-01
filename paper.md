---
title: 'Colonoscopy Scoring Tool: separate mouse and human colonoscopy scoring from raw image and video data'
tags:
  - colonoscopy
  - murine endoscopy
  - colitis
  - Mayo endoscopic score
  - inflammatory bowel disease
authors:
  - name: Pooja Rani Mina
    orcid: 0000-0003-2471-4967
    affiliation: 1
affiliations:
 - name: "[CONFIRM AFFILIATION BEFORE SUBMISSION]"
   index: 1
date: 30 December 2026
bibliography: paper.bib
---

# Summary

The Colonoscopy Scoring Tool is a prototype application for scoring
colonoscopy images and videos in two completely separate sections: mouse
and human. Data and models for the two sections are never mixed. A
researcher uploads raw colonoscopy image or video data and the tool
examines it against the previous dataset for that section, returning a
predicted score with confidence and nearest reference panels. The
researcher confirms or edits the score in a results table and exports CSV,
instead of spending long hours on manual frame-by-frame analysis.

The human section is trained on a 697-image subset of the openly licensed
LIMUC dataset [@limuc] and predicts Mayo endoscopic severity. The mouse
section follows the validated murine endoscopy scoring approach of Kodani
et al. [@kodani2013] — perianal findings, wall transparency, mucosal
bleeding, focal lesions, tumour mapping, and a decimal identifier — with
subscores confirmed by the user, and a binary normal/mild versus
moderate–severe model trained on 27 openly licensed literature panels.

# Statement of need

Colonoscopy scoring in colitis research is manual, slow, and variable
between scorers. Human endoscopic scores such as the Mayo score and mouse
scores such as MEICS [@becker2005] and the Kodani decimal system
[@kodani2013] require an expert to review every image or video. No bulk
public mouse colonoscopy dataset with per-image scores exists; mouse data
are scattered as a few representative panels per paper. This tool tests,
honestly and separately for mouse and human, how far openly licensed data
can go toward automated first-pass scoring that a researcher then confirms,
and it provides the upload–score–confirm–export workflow into which larger
scored datasets can be added.

# State of the field

Human ulcerative-colitis endoscopy has public labelled data, notably LIMUC
[@limuc; @polat2023], and computer-aided Mayo estimation is an active area.
Mouse colonoscopy scoring, by contrast, is described in protocols such as
Kodani et al. [@kodani2013] and MEICS [@becker2005], but we found no bulk
public mouse dataset with per-image scores. Existing practice is therefore
manual scoring in spreadsheets or proprietary image software. This tool
differs by keeping mouse and human models separate, exposing reference
panels and confidence, requiring researcher confirmation, and exporting
analysis-ready tables (Prism, Excel, CSV) from raw image/video input.

# Software design

The tool has Demo, Library, Score, Export and Account sections, modelled
on ColitisLab workflows. Multiple experiments are visible in a library.
It can be used online by link, online with login, or as a downloadable
offline HTML file. Videos are frame-sampled; images are scored directly.
Mouse output follows Kodani-style subscores with decimal identifier and
tumour mapping, confirmed by the user. Human output is Mayo 0--3 with
binary normal/mild versus moderate--severe probability. Training scripts,
manifest, results and licences are in the repository:
https://github.com/PRM33/ColonoscopyScoringTool (release v0.1.0:
https://github.com/PRM33/ColonoscopyScoringTool/releases/tag/v0.1.0 ;
Pages: https://prm33.github.io/ColonoscopyScoringTool/).

# Research impact statement

This is a first public release (v0.1.0, 30 December 2026). No external
research use or citations are claimed yet. Its intended impact is to save
researcher time in first-pass colonoscopy scoring and to provide an open,
honest benchmark showing that human scoring is pilot-ready while mouse
scoring needs larger scored datasets.

# AI usage disclosure

[CONFIRM BEFORE SUBMISSION: disclose any generative-AI assistance used in
software development, documentation and paper drafting, as required by
JOSS. The author is responsible for all scientific claims, data licences
and validation.]

# Results

All evaluation used a 90% train / 10% test-validation split, stratified,
seed 42, with identical test sets across variants. Outliers were removed
from training data only.

**Human.** A colour-feature baseline reached 72.9% binary accuracy
(normal/mild vs moderate–severe, test n=70). Pretrained CNN features with
augmentation, gentle outlier removal, and test-time augmentation reached
**85.7%** (AUC 0.938); repeated 90/10 splits gave 86.6% ± 3.5%. Exact
Mayo 0–3 accuracy was 64.3%, with about 95% within one grade.

**Mouse.** The colour model reached **70.4%** leave-one-out accuracy
(n=27, AUC 0.767) and CNN variants did not beat it. Critically,
leave-one-paper-out accuracy was only **48.1%**: the mouse model does not
yet generalise to a new paper, laboratory, or camera, because same-paper
panels are correlated and labels are weak group-level labels. The mouse
section is therefore labelled prototype only, and no 85–90% mouse accuracy
is claimed. The binding constraint is data: 200–500 scored mouse
videos/images, split by mouse and paper, are the target for a reliable
version.

# Limitations

Mouse subscores (transparency, bleeding, focal lesions) are user-confirmed,
not yet model-predicted; perianal score cannot be read from a lumen image.
Human results use a subset of LIMUC and are not a clinical validation.
Video frame aggregation is implemented in the workflow but could not be
validated, as no labelled videos were available.

# Acknowledgements

Human images: LIMUC dataset, CC BY 4.0 [@limuc]. Mouse panels: six CC BY
papers listed in the repository manifest, with per-image source and licence.

# References
