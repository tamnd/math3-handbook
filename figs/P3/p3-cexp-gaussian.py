"""P3, Chapter 9, fig:cexp-gaussian. A standard Gaussian pair (Y, X) with the correlation rho = 0.8.

numpy seed 7 draws 100000 pairs as Y = Z1, X = 0.8 Z1 + 0.6 Z2. Panel (a) draws the first 1000 pairs as dots, the
means of X in the bins [-2.5 + 0.5 i, -2 + 0.5 i) of Y over all pairs, and the line x = 0.8 y. Panel (b) draws a
histogram, with bins of width 0.2, of X for the pairs with 0.95 <= Y < 1.05, and the density of N(0.8, 0.36). The
program checks the bin means against 0.8 times the mean of Y in the bin, and the mean and variance in the strip.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(7)
M = 100_000
Z = rng.standard_normal((2, M))
Y = Z[0]
X = 0.8 * Z[0] + 0.6 * Z[1]
MEANS = []
for i in range(10):
    lo = -2.5 + 0.5 * i
    sel = (Y >= lo) & (Y < lo + 0.5)
    MEANS.append((float(Y[sel].mean()), float(X[sel].mean())))
    assert abs(MEANS[-1][1] - 0.8 * MEANS[-1][0]) < 4 * 0.6 / math.sqrt(sel.sum())
STRIP = X[(Y >= 0.95) & (Y < 1.05)]
assert 2200 < len(STRIP) < 2650
assert abs(STRIP.mean() - 0.8) < 0.04 and abs(STRIP.var() - 0.36) < 0.04

W = 0.2
EDGES = np.arange(-1.2, 2.8 + W / 2, W)
COUNT, _ = np.histogram(STRIP, bins=EDGES)
HEIGHT = COUNT / (len(STRIP) * W)


def normal(x):
    return math.exp(-(x - 0.8) ** 2 / 0.72) / math.sqrt(2 * math.pi * 0.36)


ALT = ("Two panels. (a) An elliptical cloud of dots tilted upward, with ten large dots for the bin averages that lie "
       "on a straight line of slope 0.8. (b) A histogram centred near 0.8 with a bell curve over it.")


@figure("p3-cexp-gaussian", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def gaussian(a, b):
    a.axes(-3.5, 3.5, -3.5, 3.5, xlabel="y", ylabel="x", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, -1, 1, 2, 3],
           zero="", over=0.2)
    for y, x in zip(Y[:1000], X[:1000]):
        if abs(y) < 3.5 and abs(x) < 3.5:
            a.point((float(y), float(x)), color="light", r=0.6)
    a.segment((-3.4, -2.72), (3.4, 2.72), color="series2", width=0.9)
    for y, x in MEANS:
        a.point((y, x), color="series1", r=2.0)
    a.label((2.6, 2.08), "x = 0.8 y", pos="below right", size="footnotesize", color="series2")
    a.caption = r"the pairs and the bin means"
    b.axes(-1.2, 2.8, 0, 0.8, xlabel="x", ylabel="", xticks=[-1, 0, 1, 2], yticks=[0.2, 0.4, 0.6, 0.8],
           origin=(-1.2, 0), over=0.1, zero="")
    for j, h in enumerate(HEIGHT):
        lo, hi = float(EDGES[j]), float(EDGES[j + 1])
        b.region([(lo, 0), (hi, 0), (hi, float(h)), (lo, float(h))], color="series1", edge="series1", width=0.3)
    b.function(normal, -1.2, 2.8, color="series2", width=1.0)
    b.label((1.6, normal(1.6)), r"N(0.8, 0.36)", pos="above right", size="footnotesize", color="series2")
    b.caption = r"$X$ given $0.95 \le Y < 1.05$"
