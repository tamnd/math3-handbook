"""P7, Chapter 6, fig:dlth-projection. The share U of the pairs with a positive sum, for 500 samples of 15 standard normal
values, against its projection. The program compares the correlation with the exact value 0.983.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N, SAMPLES = 15, 500


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def both(x):
    pairs = [x[i] + x[j] > 0 for i in range(N) for j in range(i)]
    return 0.5 + 2 / N * sum(cdf(v) - 0.5 for v in x), sum(pairs) / len(pairs)


DATA = np.array([both(x) for x in np.random.default_rng(1).standard_normal((SAMPLES, N))])
EXACT = math.sqrt(2 * (N - 1) / (2 * N - 1))
FOUND = float(np.corrcoef(DATA.T)[0, 1])
assert abs(EXACT - 0.983) < 5e-4 and abs(FOUND - EXACT) < 0.005
assert DATA.min() > -0.05 and DATA.max() < 1.05

ALT = "A narrow cloud of 500 dots around the diagonal of a square with the sides from 0 to 1. Most dots are between 0.2 and 0.8."


@figure("p7-dlth-projection", size=(WIDE * 0.72, 2.5), aspect="equal", alt=ALT)
def projection(c):
    c.axes(0, 1, 0, 1, xlabel="\\hat U_n", ylabel="U_n", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08, zero="0")
    c.segment((0, 0), (1, 1), color="ink", width=0.7)
    c.scatter(DATA, color="accent", r=0.8)
