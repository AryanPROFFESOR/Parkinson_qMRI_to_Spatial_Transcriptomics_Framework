"""Pathway selection rule and selection leakage

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

PUBLISHED RULE   keep (pathway, metric) pairs with r^2 > 0.85 AND Benjamini-Hochberg FDR < 0.05
                 (r from 12 control ROIs; p from the t-distribution with n-2 d.f.)

BH(p): sort ascending; q_i = min_{j>=i} p_j * n / j ; clip to [0,1].

LEAKAGE EXPERIMENT (scheme in {LOO_ROI, LODO, LOSO})
  for each fold:
     A) "all ROIs": selection performed once on all 12 ROIs, then CV predicts held-out ROI   (published practice)
     B) "inside folds": selection redone on the TRAINING ROIs of each fold only
     C) "random": random pathway subsets of the same size as the selected set
  pooled Q2 = 1 - sum(err) / sum(baseline err) across selected pathways and folds
  optimism = Q2(A) - Q2(B)

OUTPUT  selection_counts_vs_null, selection_leakage_optimism, pair_level_inference tables
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
