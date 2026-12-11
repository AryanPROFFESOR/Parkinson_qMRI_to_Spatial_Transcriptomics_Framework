"""Collinearity, effective dimensionality, extrapolation, extensive scaling

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

ALGORITHM
  Design matrix X_ctrl (12 x 5: MTsat, PrD, QSM, R1, R2s), residual d.f. = n - p - 1 = 6
    VIF_j              = 1 / (1 - R^2_j)  regressing predictor j on the others
    condition number   = s_max / s_min of standardised X
    participation ratio= (sum lambda_i)^2 / sum lambda_i^2   over PCA eigenvalues
    leverage           h = diag(X (X'X)^-1 X') ; project PD points onto control hat matrix;
                       count PD ROIs with h > max control leverage (outside the control hull)
    negative projections: count yhat < 0 per cell type under OLS
  Extensive vs intensive:
    Spearman rho(pathway sum, log #spots), rho(cell count, log #spots), rho(qMRI, log #spots)
    re-run selection and Q2 on per-spot density read-outs

OUTPUT  VIF vector, kappa, PR, PC1 variance share, leverage table, negative-prediction counts
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
