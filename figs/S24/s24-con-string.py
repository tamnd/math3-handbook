"""S24, Chapter 4, fig:con-string (02-con-ellipse.md).

The gardener's ellipse: two pins F1 = (-c, 0) and F2 = (c, 0) with
c = sqrt 5. The ends of a string of length 6 are tied to the pins, and a pencil P keeps the string tight, so PF1 + PF2 = 6, and it draws the ellipse x^2/9 + y^2/4 = 1.
"""
import math

from mhb.figlib import WIDE, figure

a, b = 3.0, 2.0
c = math.sqrt(a * a - b * b)
P = (a * math.cos(1.0), b * math.sin(1.0))
d1 = math.dist(P, (-c, 0))
d2 = math.dist(P, (c, 0))
assert abs(d1 + d2 - 2 * a) < 1e-12

ALT = ("An ellipse, wider than tall, from x = -3 to 3 and y = -2 to 2. Two pins F1 and F2 on the x-axis at about "
       "minus 2.24 and 2.24. A pencil point P on the ellipse up and to the right, joined to both pins by straight "
       "pieces of string. The label says PF1 + PF2 = 6.")


@figure("s24-con-string", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def string(cv):
    cv.axes(-3.6, 3.8, -2.4, 2.5, xticks=(), yticks=(), zero="")
    cv.curve([(a * math.cos(t / 60 * math.pi), b * math.sin(t / 60 * math.pi)) for t in range(121)])
    cv.segment((-c, 0), P, color="ink", width=1.2)
    cv.segment((c, 0), P, color="ink", width=1.2)
    cv.point((-c, 0), "F_1", pos="below", color="ink")
    cv.point((c, 0), "F_2", pos="below", color="ink")
    cv.point(P, "P", pos="above right", color="accent")
    cv.label((4.0, 1.6), r"PF_1 + PF_2 = 6", pos="right", size="footnotesize")
