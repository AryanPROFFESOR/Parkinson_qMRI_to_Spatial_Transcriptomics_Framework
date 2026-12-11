# MRIxST 2.0

**Statistical evaluation and methodological extensions of the 7T qMRI → spatial-transcriptomics framework**

*Collinearity · spatial autocorrelation · cross-validation optimism · subject-level uncertainty — in Parkinson's disease cortical mapping*

![status](https://img.shields.io/badge/status-research%20re--analysis-blue)
![source](https://img.shields.io/badge/source%20code-on%20request-orange)
![license](https://img.shields.io/badge/docs%20%26%20results-MIT-green)

> **Independent re-analysis.** This project is not affiliated with, or endorsed by, the authors of the original study. It evaluates the publicly released data and code of *Grant-Peters, Thomas et al.* (see [Citation & credits](#citation--credits)). Where the original executed code is correct, this repository says so.

---

## Contents

1. [What this is](#what-this-is)
2. [Headline findings](#headline-findings)
3. [Figures](#figures)
4. [Methods at a glance](#methods-at-a-glance)
5. [Repository layout](#repository-layout)
6. [Source code availability](#source-code-availability)
7. [Dataset](#dataset)
8. [Citation & credits](#citation--credits)
9. [Limitations](#limitations)

---

## What this is

The target study maps ultra-high-field 7T multi-parameter mapping (MPM) and QSM metrics from the dorsolateral prefrontal cortex (DLPFC) onto postmortem cortical cell-type distributions and Gene Ontology (GO) pathways, then projects control-fitted linear models onto living Parkinson's disease (PD) cohorts.

MRIxST 2.0 re-implements the data layer from the raw tables (explicit subject-ID matching instead of positional row binding) and stress-tests eight methodological properties of that framework:

| # | Property tested | Approach |
|---|---|---|
| A | Z-test for comparing two regression lines | Static audit of executed code, numerical demonstration, valid **paired contrast** |
| B | 5 collinear predictors on 12 ROIs | VIF, condition number, participation ratio, leverage, negative projections |
| C | LOOCV "r²" and selection-on-all-ROIs | True out-of-sample **Q²**, spatially blocked CV, nested selection |
| D | 12 spatially autocorrelated ROIs treated as independent | Exact **eigenmode sign-flip surrogates**, family-wise max-statistic control |
| E | Medians discard between-subject variance | Joint **subject-level bootstrap** + diagnosis-label permutation through the whole chain |
| F | Extensive (sum-based) ST read-outs | Spot-count recovery and density-normalised re-analysis |
| G | "Significant in PD, not in controls" (HPLC GlcCer) | Direct group × layer interaction, exact permutation, convex-mixture sign analysis |
| H | Multi-day unseeded Monte-Carlo GO scorer | Vectorised, seeded sparse-matrix scorer, verified against the literal loop |

```mermaid
flowchart LR
    A[Raw MRIxST tables] --> B[Data layer<br/>key-based merge, covariate adjustment, ROI medians]
    B --> C[Diagnostics<br/>VIF · leverage · effective dimensionality]
    B --> D[Model zoo + blocked CV<br/>Q² under LOO / LODO / LOSO / buffered]
    B --> E[Spatial nulls<br/>2048 exact eigenmode surrogates]
    D --> F[Selection leakage<br/>nested vs global selection]
    E --> F
    B --> G[Subject-level uncertainty<br/>joint bootstrap + permutation]
    B --> H[Group qMRI<br/>Freedman–Lane + max-T]
    B --> I[HPLC GlcCer<br/>interaction + mixture]
    J[Spot-level ST] --> K[Vectorised seeded GO scorer]
    C & F & G & H & I & K --> L[Findings scorecard]
```

---

## Headline findings

| ID | Claim examined | Verdict | Key numbers |
|---|---|---|---|
| A1 | Z-test denominator is `SE_PD − SE_ctrl` **in the pipeline** | **Not supported by executed code** | 4 executed lines use `√(SE²+SE²)`, 0 use a difference. Any error is in the manuscript equation text only. |
| A3 | Slope comparison valid even with quadrature | **Invalid by design** | Shared x, shared ROIs, in-sample vs LOO. Paired-contrast p: Astro 0.020 (vs 0.043 stacked), Micro 0.189, OPC 0.328, Oligo 0.628 |
| B1 | Five collinear predictors make the projection unstable | **Confirmed** | Max VIF 59.6, κ = 24.1, participation ratio 1.10, PC1 = 95.1 %, 6 residual d.f., **6 negative** OLS PD cell-count projections |
| C1 | LOOCV reflects genuine out-of-sample prediction | **Qualified** | Median OLS Q² LOO-ROI 0.66 / 0.76 (cell / pathway) → LODO −0.04 / 0.32; depth-only baseline LODO 0.83 for pathways |
| C2 | Select on all 12 ROIs, then cross-validate | **Optimistic (confirmed)** | LOO-ROI OLS pooled Q² 0.65 → 0.48 with selection inside folds (optimism 0.17) |
| D1 | r² > 0.85 over 12 ROIs shows an MRI–transcriptome link | **Qualified by null** | 33 passing pairs vs mean 25 under smooth surrogates (P = 0.046); plain permutation 0.04 |
| D2 | Pathway–metric pairs survive spatially valid inference | **No** | 33/33 naive permutation → 8/33 mode surrogate → **0/33** family-wise |
| D3 | The 14 pathways are predicted by qMRI better than by depth | **Not supported** | POI median ΔQ² (MRI-ridge − depth-only) = −0.07 |
| E | PD-projected cell-type changes are detectable | **Not supported at 95 %** | All 18 targets' subject-level bootstrap CIs include zero; FWER ≥ 0.078 |
| F1 | ST read-outs scale with spot count | **Scaling confirmed; does not explain associations** | median \|ρ\| = 0.66; passing pairs 33 → 93 after density normalisation |
| G1 | Superficial MTsat / R1 lower in PD | **Partly** | MTsat p_FL = 0.020 but FWER = 0.23; R1 p_FL = 0.29 |
| G2 | Laminar GlcCer loss specific to PD | **Not supported as interaction** | Δlog₂ = −1.36 [−2.85, 0.06], exact permutation p = 0.159 (126 labelings) |
| G3 | Laminar averaging reconciles superficial GlcCer with elevated bulk HexCer | **Not supported** | Every convex mixture has log₂FC ≤ −0.87; isomer conflation or cohort/Braak differences remain candidates |
| H1 | GO bootstrap can be made faster, seeded and exact | **Delivered** | Identical to literal loop (max \|Δ\| = 1.3×10⁻¹⁵), ≈ 500× faster on the test fixture |

Full machine-readable scorecard: [`results/findings_scorecard.md`](results/findings_scorecard.md) · [`results/tables/findings_scorecard.csv`](results/tables/findings_scorecard.csv)

---

## Figures

### A — Z-test denominator behaviour
If the denominator were `SE_PD − SE_ctrl` (the manuscript form), Z flips sign and is singular at equal SEs; the quadrature form is stable. *(Executed code uses quadrature; see A1.)*

![Z-test denominator](docs/figures/A_zTest_denominator.png)

### B — Collinearity of the 12 × 5 design matrix
![Collinearity diagnostics](docs/figures/B_collinearity.png)

### C — Out-of-sample Q² across models and blocked CV schemes
![Model zoo Q2](docs/figures/C_model_zoo_Q2.png)

### D — Selection count under spatial surrogates
Red line = observed 33 passing pairs.

![Selection null](docs/figures/D_selection_null.png)

### E — Selection-leakage optimism
![Selection leakage](docs/figures/E_selection_leakage.png)

### F — Subject-level projected PD − control differences
![Projection forest plot](docs/figures/F_projection_forest.png)

### G — Laminar-to-bulk GlcCer mixture analysis
![Bulk mixture](docs/figures/G_bulk_mixture.png)

### H — Pathway-family ensemble null (1,270 GO pathways)
Red lines = the 14 pathways of interest.

![Family ensemble null](docs/figures/H_family_ensemble.png)

---

## Methods at a glance

Detailed algorithm listings live in [`src/`](src/) (one module per analysis; algorithms and interfaces only).

* **Cohorts.** 7T qMRI: 52 subjects after QC (31 PD, 21 control). Spatial transcriptomics: 10 donors, 12 ROIs (4 equivolume depth domains SpD4 deep → SpD1 pial × anterior / middle / posterior), 13 deconvolved cell types, 1,270 GO pathways.
* **Out-of-sample metric.** `Q² = 1 − PRESS / TSS` against the training-fold mean (not the squared correlation, which is invariant to bias and scale).
* **CV schemes.** LOO-ROI (12 folds), Leave-One-Depth-Out (4), Leave-One-Subregion-Out (3), Buffered (12; 4-neighbourhood removed from training).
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
│   └── figures/            # figures A–H used in this README
├── results/
│   ├── findings_scorecard.md
│   ├── run_metadata.json   # seed, config, versions, input hashes
│   └── tables/             # 18 CSV result tables
└── src/                    # algorithm listings (implementation withheld)
    ├── README.md
    ├── data_layer.py        ├── static_audit.py       ├── ztests.py
    ├── diagnostics.py       ├── regression_engines.py ├── cross_validation.py
    ├── spatial_nulls.py     ├── selection_leakage.py  ├── specificity.py
    ├── subject_uncertainty.py ├── group_qmri.py       ├── glccer.py
    └── go_scorer.py
```

---

## Source code availability

The implementation is **not published** in this repository. The `src/` modules contain algorithm listings, inputs/outputs and parameters only.

**The code can be requested.** Open an issue titled `Code request` or email **<your-email>** with your name, affiliation and intended use. Reviewers, original-study authors and collaborators are welcome to ask.

---

## Dataset

This repository **does not redistribute** any input data. All analyses were run on the public data released with the original study:

| Resource | Source |
|---|---|
| 7T qMRI medians, participant demographics, ST donor info, HPLC GlcCer table, spatialDLPFC-derived pathway scores and cell-type counts | **`github.com/mgrantpeters/MRIxST`** (Grant-Peters, Thomas et al.) |
| Bulk lipidomics used for the laminar-to-bulk comparison | Hällqvist et al., *Nature Communications* (2025), article `s41467-025-65489-2` |

Input file integrity (SHA-256 prefixes) is recorded in [`results/run_metadata.json`](results/run_metadata.json). Please obtain the data from the original repository and respect its license and terms of use. All credit for data generation, acquisition and curation belongs to the original authors and their participants.

---

## Citation & credits

### Please cite the original study first

> Grant-Peters, Thomas, et al. **A molecular map of the living human brain from quantitative MRI.** Research Square / bioRxiv preprint, 2026. Code and data: https://github.com/mgrantpeters/MRIxST

> Hällqvist, et al. **Parkinson's disease brain lipidomics.** *Nature Communications*, 2025. `s41467-025-65489-2`.

Refer to the preprint page for the complete author list.

### Cite this re-analysis

```bibtex
@misc{aryan2026mrixst2,
  author = {Aryan},
  title  = {MRIxST 2.0: Statistical Evaluation and Methodological Extensions of the 7T qMRI-to-Spatial-Transcriptomics Framework},
  year   = {2026},
  note   = {Independent re-analysis of Grant-Peters, Thomas et al. (mgrantpeters/MRIxST)}
}
```

### Methodological references

* Clogg, Petkova & Haritou (1995). Statistical methods for comparing regression coefficients between models. *Am. J. Sociol.* 100:1261–1293.
* Freedman & Lane (1983). A nonstochastic interpretation of reported significance levels. *J. Bus. Econ. Stat.* 1:292–298.
* Benjamini & Hochberg (1995). Controlling the false discovery rate. *J. R. Stat. Soc. B* 57:289–300.
* Burt et al. (2020). Generative modeling of brain maps with spatial autocorrelation (BrainSMASH). *NeuroImage* 220:117038.

### Acknowledgements

The original study's authors, the participants who contributed to the 7T and postmortem cohorts, and the groups who made data and code public.

---

## Limitations

* The 12-ROI design has **one dominant degree of freedom (cortical depth)**: PC1 of the five qMRI metrics carries ≈ 95 % of the variance. No method can manufacture independent evidence from it; this work quantifies what survives.
* Eigenmode surrogates assume a 4 × 3 grid-graph geometry; gene-level background nulls need the raw spot-level expression matrix.
* The bootstrap keeps covariate-adjustment coefficients and ridge penalty grids fixed at full-sample values.
* Most shipped pathway-score files do not exactly reproduce the repository's saved adjusted medians (consistent with an unseeded Monte-Carlo re-run); inflammation GO:0006954 and all MRI / glial cell-type columns match to machine precision.
* HPLC GlcCer has n = 4–5 donors per group: exact tests are valid but power is low.
* The subject-level qMRI model targets a different estimand from the published mixed model and depends on metric-level QC flags.
