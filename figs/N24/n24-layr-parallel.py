"""N24, Chapter 5, fig:layr-parallel. The ellipse with the half axes 2 and 1 and three parallel curves.

The parallel curve has the points gamma(t) + s n(t). Its speed is |gamma'| (1 + s kappa), and the curvature of the ellipse
is between 1/4 and 2. So the curve is smooth for s > -1/2, and it has sharp points where kappa = -1/s. The program checks
that there are four of them for s = -.8 and none for s = -.3 and s = .3, and that the curve for s = -.8 crosses itself.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def kappa(t):
    return 2 / (4 * math.sin(t) ** 2 + math.cos(t) ** 2) ** 1.5


def at(t, s):
    m = math.hypot(math.cos(t), 2 * math.sin(t))
    return (2 * math.cos(t) + s * math.cos(t) / m, math.sin(t) + s * 2 * math.sin(t) / m)


GRID = [2 * math.pi * (i + 0.5) / 2880 for i in range(2880)]
for _s, _n in ((0.3, 0), (-0.3, 0), (-0.8, 4)):
    _v = [1 + _s * kappa(t) for t in GRID]
    assert sum(a * b < 0 for a, b in zip(_v, _v[1:] + _v[:1])) == _n
assert abs(kappa(0) - 2) < 1e-12 and abs(kappa(math.pi / 2) - 0.25) < 1e-12
CROSS = [t for t in np.linspace(0.05, 1.5, 4000) if abs(at(t, -0.8)[1]) < 3e-4]
assert CROSS and 1 < at(CROSS[0], -0.8)[0] < 1.5   # a second point of the axis y = 0, so also the point for -t

ALT = ("An ellipse as a thick curve. One curve runs outside it at a constant distance. One runs inside it and "
       "bends more sharply at the ends. A third curve, in the middle, has four sharp points. It crosses itself "
       "on the long axis at two places, near the left and the right end. Sixteen short segments start on the "
       "outer curve, cross the ellipse and the first inner curve at right angles and end on the third curve.")


@figure("n24-layr-parallel", size=(FULL * 0.8, 2.7), alt=ALT)
def parallel(c):
    ts = np.linspace(0, 2 * math.pi, 241)
    for i in range(16):
        t = 2 * math.pi * (i + 0.5) / 16
        c.segment(at(t, -0.8), at(t, 0.3), color="muted", width=0.5)
    for s, col in ((0.3, "series1"), (-0.3, "series2"), (-0.8, "series3")):
        c.curve([at(t, s) for t in ts], color=col, width=1.0)
    c.curve([at(t, 0) for t in ts], color="ink", width=1.6)
    c.label(at(math.pi / 2, 0.3), "s = .3", pos="above", size="scriptsize", color="series1", gap=2)
    c.label(at(math.pi / 2, 0), r"\Gamma", pos="below", size="scriptsize", gap=2)
    c.label(at(math.pi / 2, -0.3), "s = -.3", pos="below", size="scriptsize", color="series2", gap=2)
    c.label((0, 0), "s = -.8", pos="center", size="scriptsize", color="series3")
