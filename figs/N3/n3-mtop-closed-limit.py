"""N3, Chapter 2, fig:mtop-closed-limit.

A closed set F of the plane: a region with its edge, drawn solid. A sequence x_n of points of F converges to a point x
of the edge, which lies in F. A point y outside F has a ball about it that misses F.

The method: F is the set of the points with rho <= R(t) = 1.2 + 0.25 cos 2t - 0.1 sin 3t in polar form. The points
x_n = x + (c - x)/(n + 1) approach x along the segment to an interior point c. The program checks that each x_n lies
in F, that x lies on the edge, and that the ball about y misses each sample point of the edge and lies outside F.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def R(t):
    return 1.2 + 0.25 * math.cos(2 * t) - 0.1 * math.sin(3 * t)


EDGE = np.array([(R(t) * math.cos(t), R(t) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 721)])


def in_f(p):
    return math.hypot(*p) <= R(math.atan2(p[1], p[0])) + 1e-12


t0 = 0.35
X = np.array([R(t0) * math.cos(t0), R(t0) * math.sin(t0)])
C = np.array([-0.2, -0.3])
XN = [X + (C - X) / (n + 1) for n in range(1, 9)]
assert all(in_f(p) for p in XN) and in_f(X)
assert abs(math.hypot(*X) - R(t0)) < 1e-12
Y = np.array([1.75, -1.0])
ry = 0.8 * float(np.min(np.linalg.norm(EDGE - Y, axis=1)))
assert not in_f(Y)
for a in np.linspace(0, 2 * math.pi, 180):
    assert not in_f(Y + ry * np.array([math.cos(a), math.sin(a)]))
ALT = ("A shaded rounded region labelled F with a solid edge. A row of dots x_1, x_2, ... runs from inside F towards "
       "a point x on the right part of the edge, and crowds near x. Outside F, at the lower right, a point y has a "
       "dashed circle about it that does not meet F.")


@figure("n3-mtop-closed-limit", size=(FULL, 2.4), alt=ALT)
def closed(c):
    c.view(-1.5, 2.4, -1.5, 1.3)
    c.region([tuple(p) for p in EDGE])
    c.path([tuple(p) for p in EDGE], color="accent", width=1.0, closed=True)
    for p in XN:
        c.point(tuple(p), color="ink", r=1.2)
    c.label(tuple(XN[0]), "x_1", pos="below left", size="footnotesize")
    c.label(tuple(XN[1]), "x_2", pos="below", size="footnotesize")
    c.point(tuple(X), "x", pos="above right", color="accent", r=1.8)
    c.circle(tuple(Y), ry, color="muted", width=0.6, dash="dashed")
    c.point(tuple(Y), "y", pos="right")
    c.label((-0.6, 0.4), "F", pos="center")
