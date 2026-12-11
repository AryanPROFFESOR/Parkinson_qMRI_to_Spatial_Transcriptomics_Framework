"""Data layer

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

Re-implements the original data preparation from raw tables with explicit key-based joins.

ALGORITHM
  1. Load qMRI medians, demographics, ST donor info; merge on SUBJECT ID (never on row position).
     Assert that positional order of the distributed tables equals the key-based order.
  2. QC: apply metric-level QC masks BEFORE the median aggregation step.
  3. Covariate adjustment (regress out, keep residual + intercept):
       MRI: age, sex, DLPFC cortical thickness      ST: age, sex
  4. Aggregate to 12 ROIs = 4 equivolume depth domains (SpD4 deep .. SpD1 pial) x 3 sub-regions
     (anterior, middle, posterior): per-ROI median over subjects/donors.
  5. ST read-outs: spot-level pathway scores and top-3 cell counts are SUMMED per sample x domain.
     Recover spot counts per domain from the top-3 count table.
  6. Optional intensive version: divide counts / pathway sums by domain spot count (per-spot density).
  7. Replication check: correlate recomputed medians with shipped medians; report r and max |diff|.

INPUT   raw qMRI table, demographics, ST patient info, cell-count tables, pathway score tables
OUTPUT  X_ctrl (12 x 5), X_PD (12 x 5), Y_cells (12 x 13), Y_pathways (12 x 1270), spot counts (12,)
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
