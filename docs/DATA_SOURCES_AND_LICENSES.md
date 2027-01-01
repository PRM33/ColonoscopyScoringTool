# Data sources and licences

Author: Pooja Rani Mina. Date: 30 December 2026.
Mouse and human data are kept separate and are never mixed.
Every image used is listed in `../manifest.csv` with source, species,
binary label, score label, and licence (724 rows).

## Human data
- **LIMUC**, Zenodo record 5827695, **CC BY 4.0**.
- Used: `test_set.zip` only (MD5 bdd42cff6307ce5d2ebcc3faf31c2d2a verified),
  subset of up to 200 images per Mayo class — 697 images total
  (Mayo 0: 200, 1: 200, 2: 177, 3: 120), resized to at most 160 px JPG.
- Human images are not redistributed in this repository; download from
  Zenodo under CC BY 4.0 with attribution. See `../data/README.md`.

## Mouse data — 27 panels, CC BY only
Cropped from figures of these open-access papers (15 positive / 12 negative
on the binary normal/mild vs moderate–severe weak label):

| Source | Panels | Licence |
|---|---|---|
| Mielke et al. 2015, PMC5803490, Fig 2C (Day 0/3/5/8, MEICS ~0/0.7/2/8) | 4 | CC BY 4.0 |
| TLR4/Akkermansia, Microbiome 2022, PMC9235089, Fig 1k (score ~3) | 2 | CC BY 4.0 |
| COMMD10, Front Immunol 2018, PMC6246736, Fig 5A (score ~7/10/8) | 3 | CC BY |
| Redhu et al., eLife 2017, PMC5531923, Fig 1-figsupp1A (score ~0 / ~6) | 2 | CC BY |
| Enteric glia, Front Oncol 2020, PMC7691584, Fig 1 (AOM/DSS tumour high/low) | 4 | CC BY |
| Ng et al., PLoS ONE 2013, PMC3804578, Fig 2 (Untreated / WT-DSS / SPARC KO-DSS) | 12 | CC BY |

The 27 cropped panels are included in `../data/mouse_panels/` under their
original CC BY licences, with attribution via `../manifest.csv`.

## Excluded
Copyrighted JoVE/Gut/Oxford material and CC BY-NC / CC BY-NC-ND papers
(for example S1PR1, PMC11842847, CC BY-NC-ND) were not cropped or
downloaded in bulk. The Kodani et al. scoring paper (PMC3940705) is used
as the scoring reference only; its figures/video are not redistributed.

## Scoring references
- Kodani et al. 2013, PMC3940705 — mouse decimal/D-PECS scoring:
  perianal, transparency, bleeding, focal lesions, tumour map, decimal
  identifier. Exact numeric coding to be re-verified against Figure 2 of
  the paper before any subscore automation is claimed.
- Becker et al. 2005, Gut — MEICS origin (reference only).
- Mayo endoscopic score — human severity labels in LIMUC.

## Privacy
No private or unpublished experiment data, mouse IDs, or patient data are
included. Literature panels and the public LIMUC subset only.
