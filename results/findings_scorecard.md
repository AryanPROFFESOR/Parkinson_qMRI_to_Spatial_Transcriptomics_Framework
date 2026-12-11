# MRIxST 2.0 — findings scorecard

**[A1] Z-test denominator is SE_PD − SE_ctrl in the pipeline** — *NOT SUPPORTED by executed code*

4 executed lines use sqrt(SE²+SE²); 0 lines use a difference. The error (if present) is in the manuscript equation text only — do NOT claim the results were computed with it.

**[B1] Five collinear qMRI predictors on 12 ROIs make the projection unstable** — *CONFIRMED*

max VIF=59.6, condition number=24.1, participation ratio=1.10 (effective # independent predictors), PC1 carries 95.1% of variance, residual d.f.=6; negative OLS PD cell-count projections: 6

**[C1] Published LOOCV performance reflects genuine out-of-sample prediction** — *QUALIFIED*

median Q² of OLS: LOO-ROI 0.66/0.76 (cell/pathway) vs LODO -0.04/0.32; depth-only baseline LODO -0.34/0.83

**[D1] r² > 0.85 across 12 ROIs is evidence of an MRI–transcriptome relationship** — *QUALIFIED by null*

observed 33 passing pairs; smooth-but-independent surrogate MRI maps give a mean of 25 (P[null ≥ observed]=0.046); plain permutations 0.0

**[D2] Individual pathway–metric associations survive spatially valid, family-wise inference** — *see counts*

naive permutation p<0.05: 33/33; mode-surrogate p<0.05: 8/33; family-wise (max-r) p<0.05: 0/33; p<0.05 with gradient frozen: 8/33; FWER<0.05 with gradient frozen: 0/33; FWER<0.05 with 2 lowest modes frozen: 0/33

**[C2] Selecting pathways on all 12 ROIs and then cross-validating on the same ROIs is optimistic** — *CONFIRMED*

LOO-ROI/OLS pooled Q²: 0.65 (selection on all) vs 0.48 (selection inside folds); optimism 0.17

**[F1] ST read-outs are extensive (scale with #spots) and this confounds the MRI relationship** — *SCALING CONFIRMED; associations NOT explained by it*

median |ρ(pathway sum, log spots)|=0.66; cell-count ρ with log spots {'Astro': 0.5174825174825175, 'Micro': 0.4055944055944056, 'OPC': 0.3846153846153847, 'Oligo': -0.6083916083916086}; qMRI metrics also track spot number (|ρ|≥0.82) because both follow depth; passing pairs 33→93 after density normalisation

**[A2] Saved z_beta values were produced by the quadrature formula** — *FORMULA CONFIRMED IN CODE; saved numbers only approximately reproduced from shipped inputs*

notebook cell executes sqrt(se_PD²+se_CT²) (A1); recomputing from the shipped saved predictions gives max |ΔZ|=0.51 vs saved z_beta (signs agree for 3/4); the SE-difference form would give {'Astro': 12.3, 'Micro': 2.2, 'OPC': 1.9, 'Oligo': -1.6}

**[A3] Even with quadrature the slope comparison is invalid (shared x, shared ROIs, in-sample vs LOO)** — *CONFIRMED (design argument)*

repo-style p (stacked OLS) vs valid paired-contrast p: Astro: 0.043 vs 0.020; Micro: 0.345 vs 0.189; OPC: 0.442 vs 0.328; Oligo: 0.625 vs 0.628

**[E-Oligo-OLS-all] PD-projected Oligo change (all ROIs), OLS** — *NOT SUPPORTED at 95%*

Δ=-14.64 [-108.15,67.68], boot p=0.831, perm p=0.586 (FWER 0.983); |Δ|/CV-RMSE=0.58

**[E-Oligo-Ridge-all] PD-projected Oligo change (all ROIs), Ridge** — *NOT SUPPORTED at 95%*

Δ=-8.69 [-75.17,48.16], boot p=0.841, perm p=0.657 (FWER 0.994); |Δ|/CV-RMSE=0.35

**[E-Oligo-LogRidge-all] PD-projected Oligo change (all ROIs), LogRidge** — *NOT SUPPORTED at 95%*

Δ=0.96 [-31.78,89.54], boot p=0.905, perm p=0.958 (FWER 1.000); |Δ|/CV-RMSE=0.04

**[E-Oligo-OLS-SpD1] PD-projected Oligo change (SpD1 (superficial)), OLS** — *NOT SUPPORTED at 95%*

Δ=-16.24 [-139.93,98.27], boot p=0.841, perm p=0.563 (FWER 0.983); |Δ|/CV-RMSE=0.64

**[E-Oligo-Ridge-SpD1] PD-projected Oligo change (SpD1 (superficial)), Ridge** — *NOT SUPPORTED at 95%*

Δ=-9.44 [-98.53,63.83], boot p=0.816, perm p=0.641 (FWER 0.994); |Δ|/CV-RMSE=0.38

**[E-Oligo-LogRidge-SpD1] PD-projected Oligo change (SpD1 (superficial)), LogRidge** — *NOT SUPPORTED at 95%*

Δ=8.86 [-21.66,94.63], boot p=0.812, perm p=0.382 (FWER 0.593); |Δ|/CV-RMSE=0.35

**[E-Astro-OLS-SpD1] PD-projected Astro change (SpD1 (superficial)), OLS** — *NOT SUPPORTED at 95%*

Δ=33.10 [-84.36,155.51], boot p=0.448, perm p=0.305 (FWER 0.827); |Δ|/CV-RMSE=1.17

**[E-Astro-Ridge-SpD1] PD-projected Astro change (SpD1 (superficial)), Ridge** — *NOT SUPPORTED at 95%*

Δ=29.55 [-48.97,94.85], boot p=0.425, perm p=0.142 (FWER 0.549); |Δ|/CV-RMSE=1.14

**[E-Astro-LogRidge-SpD1] PD-projected Astro change (SpD1 (superficial)), LogRidge** — *NOT SUPPORTED at 95%*

Δ=74.33 [-47.93,277.90], boot p=0.369, perm p=0.049 (FWER 0.078); |Δ|/CV-RMSE=2.64

**[G1] Superficial (SpD1) MTsat and R1 are lower in PD** — *PARTLY*

MTsat: Δ=-0.06658, t=-2.39, p_FL=0.0202, FWER(max-t over 20)=0.2327, n=22 PD/21 ctrl; R1: Δ=-0.01028, t=-1.07, p_FL=0.2946, FWER(max-t over 20)=0.9781, n=24 PD/21 ctrl [subject-level depth-mean model; not the same estimand as the published mixed model, and n depends on the repo QC flags] | with motion covariate: MTsat p_FL=0.0246 (n_PD=22); R1 p_FL=0.3174 (n_PD=24)

**[G2] Laminar GlcCer loss is specific to PD ("significant in PD, not in controls")** — *NOT SUPPORTED as an interaction*

interaction Δlog2 = -1.36 [-2.85,0.06], exact permutation p=0.159 over 126 labelings (Welch p=0.153; exact Mann–Whitney p=0.286); within-group paired p: Control=0.065, PD=0.006

**[G3] Laminar averaging can reconcile reduced superficial GlcCer (Paper 2) with elevated bulk HexCer (Paper 8)** — *NOT SUPPORTED by these data*

both layers move in the same direction (deep log2FC -0.87, surface -2.62); every convex mixture w∈[0,1] has log2FC ≤ -0.87. Remaining candidate explanations: GlcCer/GalCer isomer conflation in Paper 8, Braak-stage and cohort differences.

**[H1] GO bootstrap can be made ~1000× faster, seeded and exact** — *DELIVERED*

identical output to literal loop (max |Δ|=1.3e-15); ≈508× faster on the fixture; seeded; optional expression-bin-matched background and intensive (per-spot) scores

**[D3] The 14 pathways of interest are predicted by qMRI better than typical pathways and better than depth alone** — *NOT SUPPORTED*

LODO ridge Q²: POI median 0.71 vs family median -0.48; MRI-ridge − depth-only (POIs) median ΔQ²=-0.07; 328/1270 pathways have positive LODO Q²

