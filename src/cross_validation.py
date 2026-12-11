"""Spatially blocked cross-validation

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

Grid index: ROI = (depth in 0..3, sub-region in 0..2).

SCHEMES
  LOO_ROI   12 folds; hold out one ROI                          (interpolation within a depth)
  LODO       4 folds; hold out all 3 sub-regions of one depth
  LOSO       3 folds; hold out one sub-region across all depths
  BUFFERED  12 folds; remove ROIs with Manhattan distance <= 1 from the test ROI (7-9 training ROIs)

METRICS (per target)
  Q2         = 1 - sum (y - yhat)^2 / sum (y - ybar_train)^2        # baseline = training-fold mean
  r2_repo    = corr(yhat, y)^2                                      # the published definition (bias/scale invariant)
  NRMSE_sd%  = RMSE / sd(y) * 100
  calib_slope= slope of y ~ yhat

TESTS   paired Wilcoxon across targets for Ridge vs OLS (delta Q2) per scheme
OUTPUT  model x scheme x target metric table
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
