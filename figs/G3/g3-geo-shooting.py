"""G3, Chapter 8, fig:geo-shooting.

Shooting on the torus with A = 2 and R = 0.8 from p = x(0, 0.3) to q = x(1.5, 2.0) (alg:geo-shooting). Left: the
geodesics on [0, 1] with the initial velocities w that Newton's method tries, starting from w = q - p; the last one
hits q. Right: the distance in the chart from the end of each trial to q, on a scale of powers of 10, against the
step of Newton's method.

The method: the program runs the shooting of geokit (400 Runge-Kutta steps per geodesic, central differences with
dw = 1e-6) and checks that it ends at w = (0.687829470, 3.442596155), the value of examples/G3/geodesic, to 1e-8,
with a miss below 1e-12.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, shoot, torus
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
X, GAM = torus(A, R)
P, Q = (0.0, 0.3), (1.5, 2.0)
TRIALS, MISS = shoot(GAM, P, Q, (Q[0] - P[0], Q[1] - P[1]))
assert MISS < 1e-12 and np.abs(TRIALS[-1] - (0.687829470, 3.442596155)).max() < 1e-8
PATHS = [geodesic(GAM, [P[0], P[1], w[0], w[1]], 1.0, 400) for w in TRIALS]
MISSES = [math.hypot(y[-1, 0] - Q[0], y[-1, 1] - Q[1]) for y in PATHS]
LOGS = [math.log10(max(m, 1e-16)) for m in MISSES]
ALT = ("Two panels. Left: a doughnut-shaped surface with two marked points and several grey curves that start at "
       "the first point and miss the second; one coloured curve runs from the first point to the second. Right: a "
       "graph of the miss against the step number, falling slowly at first and then very fast, from about 1 to "
       "below one part in a million million.")
VIEW = {"view": (-62, 42), "alt": ALT}


@figure("g3-geo-shooting", size=(FULL, 2.3), panels=2, ratios=(1.2, 1.0), share=False, **VIEW)
def shooting(a, b):
    s = Scene(a)
    s.surface(grid(X, 0, 2 * math.pi, -math.pi, math.pi, 36, 16), color="light", edge="muted", width=0.03,
              k=(0.15, 0.7))
    for ys in PATHS[:-1]:
        s.curve([X(u, v) for u, v in ys[::4, :2]], color="muted", width=0.6, bias=0.06)
    s.curve([X(u, v) for u, v in PATHS[-1][::4, :2]], color="series1", width=1.2, bias=0.08)
    s.dot(X(*P), r=0.07, bias=0.3)
    s.dot(X(*Q), r=0.07, bias=0.3)
    s.draw()
    a.label(X(*P), r"\mathbf{p}", pos="below right")
    a.label(X(*Q), r"\mathbf{q}", pos="above")
    b.camera = None
    n = len(LOGS) - 1
    pts = [(0.6 * k, LOGS[k] / 4) for k in range(n + 1)]
    b.axes(0, 0.6 * n, -4, 0.5, xlabel="", ylabel="", xticks=[0.6 * k for k in range(n + 1)],
           xticklabels=[str(k) for k in range(n + 1)], yticks=(-3, -2, -1, 0),
           yticklabels=("10^{-12}", "10^{-8}", "10^{-4}", "1"), zero="", origin=(0, -4))
    b.path(pts, color="series1", width=0.8)
    for p in pts:
        b.point(p, r=1.4, color="series1")
    b.label((0.3 * n, -4), r"\text{step}", pos="below", size="footnotesize", gap=12)
