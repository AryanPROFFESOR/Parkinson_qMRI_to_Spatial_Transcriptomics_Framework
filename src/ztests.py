"""Comparing two regression lines

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

ALGORITHM
  z_quadrature(b1,se1,b2,se2)      = (b1 - b2) / sqrt(se1^2 + se2^2)          # Clogg-Paternoster, independent samples
  z_se_difference(b1,se1,b2,se2)   = (b1 - b2) / (se1 - se2)                  # manuscript-text form; sign flip + singularity

  compare_lines(x, yhat_PD, yhat_ctrl):                       # both lines evaluated on the SAME 12 ROIs
    a) repo-style: stacked OLS, 2n rows, interaction term (x * group) -> p_stacked
    b) valid paired contrast: d_i = yhat_PD,i - yhat_ctrl,i ; regress d on x (n = 12, df = 10)
         slope(d ~ x) = beta_PD - beta_ctrl exactly; t-test on slope -> p_paired
    c) randomisation check: permute ROI labels of d relative to x -> p_perm_paired
  WHY: shared x, shared ROIs, in-sample vs leave-one-out predictions => residuals are not independent.

OUTPUT  table of z / t / p per cell type (Astro, Micro, OPC, Oligo)
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
