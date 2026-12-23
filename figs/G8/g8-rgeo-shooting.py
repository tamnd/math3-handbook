"""G8, Chapter 3, fig:rgeo-shooting.

The method of shooting on the ellipsoid (2 sin(phi) cos(theta), 1.5 sin(phi) sin(theta), cos(phi)), from p = (1.2,
0.2) to q = (1.9, 1.7). The first vector is q - p in the coordinates. (a) The geodesics of the steps 0, 1, 2 and of
the last step. (b) The same curves in the coordinates.

The program solves the equation of geodesics in space (g8rgeokit), so it is a check of examples/G8/geodesics. The
misses are 4.4e-1, 1.1e-1, 1.5e-2, 2.4e-4 (2.4456e-4), 5.2e-8, and the last vector is (-0.200229, 1.898799).
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rgeokit import Quadric, geodesic
from mhb.figlib import FULL, figure

S = Quadric()
P0, Q0 = np.array([1.2, 0.2]), np.array([1.9, 1.7])


def push(x, v):
    """The vector in space of the vector v in the coordinates at x."""
    s, c, st, ct = math.sin(x[0]), math.cos(x[0]), math.sin(x[1]), math.cos(x[1])
    return np.array([2 * (c * ct * v[0] - s * st * v[1]), 1.5 * (c * st * v[0] + s * ct * v[1]), -s * v[0]])


def coords(p):
    return np.array([math.acos(max(-1, min(1, p[2]))), math.atan2(p[1] / 1.5, p[0] / 2)])


def shot(v, n=200):
    return geodesic(S, ellipsoid(*P0), push(P0, v), 1.0, n)[0]


v, STEPS, MISS = Q0 - P0, [], []
for _ in range(6):
    c = shot(v)
    STEPS.append(c)
    F = coords(c[-1]) - Q0
    MISS.append(np.linalg.norm(F))
    D = np.array([(coords(shot(v + e)[-1]) - coords(shot(v - e)[-1])) / 2e-5 for e in 1e-5 * np.eye(2)]).T
    LAST, v = v, v - np.linalg.solve(D, F)
assert np.allclose(MISS[:4], [4.3763e-1, 1.1045e-1, 1.5441e-2, 2.4456e-4], rtol=1e-2, atol=0) and MISS[5] < 1e-9, MISS
assert np.abs(LAST - np.array([-0.200229, 1.898799])).max() < 2e-6
ALT = ("On the left an ellipsoid with four curves from a point p. The first ends far from the point q, the others end "
       "closer and closer, and the last one ends at q. On the right the same curves in the coordinates.")


@figure("g8-rgeo-shooting", size=(FULL, 2.5), panels=2, ratios=(1.3, 1.0), share=False, view=(52, 22), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(ellipsoid, 0, math.pi, 0, 2 * math.pi, 20, 40), color="light", width=0.05, k=(0.35, 0.95))
    b.camera = None
    b.path([(0, 0.6), (2.1, 0.6), (2.1, 2.1), (0, 2.1)], closed=True, color="muted", width=0.5)
    for k in (0, 1, 2, 5):
        last = k == 5
        st = dict(color="accent" if last else "muted", width=1.6 if last else 0.8)
        s.curve(STEPS[k][::4], bias=0.3, **st)
        b.path([(coords(p)[1], 3.0 - coords(p)[0]) for p in STEPS[k][::4]], **st)
    s.draw()
    for k in (0, 1):
        a.point(STEPS[k][-1], str(k), pos="right" if k else "below", r=1.1, color="muted")
        e = coords(STEPS[k][-1])
        b.point((e[1], 3.0 - e[0]), str(k), pos="right", r=1.1, color="muted")
    a.point(STEPS[0][0], "p", pos="above left", r=1.7)
    a.point(ellipsoid(*Q0), "q", pos="above right", r=1.7)
    b.point((0.2, 1.8), "p", pos="above", r=1.7)
    b.point((1.7, 1.1), "q", pos="above right", r=1.7)
    b.arrow((0.75, 0.53), (1.35, 0.53), color="muted", width=0.6)
    b.label((1.05, 0.53), r"\theta", pos="below")
    b.arrow((-0.07, 1.65), (-0.07, 1.05), color="muted", width=0.6)
    b.label((-0.07, 1.35), r"\varphi", pos="left")
