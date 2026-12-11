"""Exact eigenmode sign-flip spatial surrogates

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

The 12 ROIs form the product graph P4 x P3. Laplacian eigenvectors = separable 2D DCT-II modes.

ALGORITHM
  1. Build the 12 orthonormal modes; mode 0 is the constant.
  2. Project each qMRI map onto the modes -> coefficients c_k.
  3. Surrogate = sum_k s_k c_k phi_k, with s_k in {+1,-1} for the 11 non-constant modes
     => 2^11 = 2048 exact surrogates; amplitude spectrum, smoothness and gradient strength preserved.
     The SAME sign pattern is applied to all five metrics (inter-metric structure kept).
  4. "Gradient frozen": keep the k lowest-frequency modes fixed (k = 1 depth mode, or 2 modes)
     to test association BEYOND the laminar depth gradient.
  5. Surrogate selection counts: apply the published rule to each surrogate set.
  6. Pair-level p (mode): fraction of surrogates with |r| >= |r_obs|.
     Family-wise p: fraction of surrogates whose MAX |r| over all pathways >= |r_obs|.
  7. Baseline null: plain permutation of ROI labels (ignores autocorrelation).

OUTPUT  null distributions of #passing pairs; per-pair p_mode, p_fwer, frozen variants
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
