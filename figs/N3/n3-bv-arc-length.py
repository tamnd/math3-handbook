"""N3, Chapter 12, fig:bv-arc-length.

The spiral gamma(t) = (1 + t/4)(cos t, sin t) for t in [0, 3] with the inscribed polygon of the partition of step
0.6. For the side from gamma(0.6) to gamma(1.2), the horizontal change |Delta gamma_1| and the vertical change
|Delta gamma_2| are drawn as the legs of a right triangle. The side is at least as long as each leg and at most as
long as their sum.

The method: the program computes the vertices, checks the two inequalities for every side, and checks that the
polygon is shorter than the curve and longer than 0.98 of the length at a fine partition.
"""

import math

from mhb.figlib import FULL, figure


def gam(t):
    r = 1 + t / 4
    return (r * math.cos(t), r * math.sin(t))


TS = [0.6 * i for i in range(6)]
V = [gam(t) for t in TS]


def length(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


for i in range(5):
    dx, dy = abs(V[i + 1][0] - V[i][0]), abs(V[i + 1][1] - V[i][1])
    d = math.hypot(dx, dy)
    assert max(dx, dy) <= d <= dx + dy
FINE = [gam(3 * i / 20000) for i in range(20001)]
assert length(V) < length(FINE) and length(V) > 0.98 * length(FINE)
P, Q = V[1], V[2]
CORNER = (Q[0], P[1])
ALT = ("A spiral arc in the upper half plane, from (1, 0) around to the left, with an inscribed polygon of five sides. "
       "One side has dashed horizontal and vertical legs drawn below it, forming a right triangle, labelled with "
       "the changes in the first and the second coordinate.")


@figure("n3-bv-arc-length", size=(FULL * 0.8, 2.3), aspect="equal", alt=ALT)
def arc_length(a):
    a.axes(-2.0, 1.5, -0.15, 1.7, xlabel="", ylabel="", xticks=[], yticks=[], zero="")
    a.curve(FINE[::40] + [FINE[-1]], color="series1", width=1.2)
    a.polyline(V, color="series2", width=0.9)
    for p in V:
        a.point(p, r=1.2, color="series2")
    a.segment(P, CORNER, color="muted", width=0.7, dash="dashed")
    a.segment(CORNER, Q, color="muted", width=0.7, dash="dashed")
    a.right_angle(CORNER, P, Q)
    a.label(((P[0] + CORNER[0]) / 2, P[1]), r"|\Delta\gamma_1|", pos="below", size="scriptsize")
    a.label((CORNER[0], (P[1] + Q[1]) / 2), r"|\Delta\gamma_2|", pos="left", size="scriptsize")
    a.label(V[0], r"\gamma(0)", pos="below right", size="scriptsize")
    a.label(V[-1], r"\gamma(3)", pos="below", size="scriptsize")
