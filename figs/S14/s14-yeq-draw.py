"""S14, Chapter 3, fig:yeq-draw. The line y = 3/4 x - 2: start at the y-intercept (0, -2), then walk 4 to the right
and 3 up, to (4, 1) and to (8, 4)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle

M, B = Fraction(3, 4), -2
BOX = (-3, 9, -3, 5)


@figure("s14-yeq-draw", size=(FULL * 0.6, 2.5), alt="A coordinate plane from -3 to 9 across and -3 to 5 up. Starting at (0, -2) on the vertical axis, two tinted steps each go 4 to the right and 3 up, reaching (4, 1) and (8, 4). A line passes through the three points.")
def draw(c):
    P = plane(c, *BOX, ux=0.3, xevery=4, yevery=2)
    line(c, P, M, B, BOX, color="muted")
    pts = [(0, -2), (4, 1), (8, 4)]
    for p, q in zip(pts, pts[1:]):
        assert slope_triangle(c, P, p, q, size="scriptsize") == M
    for p in pts:
        dot(c, P, p, check=(M, B), r=2.0)
    c.label(P((0, -2)), "(0, -2)", pos="left", size="scriptsize", gap=4)
