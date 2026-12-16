"""P2, Chapter 9, fig:boot-b (03-boot-standard-error.md). The bootstrap standard error of the sleep median against B.

The exact bootstrap law of the median of the sleep data comes from all 92378 count vectors, as in fig:boot-median; its
standard deviation 0.2286 is the ideal bootstrap standard error. Three runs (numpy generators, seeds 21, 22, 23) draw
2000 bootstrap medians each, and each curve gives the standard deviation of the first B of them. The grey curves are
0.2286 +- 2 sqrt(mu_4 - sigma^4)/(2 sigma sqrt(B)), with sigma and mu_4 the exact standard deviation and fourth
central moment of the bootstrap law: the Monte Carlo standard error of the estimate (prop:boot-mc-error and the delta
method). B is drawn on a logarithmic scale. The program checks the exact value and that each run ends inside the band.
"""

import math
from collections import Counter
from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
XS, N = sorted(X), 10
LAW = Counter()
for cut in combinations(range(2 * N - 1), N - 1):
    m, prev = [], -1
    for c in cut:
        m.append(c - prev - 1)
        prev = c
    m.append(2 * N - 2 - prev)
    w = math.factorial(N)
    for k in m:
        w //= math.factorial(k)
    vals = [v for v, k in zip(XS, m) for _ in range(k)]
    LAW[(vals[4] + vals[5]) / 2] += w / N ** N
MU = sum(v * p for v, p in LAW.items())
SIG = math.sqrt(sum((v - MU) ** 2 * p for v, p in LAW.items()))
MU4 = sum((v - MU) ** 4 * p for v, p in LAW.items())
assert abs(SIG - 0.2286) < 5e-5


def half(B):
    return 2 * math.sqrt(MU4 - SIG ** 4) / (2 * SIG * math.sqrt(B))


BMAX = 2000
RUNS = []
for seed in (21, 22, 23):
    med = np.median(X[np.random.default_rng(seed).integers(0, N, (BMAX, N))], axis=1)
    k = np.arange(1, BMAX + 1)
    s1, s2 = np.cumsum(med), np.cumsum(med * med)
    sd = np.sqrt(np.maximum(s2 - s1 * s1 / k, 0) / np.maximum(k - 1, 1))
    RUNS.append(sd)
    assert abs(sd[-1] - SIG) < half(BMAX)

ALT = ("Three jagged curves of the bootstrap standard error against the number B of resamples, on a logarithmic "
       "scale from 10 to 2000. They start far apart, between about 0.06 and 0.2, and settle near a dashed line at "
       "0.229, the exact value, ending between 0.21 and 0.24. Two grey curves above and below the line form a funnel that narrows like one over "
       "the square root of B.")

BS = np.unique(np.round(np.logspace(1, math.log10(BMAX), 120)).astype(int))


@figure("p2-boot-b", size=(FULL, 2.0), aspect="auto", alt=ALT)
def bplot(a):
    a.axes(1, math.log10(BMAX), 0, 0.42, xlabel="B", ylabel=r"\widehat{\operatorname{se}}", xticks=[1, 2, 3],
           xticklabels=["10", "100", "1000"], yticks=[0.1, 0.2, 0.3, 0.4], origin=(1, 0), zero="", over=0.05)
    a.segment((1, SIG), (math.log10(BMAX), SIG), color="ink", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        a.curve([(math.log10(b), SIG + s * half(b)) for b in BS if 0 <= SIG + s * half(b) <= 0.42], color="muted", width=style.VECTOR)
    for sd, col in zip(RUNS, ("series1", "series2", "series3")):
        a.curve([(math.log10(b), min(float(sd[b - 1]), 0.42)) for b in BS], color=col, width=style.VECTOR)
