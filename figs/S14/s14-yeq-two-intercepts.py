"""S14, Chapter 3, fig:yeq-two-intercepts. The line 2x + 3y = 6, that is y = -2/3 x + 2, through its intercepts
(0, 2) and (3, 0), and the third solution (6, -2)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

M, B = Fraction(-2, 3), 2
BOX = (-2, 7, -3, 4)


@figure("s14-yeq-two-intercepts", size=(FULL * 0.55, 2.3), alt="A coordinate plane from -2 to 7 across and -3 to 4 up. A line labelled 2x + 3y = 6 passes through (0, 2) on the vertical axis, (3, 0) on the horizontal axis and (6, -2), all marked.")
def two_intercepts(c):
    P = plane(c, *BOX, ux=0.34)
    line(c, P, M, B, BOX, label="2x + 3y = 6", at=1.5, pos="above right")
    for p, pos in (((0, 2), "above right"), ((3, 0), "above right"), ((6, -2), "above right")):
        assert 2 * p[0] + 3 * p[1] == 6
        dot(c, P, p, check=(M, B), label=f"({p[0]}, {p[1]})", pos=pos, size="scriptsize")
