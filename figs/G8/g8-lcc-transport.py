"""G8, Chapter 2, fig:lcc-transport.

Parallel transport on the ellipsoid with the half axes 2, 1.5, 1 around the closed curve with the angles
(phi, theta) = (1.2 + 0.4 cos t, 0.5 + 0.4 sin t). Left: the curve and the transported unit vector at twelve points.
Right: the tangent plane at the start point, seen along the normal, with the start of the curve, its end, and the
vector before and after one round.

The program solves the equation of parallel transport and checks that the vector comes back with its length and turned
by 0.656210 = 37.6 degrees, the number of examples/G8/connection.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid, normal, transport, turn
from mhb.figlib import FULL, figure

AXES = (2.0, 1.5, 1.0)


def curve(t):
    return ellipsoid(1.2 + 0.4 * math.cos(t), 0.5 + 0.4 * math.sin(t))


def N(t):
    return normal(curve(t), AXES)


P0, N0 = curve(0), N(0)
E1 = ellipsoid(1.6 + 1e-6, 0.5) - ellipsoid(1.6 - 1e-6, 0.5)
E1 = E1 / np.linalg.norm(E1)
E2 = np.cross(N0, E1)
V0 = -math.cos(0.5) * E1 + math.sin(0.5) * E2
n = 2400
S = transport(N, V0, 0, 2 * math.pi, n)
A = turn(V0, S[-1], N0)
assert abs(abs(A) - 0.656210) < 2e-6 and abs(np.linalg.norm(S[-1]) - 1) < 1e-9
assert abs(math.degrees(abs(A)) - 37.6) < 0.05
ALT = ("Two panels. On the left, an ellipsoid with a closed curve on it and twelve equal arrows along the curve that "
       "are parallel to their neighbours. On the right, the start point of the curve with the first arrow, the last "
       "arrow, and an angle of 37.6 degrees between them.")


def flat(p):
    """The coordinates of p in the tangent plane at P0, with E2 to the right and -E1 up."""
    d = np.asarray(p, float) - P0
    return np.array([d @ E2, -(d @ E1)])


@figure("g8-lcc-transport", size=(FULL, 2.3), panels=2, ratios=(1.7, 1.0), share=False, view=(48, 30), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(grid(ellipsoid, 0, math.pi, 0, 2 * math.pi, 24, 48), color="light", width=0.05, k=(0.35, 0.95))
    s.curve([curve(t) for t in np.linspace(0, 2 * math.pi, 161)], bias=0.4, color="ink", width=0.8)
    s.draw()
    for i in range(1, 12):
        k = i * n // 12
        p = curve(2 * math.pi * k / n)
        a.arrow(p, p + 0.42 * S[k], color="accent", width=0.8)
    a.arrow(P0, P0 + 0.42 * V0, color="ink", width=1.0)
    a.arrow(P0, P0 + 0.42 * S[-1], color="accent", width=1.4)
    a.point(P0, r=1.5)
    k = 0.42
    a.arrow(curve(k), curve(k + 0.05), color="ink", width=0.8)
    b.camera = None
    ts = np.linspace(-0.62, 0.62, 41)
    b.curve([flat(curve(t)) for t in ts], color="ink", width=0.8)
    b.arrow(flat(curve(0.55)), flat(curve(0.62)), width=0.8)
    v, w = 0.42 * flat(P0 + V0), 0.42 * flat(P0 + S[-1])
    b.arrow((0, 0), v, color="ink", width=1.0)
    b.arrow((0, 0), w, color="accent", width=1.4)
    a0, a1 = math.atan2(v[1], v[0]), math.atan2(w[1], w[0])
    b.arc((0, 0), 0.2, math.degrees(min(a0, a1)), math.degrees(max(a0, a1)), color="ink", width=0.5)
    m = (a0 + a1) / 2
    b.label((0.21 * math.cos(m), 0.21 * math.sin(m)), r"37.6^\circ", pos="above", size="footnotesize", gap=3)
    b.point((0, 0), r=1.7)
