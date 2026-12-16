"""S24, Chapter 5, fig:fdx-definition (01-fdx-parabola.md).

The parabola x^2 = 4y with the focus F = (0, 1) and the directrix y = -1. The point P = (2.5, 1.5625) is at the
distance 2.5625 from F and from the directrix: PF = PD, where D = (2.5, -1) is the foot of the perpendicular.
"""
import math

from mhb.figlib import WIDE, figure

F = (0.0, 1.0)
P = (2.5, 2.5 ** 2 / 4)
D = (2.5, -1.0)
assert abs(math.dist(P, F) - math.dist(P, D)) < 1e-12 and abs(math.dist(P, F) - 2.5625) < 1e-12

ALT = ("Axes with x from -4 to 4 and y from -1.5 to 4. The parabola x squared = 4y with its vertex at the origin. "
       "The focus F at (0, 1) and the horizontal directrix y = -1, labelled l. A point P on the parabola at about "
       "(2.5, 1.56) is joined to F and, by a vertical segment, to the point D = (2.5, -1) of the directrix. A right "
       "angle mark at D. Both segments have the length 2.5625.")


@figure("s24-fdx-definition", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def definition(c):
    c.axes(-4.2, 4.2, -1.6, 4.0, xticks=[], yticks=[], zero="")
    c.function(lambda x: x * x / 4, -4.0, 4.0, ymax=4.0)
    c.segment((-4.2, -1), (4.2, -1), color="ink", width=1.2)
    c.label((-4.2, -1), r"\ell", pos="above right")
    c.segment(P, F, color="ink")
    c.segment(P, D, color="ink")
    c.right_angle(D, P, (4, -1))
    c.point(F, "F", pos="above left", color="accent")
    c.point(P, "P", pos="above left", color="ink")
    c.point(D, "D", pos="below", color="ink")
    c.label((0, 0), "V", pos="below left", size="footnotesize")
