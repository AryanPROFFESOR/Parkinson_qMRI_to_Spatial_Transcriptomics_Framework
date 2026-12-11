"""HPLC glucosylceramide: interaction and bulk-mixture analysis

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

ALGORITHM
  1. Within-group paired tests of log2 (surface vs deep): paired t and rank test.
  2. Interaction (difference-in-differences): D = mean[log2(S/D)]_PD - mean[log2(S/D)]_Control.
       exact permutation over all C(9,4) = 126 group labelings; Welch t; exact Mann-Whitney;
       bootstrap CI.
  3. Layer-wise fold change: log2FC(PD/Control) separately for deep and surface layers.
  4. Convex mixture: bulk(w) = w * surface + (1 - w) * deep for w in [0,1]; compute log2FC(w) with
     bootstrap band. If both layers move the same way, no mixture can reverse the sign.

OUTPUT  GlcCer_interaction_test, GlcCer_layerwise_PD_vs_control, GlcCer_bulk_mixture_sign_analysis
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
