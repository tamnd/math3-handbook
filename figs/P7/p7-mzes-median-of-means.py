"""P7, Chapter 5, fig:mzes-median-of-means. The chance that the error is larger than t standard deviations, for the mean and
for the median of 56 block means of 1008 values. The values are S U^(-1/2.5) with a random sign S and U uniform on (0, 1), so
the mean is 0 and the variance is 5. The chances come from 200000 repeats.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N, K, REPS, BETA = 1008, 56, 200_000, 2.5
SIGMA = math.sqrt(BETA / (BETA - 2))
RNG = np.random.default_rng(56)
MEANS, MEDIANS = [], []
for _ in range(100):
    u = 1 - RNG.random((REPS // 100, N))
    x = u ** (-1 / BETA) * np.where(RNG.random(u.shape) < 0.5, -1.0, 1.0)
    blocks = x.reshape(-1, K, N // K).mean(axis=2)
    MEANS.append(blocks.mean(axis=1))
    MEDIANS.append(np.median(blocks, axis=1))
MEAN = np.sort(np.abs(np.concatenate(MEANS))) / SIGMA
MEDIAN = np.sort(np.abs(np.concatenate(MEDIANS))) / SIGMA


def quantile(a, chance):
    return float(a[int(round(REPS * (1 - chance)))])


print("mean", [quantile(MEAN, p) for p in (0.1, 0.01, 0.001, 0.0001)], "median", [quantile(MEDIAN, p) for p in (0.1, 0.01, 0.001, 0.0001)])
