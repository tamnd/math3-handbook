"""F1, Chapter 10, fig:interval-to-line. A bijection from the interval (-1, 1) onto the line, by projection.

The interval (-1, 1) lies at height 1, as a diameter of the circle with centre C = (0, 1) and radius 1. A point s of
the interval drops to the point P = (s, 1 - sqrt(1 - s^2)) of the lower half circle, and the ray from C through P meets
the line y = 0 at X = s / sqrt(1 - s^2). The method: the program computes P and X for five points s, checks that P is
on the circle, that C, P and X lie on one line, and that X is increasing in s (so the map is injective); the inverse
X -> X / sqrt(1 + X^2) checks that each X is hit.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

C = np.array([0.0, 1.0])
S = [-0.8, -0.45, 0.0, 0.45, 0.8]


def drop(s):
    return np.array([s, 1.0 - math.sqrt(1.0 - s * s)])


def proj(s):
    return s / math.sqrt(1.0 - s * s)


xs = [proj(s) for s in S]
for s, x in zip(S, xs):
    p = drop(s)
    assert abs(np.linalg.norm(p - C) - 1.0) < 1e-12                       # P is on the circle
    v, w = p - C, np.array([x, 0.0]) - C
    assert abs(v[0] * w[1] - v[1] * w[0]) < 1e-12                          # C, P, X on one line
    assert abs(x / math.sqrt(1 + x * x) - s) < 1e-12                       # the inverse gives s back
assert all(a < b for a, b in zip(xs, xs[1:]))

ALT = ("A horizontal segment from -1 to 1 at height 1, with the lower half of a circle hanging below it and touching "
       "the number line at 0. Five points of the segment drop down to the half circle; rays from the centre of the "
       "circle through these points meet the number line, the outer rays far from 0.")


@figure("f1-interval-to-line", size=(WIDE, 1.9), alt=ALT)
def picture(c):
    c.view(-3.0, 3.0, -0.45, 1.3)
    c.segment((-3.0, 0.0), (3.0, 0.0), color="ink", width=style.AXIS, arrow="<->")
    for t in range(-2, 3):
        c.tick((t, 0.0))
        c.label((t, 0.0), str(t), pos="below", gap=3.0)
    ts = np.linspace(math.pi, 2 * math.pi, 120)
    c.path([C + np.array([math.cos(t), math.sin(t)]) for t in ts], color="muted", width=style.CONSTR)
    c.segment((-1.0, 1.0), (1.0, 1.0), color="accent", width=style.CURVE)
    c.point((-1.0, 1.0), hollow=True, color="accent")
    c.point((1.0, 1.0), hollow=True, color="accent")
    c.point(C, color="ink")
    c.label(C, "C", pos="above")
    for s, x in zip(S, xs):
        p = drop(s)
        c.segment((s, 1.0), p, color="muted", width=style.CTRL, dash="dashed")
        far = C + 1.0 * (np.array([x, 0.0]) - C)
        c.segment(C, far, color="ink", width=style.CONSTR)
        c.point(p, r=1.3)
        c.point((x, 0.0), color="accent", r=1.5)
    c.point((0.8, 1.0), color="accent", r=1.5)
    c.label((0.8, 1.0), "s", pos="above")
    c.label(drop(0.8), "P", pos="right")
