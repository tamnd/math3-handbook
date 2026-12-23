"""P8, Chapter 7, fig:mci-bernstein. The norm of a sum of 1,000 random matrices and the two bounds of the chapter.

The summands are eps (e_j e_k^T + e_k e_j^T) for a random sign and a uniform random pair j != k, with n = 50. The
program draws 2,000 sums with a fixed seed and computes the share of sums with a norm of at least t. It checks
sigma^2 = 2N/n = 40 from the mean of the squares, and the bound sigma sqrt(2 log(2n)) + log(2n)/3 = 20.7 for the mean.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIM, TERMS, DRAWS = 50, 1000, 2000
square = np.zeros((DIM, DIM))
for j in range(DIM):
    for k in range(DIM):
        if j != k:
            square[j, j] += 1 / (DIM * (DIM - 1))
            square[k, k] += 1 / (DIM * (DIM - 1))
VAR = TERMS * np.linalg.eigvalsh(square)[-1]
assert math.isclose(VAR, 40, rel_tol=1e-9)
rng = np.random.default_rng(7)
NORMS = np.empty(DRAWS)
for i in range(DRAWS):
    j = rng.integers(0, DIM, TERMS)
    k = rng.integers(0, DIM - 1, TERMS)
    k += k >= j
    s = np.zeros((DIM, DIM))
    np.add.at(s, (j, k), rng.integers(0, 2, TERMS) * 2.0 - 1)
    NORMS[i] = np.abs(np.linalg.eigvalsh(s + s.T)).max()
NORMS.sort()
LOG = math.log(2 * DIM)
MEAN = math.sqrt(2 * VAR * LOG) + LOG / 3
assert math.isclose(MEAN, 20.7, abs_tol=0.05)
T = np.linspace(8, 36, 281)
SHARE = 1 - np.searchsorted(NORMS, T, side="left") / DRAWS
BOUND = np.minimum(1, 2 * DIM * np.exp(-T * T / (2 * (VAR + T / 3))))
assert np.all(SHARE <= BOUND)
print("mean", NORMS.mean(), "range", NORMS[0], NORMS[-1])
assert math.isclose(NORMS.mean(), 12.3, abs_tol=0.2)
START = T[np.argmax(BOUND < 1)]
assert math.isclose(START, 20.8, abs_tol=0.15)

ALT = ("Three lines over t from 8 to 36. The solid line falls from 1 to 0 between t = 11 and t = 15. The dashed line is "
       "1 up to t = 21 and then falls to nearly 0 at t = 34. A dotted vertical line at 20.7 marks the bound for the "
       "mean.")


@figure("p8-mci-bernstein", size=(0.85 * FULL, 1.7), aspect="auto", alt=ALT)
def bernstein(c):
    c.axes(8, 36, 0, 1.1, xlabel="$t$", ylabel="", xticks=[10, 15, 20, 25, 30, 35], yticks=[0.5, 1], origin=(8, 0),
           over=0.05, zero="")
    c.curve([(float(t), float(v)) for t, v in zip(T, SHARE)], color="accent", width=1.3)
    c.curve([(float(t), float(v)) for t, v in zip(T, BOUND)], color="ink", width=0.9, dash="dashed")
    c.segment((MEAN, 0), (MEAN, 1.1), color="ink", width=0.9, dash="dotted")
