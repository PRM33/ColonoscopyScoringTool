# Data

- `mouse_panels/` — 27 CC BY literature panels used for the mouse model.
  Source, label, and licence per panel: `../manifest.csv`.
- Human LIMUC images are not included here. Download `test_set.zip` from
  Zenodo record 5827695 (CC BY 4.0), take up to 200 images per Mayo class
  (697 total as used), resize to at most 160 px JPG, and place them in
  `data/human_limuc/` with filenames matching `../manifest.csv`
  (`limuc_mayo<class>_<index>.jpg`) to rerun training.
- Mouse and human data must stay in separate folders and separate models.
  Do not mix them.
