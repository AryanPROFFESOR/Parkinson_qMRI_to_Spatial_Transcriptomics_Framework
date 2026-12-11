"""Regression engines (all vectorised across targets)

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

Standardise predictors on the TRAINING fold only (mean, sd with ddof=1).

  OLS        ridge with lambda = 0 (SVD solution).
  Ridge      lambda chosen INSIDE each training fold by closed-form leave-one-out PRESS:
               SVD Z = U S V' ; f = s^2/(s^2+lambda) ; h_i = sum_k U_ik^2 f_k + 1/n
               PRESS(lambda) = sum_i ((y_i - yhat_i) / (1 - h_i))^2
             grid: 30 log-spaced values in [1e-4, 1e3]; separate lambda per target.
  PLS        n_components in 1..min(4, p, n-2), inner leave-one-out selection.
  ElasticNet l1_ratio = 0.5, alpha grid {1e-3, 1e-2, 1e-1, 0.3, 1.0}, inner LOO selection.
  LogRidge   ridge on log1p(clip(y,0)); back-transform expm1; clip at 0  (non-negative counts).
  Poisson    Poisson GLM with L2, alpha grid {1e-3, 1e-2, 1e-1, 1.0}, inner LOO selection.
  DepthOnly  single predictor: physical cortical depth (mm) from the equivolume depth tables.
  Mean       training-fold mean (Q2 reference = 0).

INTERFACE fit_predict(model, X_train, Y_train, X_test, aux=(depth_train, depth_test)) -> predictions
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
