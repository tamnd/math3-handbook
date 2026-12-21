"""S14, Chapter 4, fig:tpt-point-slope. The line through (2, 1) with the slope 3/2, that is y = 3/2 x - 2, a
general point (x, y) drawn at (6, 7), and the slope triangle with the run x - 2 and the rise y - 1."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle

M, B = Fraction(3, 2), -2
BOX = (-2, 8, -4, 10)


@figure("s14-tpt-point-slope", size=(FULL * 0.6, 2.8), alt="A coordinate plane from -2 to 8 across and -4 to 10 up. A line rises through the point (2, 1) and a point labelled (x, y). A shaded right triangle between them has the horizontal side labelled x - 2 and the vertical side labelled y - 1.")
def point_slope(c):
    P = plane(c, *BOX, ux=0.3, xevery=2, yevery=2)
    line(c, P, M, B, BOX)
    assert slope_triangle(c, P, (2, 1), (6, 7), run="x - 2", rise="y - 1") == M
    dot(c, P, (2, 1), check=(M, B))
    c.label(P((1.25, 1)), "(2, 1)", pos="above", size="small", gap=4)   # between the y-axis and the line
    dot(c, P, (6, 7), label="(x, y)", pos="above left", check=(M, B))
