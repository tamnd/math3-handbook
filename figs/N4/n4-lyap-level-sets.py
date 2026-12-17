"""N4, Chapter 10, fig:lyap-level-sets. Level sets of a Lyapunov function and the field on them.

The system x1' = -x1 - 2 x1 x2, x2' = -x2 + x1^2 with V = x1^2 + 2 x2^2, for which dV/dt = -2 V. Left: the ellipses
V = 0.5, 1, 2, 3 and the field (scaled to one length) at 12 points of each; every arrow points into the ellipse.
Right: the orbits from eight points of the ellipse V = 3.5, which cross the smaller ellipses inward. The program
checks dV/dt = -2 V at random points, that the field points inward at the drawn points, and that V decays like
e^{-2t} along the computed orbits.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import FULL, figure, style

BOX = (-2.1, 2.1, -1.5, 1.5)
LEVELS = (0.5, 1.0, 2.0, 3.0)


def field(t, x):
    return [-x[0] - 2 * x[0] * x[1], -x[1] + x[0] ** 2]


def V(x):
    return x[0] ** 2 + 2 * x[1] ** 2


def grad(x):
    return np.array([2 * x[0], 4 * x[1]])


RNG = np.random.default_rng(10)
for p in RNG.uniform(-3, 3, size=(50, 2)):
    assert abs(grad(p) @ np.array(field(0, p)) + 2 * V(p)) < 1e-9


def ellipse(c, s):
    return np.array([math.sqrt(c) * math.cos(s), math.sqrt(c / 2) * math.sin(s)])


ARROWS = []
for c in LEVELS:
    for s in np.linspace(0, 2 * math.pi, 12, endpoint=False) + 0.13:
        p = ellipse(c, s)
        v = np.array(field(0, p))
        assert grad(p) @ v < 0
        ARROWS.append((p, p + 0.3 * v / np.linalg.norm(v)))
ORB = []
for s in np.linspace(0, 2 * math.pi, 8, endpoint=False) + 0.3:
    ts, xs = rk4(field, ellipse(3.5, s), 0.0, 4.0, 800)
    vs = xs[:, 0] ** 2 + 2 * xs[:, 1] ** 2
    assert np.max(np.abs(vs - 3.5 * np.exp(-2 * ts))) < 1e-6
    ORB.append(xs)

ALT = ("Two panels. Left: four nested ellipses about the origin, wider than tall, with short arrows on each that all "
       "point into the ellipse. Right: the same ellipses and eight curves that start on a larger ellipse and run "
       "across them into the origin.")
H_IN = 2.0


@figure("n4-lyap-level-sets", size=(FULL, H_IN), panels=2, alt=ALT)
def level_sets(a, b):
    for cv in (a, b):
        frame(cv, *BOX)
        for c in LEVELS:
            cv.path([tuple(ellipse(c, s)) for s in np.linspace(0, 2 * math.pi, 145)], color="muted",
                    width=style.GRID)
        cv.point((0, 0), r=2.0)
    for p, q in ARROWS:
        a.arrow(tuple(p), tuple(q), color="accent", width=style.CTRL)
    a.caption = "the field on the level sets"
    for o in ORB:
        draw_orbit(b, o, BOX, at=0.12, color="accent", width=style.CTRL)
    b.caption = "orbits crossing them"
