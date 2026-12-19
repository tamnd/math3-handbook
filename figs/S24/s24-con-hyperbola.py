"""S24, Chapter 4, fig:con-hyperbola (03-con-hyperbola.md).

The hyperbola x^2/4 - y^2/(9/4) = 1 with a = 2, b = 3/2 and c = 5/2: the two branches, the vertices (+-2, 0), the
foci (+-5/2, 0), the asymptotes y = +-(3/4) x and the box with the corners (+-a, +-b) whose diagonals they are.
A point P on the right branch has PF1 - PF2 = 2a = 4.
"""
import math

from mhb.figlib import WIDE, figure

a, b = 2.0, 1.5
c = math.hypot(a, b)
assert c == 2.5
P = (a * math.cosh(0.9), b * math.sinh(0.9))
assert abs(math.dist(P, (-c, 0)) - math.dist(P, (c, 0)) - 2 * a) < 1e-12

ALT = ("Axes with x from -6 to 6 and y from -3.5 to 3.5. A hyperbola with two branches opening left and right, "
       "with vertices at (-2, 0) and (2, 0). Dashed asymptotes y = 0.75x and y = -0.75x through the origin pass "
       "through the corners of a dashed box from (-2, -1.5) to (2, 1.5). The foci are dots at (-2.5, 0) and (2.5, 0). "
       "A point P on the upper right branch is joined to both foci.")


@figure("s24-con-hyperbola", size=(WIDE, 2.8), aspect="equal", alt=ALT)
def hyperbola(cv):
    X, Y = 6, 3.5
    cv.axes(-X, X, -Y, Y, xticks=[], yticks=[], zero="")
    cv.label((0, 0), "0", pos=-64, size="footnotesize", gap=5)   # between the axis and an asymptote
    cv.polygon([(-a, -b), (a, -b), (a, b), (-a, b)], color="muted", dash="dashed")
    for s in (1, -1):
        cv.segment((-Y / 0.75, -s * Y), (Y / 0.75, s * Y), color="muted", dash="dashed")
    ts = [-1.6 + 3.2 * i / 100 for i in range(101)]
    for s in (1, -1):
        cv.curve([(s * a * math.cosh(t), b * math.sinh(t)) for t in ts])
    cv.segment((-c, 0), P, color="ink")
    cv.segment((c, 0), P, color="ink")
    cv.point((-c, 0), "F_1", pos="below left", color="accent")
    cv.point((c, 0), "F_2", pos="below right", color="accent")
    cv.point(P, "P", pos="right", color="ink")
    cv.label((a, b), "(a, b)", pos="above left", size="footnotesize")
