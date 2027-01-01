# Changelog

## v0.1.0 — 30 December 2026 (prototype, not yet released)
- Two separate sections: mouse and human. Data/models never mixed.
- Human model: CNN features + augmentation + gentle outlier removal + TTA,
  85.7% held-out binary accuracy (90/10, test n=70), repeated 86.6% ± 3.5%.
- Mouse model: colour model, 70.4% leave-one-out (n=27),
  48.1% leave-one-paper-out. Prototype only.
- Upload image/video, predicted score + confidence, confirm/edit, CSV export.
- Training code, manifest with sources/licences, and results included.
