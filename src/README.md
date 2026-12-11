# `src/` - algorithm listings

The implementation is **withheld**. Each module holds a docstring with the algorithm, inputs, outputs and parameters, plus a stub that raises `NotImplementedError`.

**Source code is available on request** - open an issue titled `Code request` or email the maintainer (see top-level README).

| Module | Analysis | Report section |
|---|---|---|
| `data_layer.py` | Key-based merge, covariate adjustment, ROI medians | 2 |
| `static_audit.py` | Which Z-test formula was executed | 2-3 |
| `ztests.py` | Quadrature vs difference vs paired contrast | 3 |
| `diagnostics.py` | VIF, condition number, leverage, extensive scaling | 4, 6.3 |
| `regression_engines.py` | OLS, nested Ridge, PLS, ENet, LogRidge, Poisson, DepthOnly | 5 |
| `cross_validation.py` | LOO-ROI, LODO, LOSO, Buffered; Q2 | 5 |
| `spatial_nulls.py` | 2,048 exact eigenmode sign-flip surrogates | 6.1 |
| `selection_leakage.py` | Selection rule, nested selection, optimism | 6.2 |
| `specificity.py` | 1,270-pathway family null, depth baseline | 6.2 |
| `subject_uncertainty.py` | Joint bootstrap and permutation | 7.1 |
| `group_qmri.py` | Freedman-Lane with max-T | 7.2 |
| `glccer.py` | Interaction and convex-mixture analysis | 8 |
| `go_scorer.py` | Vectorised seeded GO scorer | 9 |

Execution order: `data_layer -> static_audit -> ztests -> diagnostics -> regression_engines -> cross_validation -> spatial_nulls -> selection_leakage -> specificity -> subject_uncertainty -> group_qmri -> glccer -> go_scorer`.
