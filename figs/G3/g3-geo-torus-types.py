"""G3, Chapter 8, fig:geo-torus-types.

Two geodesics of the torus with A = 2 and R = 0.8, both from the outer equator. Left: the Clairaut constant c = 0.8 is
less than A - R = 1.2, so the geodesic crosses the inner equator and winds round the tube again and again. Right:
c = 2.2 lies between A - R and A + R, so the geodesic stays on the outer part, where r >= c, and swings between the
two parallels r = c.

The method: the program solves the geodesic equations by the Runge-Kutta method (alg:geo-integrate) and checks that
r cos theta stays c to 1e-9. On the left it checks that v passes pi (the inner equator); on the right that the least
r is c to 1e-5 and that |v| stays below pi.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, torus
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
X, GAM = torus(A, R)
CURVES = []
for c, T in ((0.8, 30.0), (2.2, 30.0)):
    cos0 = c / (A + R)
    ys = geodesic(GAM, [0.0, 0.0, cos0 / (A + R), math.sqrt(1 - cos0 ** 2) / R], T, 15000)
    r = A + R * np.cos(ys[:, 1])
    speed = np.sqrt(r ** 2 * ys[:, 2] ** 2 + R * R * ys[:, 3] ** 2)
    assert np.abs(r ** 2 * ys[:, 2] / speed - c).max() < 1e-9
    if c < A - R:
        assert ys[:, 1].max() > math.pi
    else:
        assert abs(r.min() - c) < 1e-5 and np.abs(ys[:, 1]).max() < math.pi
    CURVES.append(ys)
ALT = ("Two doughnut-shaped surfaces side by side, each with one long curve on it. Left: the curve spirals round "
       "the tube through the hole many times. Right: the curve stays on the outside of the doughnut, swinging up "
       "and down between two level circles as it goes round.")
VIEW = {"view": (-62, 42), "alt": ALT}


@figure("g3-geo-torus-types", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.0), share=False, **VIEW)
def torus_types(a, b):
    for ax, ys, col in ((a, CURVES[0], "series1"), (b, CURVES[1], "series2")):
        s = Scene(ax)
        s.surface(grid(X, 0, 2 * math.pi, -math.pi, math.pi, 36, 16), color="light", edge="muted", width=0.03,
                  k=(0.15, 0.7))
        s.curve([X(u, v) for u, v in ys[::10, :2]], color=col, width=0.8, bias=0.06)
        s.dot(X(0, 0), r=0.07, bias=0.3)
        s.draw()
