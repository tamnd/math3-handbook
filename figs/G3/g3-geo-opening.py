"""G3, Chapter 8, fig:geo-opening.

Geodesics of unit speed and length 4.5 from one point p = x(0, 0.6) of the torus with A = 2 and R = 0.8, in twelve
directions at equal angles. They are solutions of the geodesic equations of the chart, found by the Runge-Kutta
method of geokit (alg:geo-integrate).

The method: the program checks that each curve keeps unit speed and its Clairaut constant r cos(theta) to 1e-9,
and that the curve with the direction of x_u at p is not the parallel through p (the parallel v = 0.6 is not a
geodesic).
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, torus
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
X, GAM = torus(A, R)
V0, L, N = 0.6, 4.5, 900
CURVES = []
for k in range(12):
    t = 2 * math.pi * k / 12
    phi = A + R * math.cos(V0)
    y0 = [0.0, V0, math.cos(t) / phi, math.sin(t) / R]
    ys = geodesic(GAM, y0, L, N)
    ph = A + R * np.cos(ys[:, 1])
    speed = np.sqrt(ph ** 2 * ys[:, 2] ** 2 + R * R * ys[:, 3] ** 2)
    c = ph ** 2 * ys[:, 2] / speed
    assert np.abs(speed - 1).max() < 1e-9 and np.abs(c - c[0]).max() < 1e-9
    if k == 0:
        assert np.abs(ys[:, 1] - V0).max() > 0.1
    CURVES.append([X(u, v) for u, v in ys[::9, :2]])
ALT = ("A doughnut-shaped surface seen from above at an angle. From one point on its upper outer side, twelve "
       "curves of equal length run out in all directions; some wind over the top, some go round the outside, and "
       "some dive through the hole.")
COLORS = ["series1", "series2", "series3"]


@figure("g3-geo-opening", size=(FULL * 0.85, 2.6), view=(-62, 42), alt=ALT)
def opening(a):
    s = Scene(a)
    s.surface(grid(X, 0, 2 * math.pi, -math.pi, math.pi, 40, 20), color="light", edge="muted", width=0.03,
              k=(0.15, 0.7))
    for k, pts in enumerate(CURVES):
        s.curve(pts, color=COLORS[k % 3], width=0.9, bias=0.25)
    s.dot(X(0.0, V0), r=0.06, bias=0.5)
    s.draw()
    a.label(X(0.0, V0), r"\mathbf{p}", pos="right", halo=True)
