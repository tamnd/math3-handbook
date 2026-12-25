"""N4, Chapter 10, fig:lyap-gradient. The gradient flow of a function with two minima.

V = x1^4 - 2 x1^2 + x2^2 has the minima (+-1, 0), where V = -1, and the saddle (0, 0). The gradient system is
x1' = 4 x1 - 4 x1^3, x2' = -2 x2. The level curves V = -0.75, -0.4, 0, 0.6, 1.6 are drawn from
x2 = +-sqrt(c - x1^4 + 2 x1^2); the curve V = 0 is a figure eight through the saddle. The orbits (accent) cross the
level curves at right angles and run down to a minimum; the x2 axis, the stable manifold of the saddle, separates the
two basins. The program checks that V decreases along the orbits, that they end at the minimum on their side, and
that the field is orthogonal to the level curves.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style

BOX = (-1.9, 1.9, -1.5, 1.5)
LEVELS = (-0.75, -0.4, 0.0, 0.6, 1.6)


def V(x):
    return x[..., 0] ** 4 - 2 * x[..., 0] ** 2 + x[..., 1] ** 2


def field(t, x):
    return [4 * x[0] - 4 * x[0] ** 3, -2 * x[1]]


def level(c, n=200):
    """The level curve V = c as closed polygons, with x1^2 between the roots 1 -+ sqrt(1 + c)."""
    s = math.sqrt(1 + c)
    hi = math.sqrt(1 + s)
    if c < 0:
        lo = math.sqrt(1 - s)
        u = lo + (hi - lo) * (1 - np.cos(np.linspace(0, math.pi, n))) / 2
        out = []
        for sign in (1, -1):
            xs = sign * u
            ys = np.sqrt(np.maximum(0.0, c - xs ** 4 + 2 * xs ** 2))
            out.append(list(zip(xs, ys)) + list(zip(xs[::-1], -ys[::-1])))
        return out
    u = hi * np.sin(np.linspace(-math.pi / 2, math.pi / 2, n))
    ys = np.sqrt(np.maximum(0.0, c - u ** 4 + 2 * u ** 2))
    return [list(zip(u, ys)) + list(zip(u[::-1], -ys[::-1]))]


for c in LEVELS:
    for poly in level(c):
        q = np.array(poly)
        assert np.max(np.abs(V(q) - c)) < 1e-9

STARTS = [(x, y) for x in (-1.9, 1.9) for y in (-1.3, -0.5, 0.5, 1.3)] + [(x, s * 1.5) for x in (-0.6, -0.05, 0.05, 0.6)
                                                                        for s in (1, -1)]
ORB = []
for p in STARTS:
    xs = rk4(field, p, 0.0, 6.0, 1500)[1]
    assert np.all(np.diff(V(xs)) < 1e-12)
    assert math.dist(xs[-1], (math.copysign(1.0, p[0]), 0.0)) < 1e-3
    ORB.append(xs)
# the field is -grad V, orthogonal to the tangent (V_x2, -V_x1) of the level curves
for p in np.random.default_rng(5).uniform(-2, 2, size=(20, 2)):
    g = np.array([4 * p[0] ** 3 - 4 * p[0], 2 * p[1]])
    assert abs(np.array(field(0, p)) @ np.array([g[1], -g[0]])) < 1e-9

ALT = ("A wide picture of the plane. Level curves of a function: two small ovals about each of the points (-1, 0) "
       "and (1, 0), a figure eight through the origin around them, and two larger closed curves around everything. "
       "Curves in the accent colour come in from the edges, cross the level curves at right angles and end at (-1, "
       "0) or (1, 0).")
H_IN = 2.3


@figure("n4-lyap-gradient", size=(WIDE, H_IN), alt=ALT)
def gradient(c):
    frame(c, *BOX)
    for lv in LEVELS:
        for poly in level(lv):
            c.path(poly, color="muted", width=style.GRID, closed=True)
    for o in ORB:
        draw_orbit(c, o, BOX, at=0.2, color="accent", width=style.CTRL)
    c.point((-1.0, 0.0), r=2.0)
    c.point((1.0, 0.0), r=2.0)
    c.point((0.0, 0.0), hollow=True, r=2.0)
