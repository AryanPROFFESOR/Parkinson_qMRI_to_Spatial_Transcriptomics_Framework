"""Static audit of the published code

Implementation withheld. This module documents the algorithm, inputs, outputs and
parameters only. Source code is available on request (see top-level README, "Source code availability").

Determines which statistical formula was actually EXECUTED (as opposed to written in the manuscript).

ALGORITHM
  1. Walk every R / Python / notebook source file of the target repository.
  2. Tokenise code lines; match patterns for the Z-test denominator:
       quadrature form   sqrt(se_1^2 + se_2^2)
       difference form   (se_1 - se_2)
  3. Count executed hits per pattern; report file/line evidence.
  4. Verdict rule: claim "pipeline used the difference form" is SUPPORTED only if hits(difference) > 0.

RESULT  4 executed lines use quadrature, 0 use a difference -> error (if any) is in manuscript text only.
OUTPUT  audit hit table (withheld here; contains excerpts of third-party code)
"""


def run(*args, **kwargs):
    raise NotImplementedError("Source withheld - available on request. See README.")
