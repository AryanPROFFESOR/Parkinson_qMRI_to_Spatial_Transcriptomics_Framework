"""Specificity controls: is the model predicting biology or depth?

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

ALGORITHM
  1. For all 1,270 GO pathways run Ridge and DepthOnly under LODO and LOSO.
  2. Family ensemble null: distribution of Q2 over all pathways; report median, 90th percentile,
     share with Q2 > 0.
  3. Locate the 14 pathways of interest (POI): percentile within the family; p = proportion of random
     14-subsets of the family with median Q2 >= POI median.
  4. Specificity contrast: delta Q2 = Q2(Ridge on 5 qMRI) - Q2(DepthOnly) over POIs.
  5. Positive/negative controls on the 13 deconvolved cell types (e.g. laminar excitatory classes).

OUTPUT  pathway_family_ensemble_null, celltype_specificity_Q2
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
