"""P1, Chapter 8, fig:ce-regression. The regression function through a cloud of points.

The point (X, Z) is uniform in the unit disc and Y = |Z|. The figure shows 600 points (X, Y) from a fixed seed, the
regression function E[Y | X = x] = sqrt(1 - x^2) / 2 (colour), and the means of Y over 10 bins of X (squares). The
program checks that each bin mean is within four standard errors of the exact bin mean
(int (1 - x^2) dx) / (2 int sqrt(1 - x^2) dx), as in examples/P1/condmean.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

rng = np.random.default_rng(8)
pts = []
while len(pts) < 600:
    x, z = rng.uniform(-1, 1, 2)
    if x * x + z * z <= 1:
        pts.append((x, abs(z)))
PTS = np.array(pts)
K = 10
EDGES = np.linspace(-1, 1, K + 1)


def half_disc(t):
    return (t * math.sqrt(1 - t * t) + math.asin(t)) / 2


def bin_exact(a, b):
    return ((b - b ** 3 / 3) - (a - a ** 3 / 3)) / (2 * (half_disc(b) - half_disc(a)))


BINS = []
for j in range(K):
    lo, hi = EDGES[j], EDGES[j + 1]
    sel = PTS[(PTS[:, 0] >= lo) & (PTS[:, 0] < hi), 1]
    assert len(sel) > 5
    m = float(sel.mean())
    assert abs(m - bin_exact(lo, hi)) < 4 * 0.3 / math.sqrt(len(sel))
    BINS.append(((lo + hi) / 2, m))

ALT = ("A cloud of 600 points filling the upper half of the unit disc. A coloured curve, half as high as the "
       "circle, runs from (-1, 0) up to (0, 1/2) and down to (1, 0). Ten small squares, the bin means, sit close "
       "to the curve.")


@figure("p1-regression-curve", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def regression(c):
    c.axes(-1.1, 1.1, 0, 1.05, xlabel="x", ylabel="y", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0.5, 1], origin=(-1.1, 0), zero="")
    c.function(lambda x: math.sqrt(max(0.0, 1 - x * x)), -1, 1, n=200, color="muted", width=style.GRID)
    for x, y in PTS:
        c.point((x, y), color="muted", r=0.6)
    c.function(lambda x: math.sqrt(max(0.0, 1 - x * x)) / 2, -1, 1, n=200, color="accent", width=style.CURVE)
    s = 0.022
    for x, m in BINS:
        c.polygon([(x - s, m - s), (x + s, m - s), (x + s, m + s), (x - s, m + s)], fill="white", color="ink",
                  width=0.7)
    c.label((1.02, 0.3), r"\tfrac12 \sqrt{1 - x^2}", pos="right", color="accent",
            size="footnotesize")
