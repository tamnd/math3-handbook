"""S24, Chapter 4, fig:con-ellipse-parts (02-con-ellipse.md).

The ellipse x^2/25 + y^2/9 = 1 with a = 5, b = 3 and c = 4: the vertices (+-5, 0) and (0, +-3), the foci (+-4, 0),
the major axis (thick) and the minor axis (drawn thinner). The triangle with the corners (0, 0), (4, 0) and (0, 3) has the hypotenuse
5 = a, which shows b^2 + c^2 = a^2.
"""
import math

from mhb.figlib import WIDE, figure

a, b, c = 5, 3, 4
assert b * b + c * c == a * a and math.dist((0, b), (c, 0)) == a

ALT = ("Axes with x from -6 to 6 and y from -4 to 4. The ellipse through (5, 0), (0, 3), (-5, 0) and (0, -3). The "
       "major axis from (-5, 0) to (5, 0) is thick, the minor axis from (0, -3) to (0, 3) is thinner. The foci are dots "
       "at (-4, 0) and (4, 0). A grey triangle joins the origin, the focus (4, 0) and the vertex (0, 3); its sides are "
       "labelled c = 4, b = 3 and a = 5.")


@figure("s24-con-ellipse-parts", size=(WIDE, 2.6), aspect="equal", alt=ALT)
def parts(cv):
    cv.axes(-6.2, 6.6, -4, 4.2, xticks=[-5, 5], yticks=[-3, 3], xticklabels=["", ""], yticklabels=["", ""])
    # the ellipse passes through each tick, so each number goes to the outer side of the curve
    for p, t, pos in (((-5, 0), "-5", "below left"), ((5, 0), "5", "below right"),
                      ((0, -3), "-3", "below left"), ((0, 3), "3", "above left")):
        cv.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    cv.curve([(a * math.cos(t / 60 * math.pi), b * math.sin(t / 60 * math.pi)) for t in range(121)])
    cv.segment((-a, 0), (a, 0), color="accent", width=2.0)
    cv.segment((0, -b), (0, b), color="ink", width=1.4)
    cv.region([(0, 0), (c, 0), (0, b)], color="muted", k=0.75, edge="muted")
    cv.label((c / 2, b / 2), "a = 5", pos="above right", size="footnotesize")
    cv.label((c / 2, 0), "c = 4", pos="above", size="footnotesize")
    cv.label((0, b / 2), "b = 3", pos="right", size="footnotesize")
    for p in ((-c, 0), (c, 0)):
        cv.point(p, color="accent", r=2.4)
    cv.label((-c, 0), "F_1", pos="above", size="footnotesize")
    cv.label((c, 0), "F_2", pos="above right", size="footnotesize")
