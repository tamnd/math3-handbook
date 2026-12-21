"""C5, Chapter 8, fig:gmm-opening. The 299 waits before the eruptions of Old Faithful in bins of 4 minutes, with the
mixture of two normal distributions that EM fits (the best of 20 runs from k-means++ starts, seed 1), scaled to
counts, its two parts, and the single normal distribution with the mean and the standard deviation (divisor n) of
the waits. The program checks the numbers of the caption: the weights 0.31 and 0.69, the means 54.20 and 80.36, the
standard deviations 4.95 and 7.51, the mean 72.31 and the standard deviation 13.87, and the log-likelihoods
-1157.5420 of the mixture and -1210.4883 of the single normal distribution."""

import math

import numpy as np

from _gmm import Rng, fit, ml_cov, waits
from mhb.figlib import FULL, figure

W = waits()
X = W[:, 0]
M, LL, _ = fit(Rng(1), W, 2)
assert round(LL, 4) == -1157.5420
O = np.argsort(M.mu[:, 0])                         # the short waits first
PI, MU, SD = M.w[O], M.mu[O, 0], np.sqrt(M.S[O, 0, 0])
assert [round(v, 2) for v in PI] == [0.31, 0.69]
assert [round(v, 2) for v in MU] == [54.20, 80.36] and [round(v, 2) for v in SD] == [4.95, 7.51]
MEAN, S1 = X.mean(), math.sqrt(ml_cov(W)[0, 0])
assert round(MEAN, 2) == 72.31 and round(S1, 2) == 13.87
ONE = float(sum(-0.5 * math.log(2 * math.pi * S1 ** 2) - (x - MEAN) ** 2 / (2 * S1 ** 2) for x in X))
assert round(ONE, 4) == -1210.4883
EDGES = np.arange(40, 113, 4)
COUNTS, _ = np.histogram(X, bins=EDGES)
assert COUNTS.sum() == 299 and X.min() >= 40 and X.max() < 112 and COUNTS.max() == 46


def normal(x, m, s):
    return math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))


SCALE = 299 * 4                                    # n times the bin width turns a density into counts
XS = np.linspace(40, 112, 289)
PART = [[SCALE * p * normal(x, m, s) for x in XS] for p, m, s in zip(PI, MU, SD)]
MIX = [a + b for a, b in zip(*PART)]
ONEC = [SCALE * normal(x, MEAN, S1) for x in XS]
assert max(MIX) < 48 and max(ONEC) < 48

ALT = ("A histogram of 299 waits between 40 and 112 minutes in bins of 4 minutes. It has two humps: a smaller one "
       "near 54 minutes and a larger one near 80 minutes, with few waits near 65. A solid curve follows both humps. "
       "Two dashed curves under it are the two normal parts. A dotted single bell curve with its top near 72 "
       "minutes is too low at both humps and too high in the dip between them.")


@figure("c5-gmm-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(40, 112, 0, 50, xlabel=r"\text{wait (min)}", ylabel=r"\text{count}",
           xticks=[40, 50, 60, 70, 80, 90, 100, 110], yticks=[10, 20, 30, 40], origin=(40, 0), zero="", over=3)
    for a, b, h in zip(EDGES, EDGES[1:], COUNTS):
        if h:
            c.path([(a, 0), (b, 0), (b, h), (a, h)], color="white", width=0.4, closed=True, fill="light", layer=1)
    c.path(list(zip(XS, ONEC)), color="muted", width=0.9, dash="dotted")
    for part, col in zip(PART, ("series1", "series2")):
        c.path(list(zip(XS, part)), color=col, width=0.8, dash="dashed")
    c.path(list(zip(XS, MIX)), color="ink", width=1.2)
