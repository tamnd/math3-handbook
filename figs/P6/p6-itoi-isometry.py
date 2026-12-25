"""P6, Chapter 2, fig:itoi-isometry. The law of the left sums for int_0^1 B dB, and the mean of their squares.

The 20000 paths of the Go test TestMeanSquare: SplitMix64 with the seed 7, each path on 400 grid steps, and the left
sum with 200 steps. (a) The histogram of the sums, as a density with bins of width 0.1, and the density of
(Z^2 - 1)/2, which is 2 g(2y + 1) for the chi-square density g with one degree of freedom. (b) The running mean of the
squared sums against log10 of the number of paths. The program checks the mean 0.4935 and the standard error 0.0124
that the Go test prints.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import bars, normals

PATHS, GRID, BLOCK = 20000, 400, 2000
L = np.empty(PATHS)
for j in range(PATHS // BLOCK):
    inc = math.sqrt(1 / GRID) * normals(7, BLOCK * GRID, j * BLOCK * GRID).reshape(BLOCK, GRID)
    b = np.concatenate([np.zeros((BLOCK, 1)), np.cumsum(inc, axis=1)], axis=1)
    L[j * BLOCK:(j + 1) * BLOCK] = np.sum(b[:, 0:-1:2] * (b[:, 2::2] - b[:, 0:-1:2]), axis=1)
SQ = L ** 2
MEAN = float(SQ.mean())
SE = math.sqrt((float((SQ ** 2).mean()) - MEAN ** 2) / (PATHS - 1))
RUN = np.cumsum(SQ) / np.arange(1, PATHS + 1)

assert round(MEAN, 4) == 0.4935 and round(SE, 4) == 0.0124
assert abs(L.mean()) < 0.02 and L.min() > -0.75

EDGES = np.arange(-0.7, 3.0001, 0.1)
COUNTS, _ = np.histogram(L, bins=EDGES)
DENS = COUNTS / (PATHS * 0.1)
assert 2.3 < DENS.max() < 2.4 and np.sum(L > 3.0) < 200


def chi(y):
    u = 2 * y + 1
    return 2 * math.exp(-u / 2) / math.sqrt(2 * math.pi * u)


CURVE = [(round(y, 4), round(chi(y), 4)) for y in np.linspace(-0.5 + 0.0049, 3.0, 300) if chi(y) <= 3.4]
assert CURVE[0][0] > -0.49
LOGN = np.log10(np.arange(1, PATHS + 1))
KEEP = np.unique(np.round(np.logspace(1, math.log10(PATHS), 300)).astype(int)) - 1
RPTS = [(round(float(LOGN[i]), 4), round(float(RUN[i]), 4)) for i in KEEP]
assert 0 < min(p[1] for p in RPTS) and max(p[1] for p in RPTS) < 1.4

ALT = ("Two panels. The first one shows a histogram that rises sharply near -0.5 to a height of about 2.4 and then "
       "falls off slowly to the right, with a smooth density curve that follows the tops of the bars, except at the "
       "left end, where the curve climbs higher. The second one "
       "shows a jagged running mean that starts near 0.9, jumps to about 1.3 near 25 paths, then falls and settles "
       "close to the dashed level 0.5 as the number of paths grows to 20000.")


@figure("p6-itoi-isometry", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def isometry(a, b):
    a.axes(-0.7, 3, 0, 3.5, xlabel="y", ylabel="", xticks=[-0.5, 0, 1, 2, 3], yticks=[1, 2, 3], over=0.12,
           origin=(-0.7, 0), zero="")
    bars(a, -0.7, 0.1, [round(float(d), 4) for d in DENS], "series1", 0.35)
    a.curve(CURVE, color="series2", width=0.9)
    b.axes(1, 4.4, 0, 1.4, xlabel=r"\log_{10} N", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.12,
           origin=(1, 0), zero="")
    b.path([(1, 0.5), (4.4, 0.5)], color="ink", width=0.6, dash="dashed")
    b.curve(RPTS, color="series1", width=0.6)
