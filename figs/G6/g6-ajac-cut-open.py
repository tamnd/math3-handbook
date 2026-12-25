"""G6, Chapter 7, fig:ajac-cut-open. Four sides of the cut surface, with two pairs of points that are glued.

The sides a_i, b_i, a_i^-1, b_i^-1 are four sides of a regular octagon, with the interior above them, and the other
sides are left out. The point x at 0.4 of a_i is glued to the point x' of a_i^-1, and y at 0.55 of b_i to y' of b_i^-1.
The arrows on a_i^-1 and b_i^-1 point against the boundary direction. The accent lines go inside P from x to x' and from
y to y'; the program checks that each lies inside the octagon.
"""

import math

from mhb.figlib import FULL, figure

P = [(math.cos(math.radians(-180 + 45 * k)), math.sin(math.radians(-180 + 45 * k))) for k in range(5)]


def on(k, t):
    p, q = P[k], P[k + 1]
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


SX, SY = 0.4, 0.55
X, X1, Y, Y1 = on(0, SX), on(2, 1 - SX), on(1, SY), on(3, 1 - SY)


def bow(p, q, h):
    m = ((p[0] + q[0]) / 2 - h * (q[1] - p[1]), (p[1] + q[1]) / 2 + h * (q[0] - p[0]))
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (j / 60 for j in range(61))]


XX, YY = bow(X, X1, 0.12), bow(Y, Y1, 0.3)
for curve in (XX, YY):
    for x, y in curve[1:-1]:
        for k in range(4):
            (x0, y0), (x1, y1) = P[k], P[k + 1]
            assert (x1 - x0) * (y - y0) - (y1 - y0) * (x - x0) > 0

ALT = ("The lower half of an octagon. Its four sides from left to right are marked a i, b i, a i inverse and b i "
       "inverse. A solid arrow inside goes from x on a i to x prime on a i inverse, marked plus B i of theta. A "
       "dashed arrow goes from y on b i to y prime on b i inverse, marked minus A i of theta.")


@figure("g6-ajac-cut-open", size=(FULL * 0.62, 2.0), alt=ALT)
def plot(c):
    c.region(P + [(1, 0.34), (-1, 0.34)], color="muted", k=0.9)
    names = ("a_i", "b_i", "a_i^{-1}", "b_i^{-1}")
    for k in range(4):
        c.segment(P[k], P[k + 1], color="ink", width=1.1)
        s, e = (0.72, 0.8) if k < 2 else (0.28, 0.2)
        c.path([on(k, s), on(k, e)], color="ink", width=1.1, arrow="->")
        c.label(on(k, 0.76 if k < 2 else 0.24), names[k], pos=-157.5 + 45 * k, gap=5)
    for p in (P[0], P[4]):
        c.path([p, (p[0], p[1] + 0.16)], color="ink", width=1.1)
        c.path([(p[0], p[1] + 0.16), (p[0], p[1] + 0.34)], color="ink", width=1.1, dash="dotted")
    for p in P:
        c.point(p, r=1.4)
    c.path(XX, color="accent", width=1.0, arrow="->")
    c.path(YY, color="accent", width=1.0, dash="dashed", arrow="->")
    c.point(X, "x", pos=-157.5)
    c.point(X1, "x'", pos=-67.5)
    c.point(Y, "y", pos=-112.5)
    c.point(Y1, "y'", pos=-22.5)
    c.label(XX[12], r"+B_i(\theta)", pos="above", color="accent", size="footnotesize", gap=3)
    c.label(YY[38], r"-A_i(\theta)", pos="above", color="accent", size="footnotesize", gap=4)
    c.label((-0.08, 0.2), "P", pos="center")
