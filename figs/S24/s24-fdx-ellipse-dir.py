"""S24, Chapter 5, fig:fdx-ellipse-dir (04-fdx-ellipse-hyperbola.md).

The ellipse x^2/25 + y^2/9 = 1 has e = 4/5 and the directrices x = +-25/4. For P = (3, 12/5), PF2 = 13/5 and the
distance from P to the right directrix is 25/4 - 3 = 13/4, so PF2 = e * 13/4.
"""
import math

from mhb.figlib import WIDE, figure

a, b, c0 = 5, 3, 4
e = c0 / a
P = (3.0, 2.4)
assert abs(P[0] ** 2 / 25 + P[1] ** 2 / 9 - 1) < 1e-12
assert abs(math.dist(P, (c0, 0)) - e * (a / e - P[0])) < 1e-12

ALT = ("The ellipse x squared over 25 plus y squared over 9 = 1 with the foci F1 at (-4, 0) and F2 at (4, 0). Two "
       "vertical directrices at x = -6.25 and x = 6.25, outside the ellipse. The point P = (3, 2.4) is joined to F2 "
       "and, by a horizontal segment, to the point Q = (6.25, 2.4) of the right directrix. PF2 = 2.6 and PQ = 3.25.")


@figure("s24-fdx-ellipse-dir", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def edir(cv):
    cv.axes(-7.2, 7.4, -3.6, 3.6, xticks=[-5, 5], xticklabels=["", ""], yticks=[])
    cv.label((-5, 0), "-5", pos="below left", size="footnotesize", gap=2.6)   # outside the ellipse
    cv.label((5, 0), "5", pos="below right", size="footnotesize", gap=2.6)
    cv.curve([(a * math.cos(s / 60 * math.pi), b * math.sin(s / 60 * math.pi)) for s in range(121)])
    for x in (-a / e, a / e):
        cv.segment((x, -3.4), (x, 3.4), color="ink", width=1.2)
    cv.segment(P, (c0, 0), color="ink")
    cv.segment(P, (a / e, P[1]), color="ink")
    cv.point((-c0, 0), "F_1", pos="below", color="accent")
    cv.point((c0, 0), "F_2", pos="below", color="accent")
    cv.point(P, "P", pos="above right")
    cv.point((a / e, P[1]), "Q", pos="right")
    cv.label((a / e, 3.4), "x = 25/4", pos="above", size="footnotesize")
    cv.label((-a / e, 3.4), "x = -25/4", pos="above", size="footnotesize")
