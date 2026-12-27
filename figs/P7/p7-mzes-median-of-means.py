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


assert abs(quantile(MEAN, 0.001) - 0.127) < 5e-4 and abs(quantile(MEDIAN, 0.001) - 0.110) < 5e-4
assert abs(quantile(MEAN, 0.0001) - 0.33) < 5e-3 and abs(quantile(MEDIAN, 0.0001) - 0.13) < 5e-3
BOUND = (2 * math.sqrt(K / N), -K / 8 / math.log(10))
assert abs(BOUND[0] - 0.471) < 5e-4 and 10 ** BOUND[1] < 0.001


def tail(a, chances):
    return [(quantile(a, p), math.log10(p)) for p in chances]


CHANCES = [10 ** (-0.05 * i) for i in range(1, 81)]
ALT = ("Two falling curves of a chance with a logarithmic scale from 1 to 0.0001. The dashed curve of the median of means falls to 0.0001 at "
       "0.13. The solid curve of the mean is a little lower down to 0.005, then bends and reaches 0.0001 only at 0.33. A point "
       "far to the right at 0.471 and 0.0009 marks the bound of the theorem.")


@figure("p7-mzes-median-of-means", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def median_of_means(c):
    c.axes(0, 0.5, -4, 0.1, xlabel="t", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.02, zero="0", origin=(0, -4))
    c.curve([(0, 0)] + tail(MEAN, CHANCES))
    c.curve([(0, 0)] + tail(MEDIAN, CHANCES), color="ink", dash="dashed", width=0.9)
    c.point(BOUND)
