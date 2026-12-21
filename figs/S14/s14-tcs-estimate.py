"""S14, Chapter 6, fig:tcs-estimate. The lines y = 2x - 1 and y = -x + 3 meet at (4/3, 5/3), between the grid lines;
the nearest grid point (1, 2) is not on the first line."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, on_line, plane

L1, L2 = (2, -1), (-1, 3)
BOX = (-1, 4, -2, 5)


@figure("s14-tcs-estimate", size=(FULL * 0.5, 3.0), alt="A coordinate plane from -1 to 4 across and -2 to 5 up. The line y = 2x - 1 rises steeply and the line y = -x + 3 falls. They meet at a dot between the grid lines, at four thirds across and five thirds up. A hollow dot marks the nearby grid point (1, 2), which lies on the falling line only.")
def estimate(c):
    P = plane(c, *BOX, ux=0.55, uy=0.55)
    line(c, P, *L1, BOX, label="y = 2x - 1", pos="right")
    line(c, P, *L2, BOX, dash="dashed", label="y = -x + 3", pos="right")
    q = meet(*L1, *L2)
    assert q == (Fraction(4, 3), Fraction(5, 3))
    assert on_line((1, 2), *L2) and not on_line((1, 2), *L1)
    dot(c, P, (1, 2), hollow=True, color="ink")
    c.label(P((0.7, 2)), "(1, 2)", pos="below", size="small", gap=4.4)   # between the y-axis and the line
    dot(c, P, q, label="(\\tfrac{4}{3}, \\tfrac{5}{3})", pos="right", check=L1, size="footnotesize")
