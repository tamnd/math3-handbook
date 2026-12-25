"""G3, Chapter 9, fig:lgb-holonomy.

Parallel transport around the geodesic triangle of the unit sphere with the vertices N = (0, 0, 1), (1, 0, 0) and
(0, 1, 0): down the meridian of longitude 0, east along the equator, and up the meridian of longitude 90 degrees. The
vector starts at N as the unit tangent (1, 0, 0) of the first meridian and comes back as (0, 1, 0), turned by pi/2,
which is the area of the triangle (thm:lgb-holonomy).

The method: the program moves the vector by the discrete parallel transport of the sphere, which projects it onto
the next tangent plane and scales it back to length 1, over 600 steps of each side. It checks that the vector
comes back within 1e-3 of (0, 1, 0), and it draws it at 4 points of each side.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def unit(w):
    return w / np.linalg.norm(w)


N, X, Y = np.array([0.0, 0, 1]), np.array([1.0, 0, 0]), np.array([0.0, 1, 0])


def side(P, Q, n):
    return [math.cos(t) * P + math.sin(t) * Q for t in np.linspace(0, math.pi / 2, n + 1)]


STEPS = 600
LOOP = side(N, X, STEPS) + side(X, Y, STEPS)[1:] + side(Y, N, STEPS)[1:]
w = X.copy()
FIELD = [w]
for p in LOOP[1:]:
    w = unit(w - (w @ p) * p)
    FIELD.append(w)
assert np.linalg.norm(FIELD[-1] - Y) < 1e-3
SHOW = [k * STEPS // 4 for k in range(1, 12)]


def tri(u, v):
    p = (1 - u) * N + u * ((1 - v) * X + v * Y)
    return 1.004 * unit(p)


ALT = ("A sphere with the triangle between the north pole and two points a quarter turn apart on the equator. "
       "Short arrows along the three sides show one vector carried around the triangle. At the pole, a coloured "
       "arrow points down the first side, and a second coloured arrow, the vector after the trip, points down the "
       "third side, a right angle away from the first.")
L = 0.32


@figure("g3-lgb-holonomy", size=(FULL * 0.7, 2.6), view=(40, 28), alt=ALT)
def holonomy(ax):
    s = Scene(ax)
    s.surface(grid(ball, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="muted", edge="muted",
              width=0.03, k=(0.55, 0.92))
    m = len(s.items)
    s.surface(grid(tri, 0, 1, 0, 1, 12, 12), color="accent", edge="accent", width=0.02, k=(0.6, 0.85))
    s.items[m:] = [(d + 0.08, kind, data) for d, kind, data in s.items[m:]]
    s.curve([1.006 * p for p in LOOP[::10]] + [N], bias=0.25, color="ink", width=0.9)
    for k in SHOW:
        p = LOOP[k]
        s.arrow(p, p + L * FIELD[k], bias=0.3, color="ink", width=0.7)
    s.arrow(N, N + L * FIELD[0], bias=0.4, color="accent", width=1.2)
    s.arrow(N, N + L * FIELD[-1], bias=0.4, color="accent", width=1.2)
    s.dot(N, r=0.03, bias=0.5)
    s.draw()
    ax.label(N + L * FIELD[0], r"\mathbf{w}_0", pos="left", size="footnotesize", color="accent", halo=True)
    ax.label(N + L * FIELD[-1], r"\mathbf{w}_1", pos="right", size="footnotesize", color="accent", halo=True)
    ax.label(N, "N", pos="above", size="footnotesize")
