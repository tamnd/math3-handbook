"""P6, Chapter 4, fig:bdg-cauchy. The exit point of the upper half plane from i.

The sample of ex:bdg-cauchy-half: 100000 walks on spheres from (0, 1) with eps = 1e-9, from SplitMix64 with the seed
44, read in the order of the function HalfPlaneSample of examples/P6/maxima. The histogram of the exit points in
[-5, 5], with bins of width 0.25, is scaled so that the bars of the whole sample have area 1, and drawn with the standard
Cauchy density (dashed). The program checks the fractions 0.4990 and 0.7931 of exit points in [-1, 1] and [-3, 3] of
the test TestHalfPlane.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import bars, curve, uniforms

WALKS, EPS = 100000, 1e-9
U = uniforms(44, 6_000_000).tolist()
EXITS = []
i = 0
for _ in range(WALKS):
    x, y = 0.0, 1.0
    while y >= EPS:
        a = 2 * math.pi * U[i]
        i += 1
        x += y * math.cos(a)
        y += y * math.sin(a)
    EXITS.append(x)
X = np.array(EXITS)
EDGES = np.linspace(-5, 5, 41)
COUNTS, _ = np.histogram(X, bins=EDGES)
HEIGHTS = COUNTS / (WALKS * 0.25)

assert i < len(U)
assert round(float((np.abs(X) <= 1).mean()), 4) == 0.4990 and round(float((np.abs(X) <= 3).mean()), 4) == 0.7931
assert HEIGHTS.max() < 0.35


def cauchy(x):
    return 1 / (math.pi * (1 + x * x))


ALT = ("A histogram of bars over the interval from -5 to 5, highest near 0 at about 0.32, falling off on both sides "
       "more slowly than a normal density and still visible at the ends, with a dashed curve, the Cauchy density, "
       "that follows the tops of the bars closely.")


@figure("p6-bdg-cauchy", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def cauchy_exit(c):
    c.axes(-5, 5, 0, 0.35, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2, 0.3], over=0.05,
           origin=(-5, 0), zero="")
    bars(c, EDGES, HEIGHTS)
    c.path(curve(cauchy, -5, 5), color="ink", width=0.7, dash="dashed")
