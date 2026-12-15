"""N2, Chapter 13, fig:green-rectangle.

The rectangle R = [a, b] x [c, d], drawn as [0, 4] x [0, 2.4], and its positively oriented boundary with one arrow on
each side. A vertical strip at x = 2.6 meets the bottom side at (x, c) and the top side at (x, d).

The method: the program checks that the four arrows go around R counterclockwise (the signed area of the boundary
is positive), and for a sample P(x, y) = sin(xy) + y^2 that P(x, d) - P(x, c) equals the integral of P_y over the
strip, by the midpoint rule.
"""

import math

from mhb.figlib import figure

A, B, C, D = 0.0, 4.0, 0.0, 2.4
X = 2.6
W = 0.16
CORNERS = [(A, C), (B, C), (B, D), (A, D)]
SIGNED = sum(CORNERS[k][0] * CORNERS[(k + 1) % 4][1] - CORNERS[(k + 1) % 4][0] * CORNERS[k][1] for k in range(4)) / 2
assert abs(SIGNED - (B - A) * (D - C)) < 1e-12 and A < X - W / 2 and X + W / 2 < B


def p(x, y):
    return math.sin(x * y) + y * y


def py(x, y):
    return x * math.cos(x * y) + 2 * y


N = 20000
H = (D - C) / N
MID = sum(py(X, C + (k + 0.5) * H) for k in range(N)) * H
assert abs(MID - (p(X, D) - p(X, C))) < 1e-6
ALT = ("A rectangle R with corners a and b marked below its bottom side and c and d to the left of its left side. "
       "One arrow on each side shows the boundary running counterclockwise: right along the bottom, up the right "
       "side, left along the top and down the left side. A thin vertical shaded strip at x joins the point (x, c) on "
       "the bottom side to the point (x, d) on the top side.")


@figure("n2-green-rectangle", size=(3.4, 2.2), alt=ALT)
def rectangle(c):
    c.region(CORNERS, color="accent", k=0.92)
    c.polygon(CORNERS, color="accent", width=1.2)
    for k in range(4):
        p0, p1 = CORNERS[k], CORNERS[(k + 1) % 4]
        u = (0.42 * p0[0] + 0.58 * p1[0], 0.42 * p0[1] + 0.58 * p1[1])
        v = (0.4 * p0[0] + 0.6 * p1[0], 0.4 * p0[1] + 0.6 * p1[1])
        c.arrow(u, v, color="accent", width=1.2)
    c.region([(X - W / 2, C), (X + W / 2, C), (X + W / 2, D), (X - W / 2, D)], color="ink", k=0.75)
    c.segment((X, C), (X, D), color="ink", width=0.6, dash="dashed")
    c.point((X, C), r"(x, c)", pos="below")
    c.point((X, D), r"(x, d)", pos="above")
    c.label((A, C), "a", pos="below")
    c.label((B, C), "b", pos="below")
    c.label((A, C), "c", pos="left")
    c.label((A, D), "d", pos="left")
    c.label((1.2, 1.2), "R", pos="center")
