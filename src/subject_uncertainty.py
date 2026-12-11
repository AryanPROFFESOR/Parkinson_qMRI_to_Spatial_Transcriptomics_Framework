"""Subject-level uncertainty for PD projections

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

Projection:  Delta = f(x_PD) - f(x_ctrl) with f fitted on control ROI medians.

BOOTSTRAP (5,000 draws)
  per draw: resample control MRI subjects, PD MRI subjects and ST donors WITH replacement ->
            recompute covariate-adjusted ROI medians (adjustment coefficients held at full-sample values)
            -> refit model (ridge lambda grid fixed) -> recompute Delta.
  95% CI = percentile interval; boot p = 2 * min(P(Delta*>0), P(Delta*<0)).
PERMUTATION (10,000 draws)
  permute MRI diagnosis labels; repeat the full chain; perm p from |Delta_perm| >= |Delta_obs|;
  FWER via max |Delta| across all targets.
EFFECT SIZE  |Delta| / CV-RMSE of the model.
MODELS       OLS, Ridge, LogRidge;   SUMMARIES  all ROIs, superficial SpD1.

OUTPUT  PD_projection_uncertainty table (18 targets x 3 models x summaries)
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
