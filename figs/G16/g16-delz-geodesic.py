"""G16, Chapter 7, fig:delz-geodesic. A path with a bend in a convex cone, and a shortest path in a set with a dent.

The program asserts that the segment in the cone is shorter than the path with the bend. In the set with the dent it
asserts that the segment from p to q leaves the set, that the path through the corner e stays in it, and that no path
p, m, q with one bend at a point m of a fine grid in the set is shorter.
"""

import math

import numpy as np

from mhb.figlib import figure, style

CONE = np.array([(0.0, 0.0), (3.2, 0.5), (3.2, 2.5), (1.0, 2.5)])
P, M, Q = np.array([0.95, 0.75]), np.array([1.75, 2.1]), np.array([2.75, 1.0])
SET = np.array([(0.0, 0.0), (3.2, 0.0), (3.2, 2.4), (1.6, 1.0), (0.0, 2.4)])
E, P2, Q2 = SET[3], np.array([0.35, 1.45]), np.array([2.85, 1.45])
dist = lambda *p: sum(math.dist(u, v) for u, v in zip(p, p[1:]))
cross = lambda u, v: u[0] * v[1] - u[1] * v[0]


def in_cone(p):
    return cross(CONE[1], p) >= 0 and cross(p, CONE[3]) >= 0


def in_set(p):
    top = 2.4 - 0.875 * min(p[0], 3.2 - p[0])
    return -1e-12 <= p[0] <= 3.2 + 1e-12 and -1e-12 <= p[1] <= top + 1e-9


inside = lambda f, u, v: all(f(u + t * (v - u)) for t in np.linspace(0, 1, 201))
assert inside(in_cone, P, Q) and inside(in_cone, P, M) and inside(in_cone, M, Q)
assert dist(P, Q) < dist(P, M, Q)
assert not inside(in_set, P2, Q2) and inside(in_set, P2, E) and inside(in_set, E, Q2)
for x in np.linspace(0.02, 3.18, 80):
    for y in np.linspace(0.0, 2.4, 80):
        m = np.array([x, y])
        if dist(P2, m, Q2) < dist(P2, E, Q2) - 1e-9:
            assert not (inside(in_set, P2, m) and inside(in_set, m, Q2))

ALT = ("Two panels. On the left a shaded cone with its corner at the lower left, and in it a blue segment between two "
       "black dots and a dashed orange path with one bend above it. On the right a shaded set with a dent at the top, "
       "and a blue path from p to q that bends at the corner e of the dent.")


@figure("g16-delz-geodesic", size=(5.0, 2.3), panels=2, alt=ALT)
def draw(a, b):
    a.region(CONE, color="series3", k=0.85)
    a.path([CONE[1], CONE[0], CONE[3]], color="ink", width=style.VECTOR)
    a.path([P, M, Q], color="series2", width=1.4, dash="dashed")
    a.segment(P, Q, color="series1", width=1.6)
    b.region(SET, color="series3", k=0.85)
    b.path(SET, color="ink", width=style.VECTOR, closed=True)
    b.path([P2, E, Q2], color="series1", width=1.6)
    for c, p, q in ((a, P, Q), (b, P2, Q2)):
        c.point(p, color="ink", r=2.2)
        c.point(q, color="ink", r=2.2)
        c.label(p, "p", pos="below", size="footnotesize")
        c.label(q, "q", pos="below", size="footnotesize")
        c.view(-0.1, 3.3, -0.15, 2.55)
    b.point(E, color="series2", r=2.4)
    b.label(E, "e", pos="below", size="footnotesize", color="series2")
    a.caption = "a convex cone"
    b.caption = "a set with a dent"
