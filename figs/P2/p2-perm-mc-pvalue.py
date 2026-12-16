"""P2, Chapter 8, fig:perm-mc-pvalue (05-perm-permutation.md). The Monte Carlo p-value of the bus data against B.

The statistic is |x-bar - y-bar| for the bus waits of ex:boot-two-sample, with the observed value 0.949. One run of
20000 random splits (numpy generator, seed 80, one rng.permutation of the 27 pooled values per split) gives the
p-value (1 + count)/(1 + B) after the first B splits, drawn on a logarithmic B scale. The exact p-value
1295982/17383860 = 0.0746 comes from the count of all splits by the sum of the first group (05-perm-permutation.md);
the grey curves are 0.0746 +- 2 sqrt(p(1 - p)/B). The program checks the value 0.068 at B = 999, as in the text, and
that the run ends inside the band.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09])
Y = np.array([1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75])
Z = np.concatenate([X, Y])
M = len(X)
OBS = abs(X.mean() - Y.mean())
P = 1295982 / 17383860
BMAX = 20000
rng = np.random.default_rng(80)
HIT = np.empty(BMAX)
for b in range(BMAX):
    p = rng.permutation(Z)
    HIT[b] = abs(p[:M].mean() - p[M:].mean()) >= OBS - 1e-12
K = np.arange(1, BMAX + 1)
PHAT = (1 + np.cumsum(HIT)) / (1 + K)
assert abs(OBS - 0.949) < 5e-4 and abs(P - 0.0746) < 5e-5
assert abs(PHAT[998] - 0.068) < 1e-12
assert abs(PHAT[-1] - P) < 2 * math.sqrt(P * (1 - P) / BMAX)

ALT = ("A jagged curve of the Monte Carlo p-value against the number B of random splits, on a logarithmic scale "
       "from 10 to 20000. It starts with large swings, settles after a few hundred splits and ends near 0.075. A "
       "dashed line at 0.0746 marks the exact p-value, and two grey curves around it form a funnel that narrows like "
       "one over the square root of B.")

BS = np.unique(np.round(np.logspace(1, math.log10(BMAX), 160)).astype(int))


def half(b):
    return 2 * math.sqrt(P * (1 - P) / b)


@figure("p2-perm-mc-pvalue", size=(FULL, 2.0), aspect="auto", alt=ALT)
def mc(a):
    a.axes(1, math.log10(BMAX), 0, 22, xlabel="B", ylabel=r"\hat p", xticks=[1, 2, 3, 4],
           xticklabels=["10", "100", "1000", "10000"], yticks=[5, 10, 15, 20],
           yticklabels=["0.05", "0.10", "0.15", "0.20"], origin=(1, 0), zero="", over=0.12)
    a.segment((1, 100 * P), (math.log10(BMAX), 100 * P), color="ink", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        a.curve([(math.log10(b), 100 * (P + s * half(b))) for b in BS if 0 <= P + s * half(b) <= 0.22],
                color="muted", width=style.VECTOR)
    a.curve([(math.log10(b), min(100 * float(PHAT[b - 1]), 22)) for b in BS], color="accent", width=style.VECTOR)
