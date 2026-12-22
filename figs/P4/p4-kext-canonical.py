"""P4, Chapter 1, fig:kext-canonical. The canonical process of the Gaussian family with the covariance min(s, t).

numpy seed 4. The paths are built from independent normal increments on the grid of step 0.02 in [0, 4]. Panel (a)
draws the first three paths, points w of R^[0, 4], and their values X_2(w) = w(2) on the line t = 2. Panel (b) draws
a histogram of X_2 over 2000 paths, with bins of width 0.5, against the density of N(0, 2). The program checks that
the sample variance of X_2 is within 0.2 of 2 and that each bin on [-3, 3] is within 0.05 of the mean density on it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(4)
DT, M = 0.02, 2000
K = int(round(4 / DT))
T = np.arange(K + 1) * DT
PATHS = np.concatenate([np.zeros((M, 1)), np.cumsum(rng.standard_normal((M, K)) * math.sqrt(DT), axis=1)], axis=1)
X2 = PATHS[:, int(round(2 / DT))]
EDGES = np.arange(-4, 4.01, 0.5)
H, _ = np.histogram(X2, bins=EDGES)
DENS = H / (M * 0.5)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


assert abs(X2.var() - 2) < 0.2
for k in range(len(DENS)):
    lo, hi = EDGES[k], EDGES[k + 1]
    if -3 <= lo and hi <= 3:
        assert abs(DENS[k] - (Phi(hi / math.sqrt(2)) - Phi(lo / math.sqrt(2))) / 0.5) < 0.05
assert PATHS.shape == (2000, 201)

ALT = ("Two panels. (a) Three random paths on the times 0 to 4, each with a dot where it crosses a dashed "
       "vertical line at t = 2. (b) A histogram of the values at t = 2, centred at 0, with a normal density "
       "curve over it.")

SER = ["series1", "series2", "series3"]


@figure("p4-kext-canonical", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def canonical(a, b):
    a.axes(0, 4.1, -3.5, 3.5, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[-2, 2], over=0.15, zero="")
    a.segment((2, 0), (2, 3.5), color="muted", width=0.5, dash="dashed")
    a.segment((2, -0.7), (2, -3.5), color="muted", width=0.5, dash="dashed")
    for i in range(3):
        a.curve(list(zip(T.tolist(), np.clip(PATHS[i], -3.5, 3.5).tolist())), color=SER[i], width=0.7)
        a.point((2.0, float(X2[i])), color=SER[i], r=1.7)
    a.caption = r"three paths $\omega$ and $X_2(\omega)$"
    b.axes(-4, 4, 0, 0.32, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.1, 0.2, 0.3], over=0.2,
           origin=(-4, 0), zero="")
    for k, d in enumerate(DENS):
        lo, hi = float(EDGES[k]), float(EDGES[k + 1])
        b.region([(lo, 0), (hi, 0), (hi, float(d)), (lo, float(d))], color="series1", edge="series1", width=0.3)
    b.function(lambda x: math.exp(-x * x / 4) / math.sqrt(4 * math.pi), -4, 4, color="series2", width=0.9)
    b.caption = r"$X_2$ over $2000$ paths, and $\mathcal{N}(0, 2)$"
