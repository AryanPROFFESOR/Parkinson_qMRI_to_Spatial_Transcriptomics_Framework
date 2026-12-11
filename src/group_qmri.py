"""Subject-level group qMRI differences

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

ALGORITHM
  1. Average each subject over the three sub-regions per depth (removes sub-region pseudoreplication).
  2. Model: metric ~ diagnosis + age + sex + DLPFC_CT   (sensitivity: + max framewise-displacement motion).
  3. Freedman-Lane permutation (10,000):
       fit reduced model (covariates only) -> fitted values + residuals
       permute residuals; y* = fitted + permuted residuals; refit full model; record t(diagnosis).
  4. Family-wise control: max |t| across 20 contrasts (5 metrics x 4 depths).
  5. QC: per-metric exclusions follow the repository QC flags (n differs by metric).

NOTE  distinct estimand from the published mixed model.
OUTPUT  qMRI_group_FreedmanLane(.csv, _plus_motion.csv)
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
