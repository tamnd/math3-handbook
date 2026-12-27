"""P7, Chapter 5, fig:mzes-one-step. For 2000 samples of 100 values from a Cauchy law with the center 0: the median, one step
from it with the information 1/2, and the zero of the likelihood equation that the steps lead to. Errors are multiplied by 10.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N, REPS, SHOWN = 100, 2000, 250
X = np.random.default_rng(5).standard_cauchy((REPS, N))


def step(t):
    u = X - t[:, None]
    return t + 2 * np.mean(2 * u / (1 + u * u), axis=1)


MEDIAN = np.median(X, axis=1)
ONE = step(MEDIAN)
ZERO = ONE
for _ in range(200):
    ZERO = step(ZERO)
assert np.max(np.abs(step(ZERO) - ZERO)) < 1e-9
M, O, Z = (np.sqrt(N) * t for t in (MEDIAN, ONE, ZERO))
print("variances", M.var(), O.var(), Z.var(), "distances", np.sqrt(np.mean((M - Z) ** 2)), np.sqrt(np.mean((O - Z) ** 2)),
      np.max(np.abs(Z)), np.max(np.abs(M)))
