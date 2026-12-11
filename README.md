# MRIxST 2.0

**Statistical Sensitivity Analysis and Methodological Extensions of the 7T qMRI-to-Spatial Transcriptomics (MRIxST) Framework**

*Collinearity, spatial autocorrelation, cross-validation optimism and subject-level uncertainty in Parkinson's disease cortical mapping*

![status](https://img.shields.io/badge/status-research%20extension-blue)
![source](https://img.shields.io/badge/source%20code-on%20request-orange)
![license](https://img.shields.io/badge/docs%20%26%20results-MIT-green)

> This project builds on the preprint and public repository of *Grant-Peters, Thomas et al.* (see [Citation & credits](#citation--credits)). It is a complementary sensitivity analysis written with appreciation for the original work and the data the authors made openly available. It is not affiliated with the original authors.

---

## Contents

1. [Overview](#overview)
2. [Summary of results](#summary-of-results)
3. [Figures](#figures)
4. [Methods at a glance](#methods-at-a-glance)
5. [Repository layout](#repository-layout)
6. [Source code availability](#source-code-availability)
7. [Dataset](#dataset)
8. [Citation & credits](#citation--credits)
9. [Limitations](#limitations)

---

## Overview

The MRIxST study maps ultra-high-field 7T multi-parameter mapping (MPM) and quantitative susceptibility mapping (QSM) metrics from the dorsolateral prefrontal cortex (DLPFC) onto postmortem cortical cell-type distributions and Gene Ontology (GO) pathways, projecting control-fitted linear models onto living Parkinson's disease (PD) cohorts.

MRIxST 2.0 re-implements the data layer from the raw tables (explicit subject-ID matching) and asks how the framework behaves under seven additional statistical views:

| # | Question | Approach |
|---|---|---|
| 1 | How do paired slope comparisons behave when both lines share ROIs? | Stacked-OLS interaction vs paired-contrast regression of ROI-wise differences |
| 2 | How stable are five correlated predictors on 12 ROIs? | VIF, condition number, participation ratio, leverage, regularised and non-negative models |
| 3 | How much predictive signal is specific to qMRI versus shared with cortical depth? | Out-of-sample **Q²** under spatially blocked CV, with a DepthOnly baseline |
| 4 | How do pathway–metric associations behave under spatially valid nulls? | Exact eigenmode sign-flip surrogates, family-wise max-statistic control, nested selection |
| 5 | Does summing Visium spots affect the read-outs? | Per-spot density normalisation |
| 6 | How much uncertainty does subject-level variance add to PD projections? | Joint subject-level bootstrap and diagnosis-label permutation |
| 7 | Group qMRI effects, HPLC GlcCer and scalability | Freedman–Lane permutation with max-\|t\| control; group × layer interaction; vectorised seeded GO scorer |

```mermaid
flowchart LR
    A[Raw MRIxST tables] --> B[Data layer<br/>key-based merge, covariate adjustment, ROI medians]
    B --> C[Diagnostics<br/>VIF, leverage, effective dimensionality]
    B --> D[Model zoo + blocked CV<br/>Q² under LOO / LODO / LOSO / buffered]
    B --> E[Spatial nulls<br/>2,048 exact eigenmode surrogates]
    D --> F[Selection optimism<br/>global vs nested selection]
    E --> F
    B --> G[Subject-level uncertainty<br/>joint bootstrap + permutation]
    B --> H[Group qMRI<br/>Freedman–Lane + max-T]
    B --> I[HPLC GlcCer<br/>interaction + mixture]
    J[Spot-level ST] --> K[Vectorised seeded GO scorer]
    C & F & G & H & I & K --> L[Summary of results]
```

---

## Summary of results

| Analysis | Result | Interpretation |
|---|---|---|
| Paired slope comparison | Stacked-OLS vs paired-contrast p: Astro 0.0425 vs 0.0199, Micro 0.3454 vs 0.1885, OPC 0.4419 vs 0.3282, Oligo 0.6254 vs 0.6280 | Shared ROIs and x-values introduce paired dependence; an ROI-wise paired contrast gives a direct slope test |
| Collinearity | Max VIF 59.6, κ = 24.1, PC1 = 95.1 %, participation ratio 1.10; 6 negative OLS PD cell-count projections | The five metrics act as ≈ 1 effective axis at 12-ROI resolution; regularisation and non-negative link functions stabilise projections |
| Cross-validation and depth | OLS median Q² LOO-ROI 0.66 / 0.76 → LODO −0.04 / 0.32 (cell / pathway); DepthOnly LODO 0.83 vs Ridge 0.71 (pathways) | Pathway predictability is closely shared with the cortical-depth gradient at 12-ROI resolution |
| In-sample selection optimism | LOO-ROI pooled Q² OLS 0.647 → 0.479, Ridge 0.722 → 0.499 with selection inside folds | Selecting on all 12 ROIs before cross-validation adds optimism |
| Spatial nulls | 33 passing pairs vs mean 25.48 under eigenmode surrogates (P = 0.046); 8/33 uncorrected, 0/33 after family-wise control | Smooth laminar gradients produce high correlations by chance; family-wise control is informative at this resolution |
| Extensive vs intensive | Median \|ρ\| with log spots = 0.66; passing pairs 33 → 93 after normalisation | Spot-count scaling is present but does not explain the laminar associations |
| Subject-level projections | All 18 targets have 95 % bootstrap CIs spanning zero (FWER ≥ 0.078) | Between-subject and between-donor variance widens projection uncertainty |
| Group qMRI (SpD1) | MTsat p_FL = 0.0202 (FWER 0.2327); R1 p_FL = 0.2946 (FWER 0.9781) | Superficial MTsat is nominally lower in PD; correction across 20 contrasts is not passed |
| HPLC GlcCer | Interaction Δlog₂ = −1.36 [−2.85, 0.06], exact permutation P = 0.159; every laminar mixture log₂FC ≤ −0.87 | A formal group × layer interaction is not reached at n = 4–5; isomer conflation or cohort/Braak differences remain candidate explanations for the bulk HexCer direction |
| GO scorer | Max \|Δ\| = 1.3×10⁻¹⁵ vs the original loop; ≈ 508× faster; seeded | Removes run-to-run Monte-Carlo variability and allows expression-matched nulls |

Full tables: [`results/tables/`](results/tables/) · scorecard: [`results/findings_scorecard.md`](results/findings_scorecard.md)

---

## Figures

### Figure 1 — Design-matrix diagnostics (12 × 5 control qMRI)
![Collinearity diagnostics](docs/figures/B_collinearity.png)

### Figure 2 — Out-of-sample Q² across models and blocked CV schemes
![Model zoo Q2](docs/figures/C_model_zoo_Q2.png)

### Figure 3 — Passing pairs under eigenmode spatial surrogates
Red line = observed 33 pairs.

![Spatial null selection counts](docs/figures/D_selection_null.png)

### Figure 4 — In-sample selection optimism
![Selection optimism](docs/figures/E_selection_leakage.png)

### Figure 5 — Pathway-family ensemble (1,270 GO pathways)
Red lines = the 14 pathways of interest.

![Pathway family ensemble](docs/figures/H_family_ensemble.png)

### Figure 6 — Subject-level uncertainty in projected PD − control differences
![Projection uncertainty](docs/figures/F_projection_forest.png)

### Figure 7 — Laminar-to-bulk GlcCer mixture
![GlcCer bulk mixture](docs/figures/G_bulk_mixture.png)

---

## Methods at a glance

Algorithm listings are in [`src/`](src/) (one module per analysis).

* **Cohorts.** 7T qMRI: 52 subjects after QC (31 PD, 21 control). Spatial transcriptomics: 10 donors, 12 ROIs (4 equivolume depth domains SpD4 deep → SpD1 pial × anterior / middle / posterior), 13 deconvolved cell types, 1,270 GO pathways.
* **Out-of-sample metric.** `Q² = 1 − PRESS / TSS` relative to the training-fold mean.
* **CV schemes.** LOO-ROI (12 folds), Leave-One-Depth-Out (4), Leave-One-Subregion-Out (3), Buffered (12; 4-connected neighbourhood removed from training).
* **Models.** Mean, DepthOnly, OLS (as published), nested Ridge (closed-form LOO-PRESS), PLS, ElasticNet, LogRidge, Poisson.
* **Spatial nulls.** The 4 × 3 ROI grid is the product graph P₄ × P₃; its Laplacian eigenvectors are the separable 2D DCT-II modes. Randomising the signs of the 11 non-constant modes gives 2¹¹ = 2,048 exact, spectrum-preserving surrogates.
* **Uncertainty.** 5,000 joint subject-level bootstrap draws and 10,000 diagnosis-label permutations through the full chain.
* **Reproducibility.** Seed `20260101`; software versions and input hashes in [`results/run_metadata.json`](results/run_metadata.json).

---

## Repository layout

```
MRIxST2/
├── README.md
├── LICENSE
├── CITATION.cff
├── docs/
│   └── figures/            # figures used in this README
├── results/
│   ├── findings_scorecard.md
│   ├── run_metadata.json   # seed, config, versions, input hashes
│   └── tables/             # CSV result tables
└── src/                    # algorithm listings (implementation on request)
    ├── README.md
    ├── data_layer.py        ├── static_audit.py       ├── ztests.py
    ├── diagnostics.py       ├── regression_engines.py ├── cross_validation.py
    ├── spatial_nulls.py     ├── selection_leakage.py  ├── specificity.py
    ├── subject_uncertainty.py ├── group_qmri.py       ├── glccer.py
    └── go_scorer.py
```

---

## Source code availability

The implementation is not published in this repository; `src/` contains algorithm listings, inputs, outputs and parameters.

**The code is available on request.** Please open an issue titled `Code request` or email **<your-email>** with your name, affiliation and intended use. Collaborators and the original-study authors are very welcome to ask.

---

## Dataset

This repository does **not** redistribute any input data. All analyses use the public data released with the original study:

| Resource | Source |
|---|---|
| 7T qMRI medians, participant demographics, ST donor information, HPLC GlcCer table, spatialDLPFC-derived pathway scores and cell-type counts | **`github.com/mgrantpeters/MRIxST`** (Grant-Peters, Thomas et al.) |
| Bulk lipidomics used for the laminar-to-bulk comparison | Hällqvist et al., *Nature Communications* (2025), article `s41467-025-65489-2` |

SHA-256 prefixes of the inputs are in [`results/run_metadata.json`](results/run_metadata.json). Please obtain the data from the original repository and follow its license and terms of use. Credit for data generation, acquisition and curation belongs to the original authors and study participants.

---

## Citation & credits

### Please cite the original work first

> Grant-Peters, Thomas, et al. **A molecular map of the living human brain from quantitative MRI.** Research Square / bioRxiv preprint, 2026. Code and data: https://github.com/mgrantpeters/MRIxST

> Hällqvist, et al. **Parkinson's disease brain lipidomics.** *Nature Communications*, 2025. `s41467-025-65489-2`.

See the preprint page for the complete author list.

### Cite this work

```bibtex
@misc{aryan2026mrixst2,
  author = {Aryan},
  title  = {Statistical Sensitivity Analysis and Methodological Extensions of the 7T qMRI-to-Spatial Transcriptomics (MRIxST) Framework},
  year   = {2026},
  note   = {Builds on Grant-Peters, Thomas et al. (mgrantpeters/MRIxST)}
}
```

### Methodological references

* Freedman & Lane (1983). A nonstochastic interpretation of reported significance levels. *J. Bus. Econ. Stat.* 1:292–298.
* Benjamini & Hochberg (1995). Controlling the false discovery rate. *J. R. Stat. Soc. B* 57:289–300.
* Burt et al. (2020). Generative modeling of brain maps with spatial autocorrelation (BrainSMASH). *NeuroImage* 220:117038.

### Acknowledgements

Thank you to the authors of the MRIxST study for openly sharing their data and code, to the participants of the 7T and postmortem cohorts, and to the groups whose public resources made this analysis possible.

---

## Limitations

* The 12-ROI design is dominated by one axis (cortical depth; PC1 = 95.1 % of qMRI variance). Regularisation stabilises estimation but cannot recover independent predictors beyond it.
* Eigenmode surrogates assume a 4 × 3 product-graph topology; gene-level background nulls need the raw spot-level spatialDLPFC expression matrix.
* The bootstrap holds covariate-adjustment coefficients and ridge penalty grids fixed at full-sample estimates.
* Most shipped pathway-score files differ slightly from the distributed summary medians, consistent with re-execution of the unseeded Monte-Carlo scorer; the five qMRI columns, four glial cell-type columns and inflammatory-response pathway reproduce to machine precision.
* HPLC GlcCer has n = 4–5 donors per group; exact tests are valid but power is limited.
* The subject-level qMRI model targets a different estimand from the published mixed model and depends on metric-level QC exclusions.
