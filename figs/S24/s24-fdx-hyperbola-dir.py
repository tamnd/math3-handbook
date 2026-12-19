"""S24, Chapter 5, fig:fdx-hyperbola-dir (04-fdx-ellipse-hyperbola.md).

The hyperbola x^2/16 - y^2/9 = 1 has e = 5/4 and the directrices x = +-16/5, between the vertices. For P = (5, 9/4),
PF2 = 9/4 and the distance to the right directrix is 5 - 16/5 = 9/5, so PF2 = e * 9/5.
"""
import math

from mhb.figlib import WIDE, figure

a, b, c0 = 4, 3, 5
e = c0 / a
P = (5.0, 2.25)
assert abs(P[0] ** 2 / 16 - P[1] ** 2 / 9 - 1) < 1e-12
assert abs(math.dist(P, (c0, 0)) - e * (P[0] - a / e)) < 1e-12

ALT = ("The hyperbola x squared over 16 minus y squared over 9 = 1 with vertices at (-4, 0) and (4, 0) and foci "
       "F1 at (-5, 0) and F2 at (5, 0). Two vertical directrices at x = -3.2 and x = 3.2, between the branches. The "
       "point P = (5, 2.25) on the right branch is joined to F2 and, by a horizontal segment, to the point "
       "Q = (3.2, 2.25) of the right directrix.")


@figure("s24-fdx-hyperbola-dir", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def hdir(cv):
    X, Y = 7.6, 3.6
    cv.axes(-X, X, -Y, Y, xticks=[-4, 4], xticklabels=["", ""], yticks=[])
    cv.label((-4, 0), "-4", pos="below right", size="footnotesize", gap=2.6)   # between a vertex and its directrix
    cv.label((4, 0), "4", pos="below left", size="footnotesize", gap=2.6)
    ts = [-1.05 + 2.1 * i / 100 for i in range(101)]
    for s in (1, -1):
        cv.curve([(s * a * math.cosh(t), b * math.sinh(t)) for t in ts])
    for x in (-a / e, a / e):
        cv.segment((x, -3.4), (x, 3.4), color="ink", width=1.2)
    cv.segment(P, (c0, 0), color="ink")
    cv.segment(P, (a / e, P[1]), color="ink")
    cv.point((-c0, 0), "F_1", pos="below", color="accent")
    cv.point((c0, 0), "F_2", pos="below right", color="accent")
    cv.point(P, "P", pos="right")
    cv.point((a / e, P[1]), "Q", pos="left")
