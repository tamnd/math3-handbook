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
MEDIAN_GAP, ONE_GAP = (float(np.sqrt(np.mean((a - Z) ** 2))) for a in (M, O))
assert abs(M.var() - 2.40) < 5e-3 and abs(O.var() - 2.02) < 5e-3 and abs(Z.var() - 2.01) < 6e-3
assert abs(MEDIAN_GAP - 0.67) < 5e-3 and abs(ONE_GAP - 0.11) < 5e-3
EDGE = 4.6
assert np.max(np.abs(np.concatenate([M[:SHOWN], Z[:SHOWN], O[:SHOWN]]))) < EDGE

ALT = ("A square cloud of points along the diagonal from the lower left to the upper right. The 250 small gray points of the median "
       "scatter about the diagonal. The 250 points of one step lie almost on it.")


@figure("p7-mzes-one-step", size=(WIDE, 2.6), aspect="equal", alt=ALT)
def one_step(c):
    c.axes(-4.6, 4.6, -4.6, 4.6, xlabel="", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[-4, -2, 0, 2, 4], over=0.3, zero="",
           origin=(-4.6, -4.6))
    c.segment((-4.6, -4.6), (4.6, 4.6), color="ink", width=0.4)
    c.scatter([(float(z), float(m)) for z, m in zip(Z[:SHOWN], M[:SHOWN])], color="muted", r=0.9)
    c.scatter([(float(z), float(o)) for z, o in zip(Z[:SHOWN], O[:SHOWN])], color="accent", r=0.9)
