"""S14, Chapter 7, fig:sub-fractions. The lines 2x + 3y = 12 and 5x - 4y = 7 meet at (3, 2)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

L1 = (Fraction(-2, 3), 4)                  # 2x + 3y = 12
L2 = (Fraction(5, 4), Fraction(-7, 4))     # 5x - 4y = 7
BOX = (-1, 7, -2, 5)


@figure("s14-sub-fractions", size=(FULL * 0.55, 2.6), alt="A coordinate plane from -1 to 7 across and -2 to 5 up. The line 2x + 3y = 12 falls gently from (0, 4) to (6, 0). The line 5x - 4y = 7 rises from below the x-axis. The two lines meet at the point (3, 2), marked with a dot.")
def fractions_fig(c):
    P = plane(halo(c), *BOX, ux=0.4, uy=0.4)
    line(c, P, *L1, BOX, label="2x + 3y = 12", at=0.3, pos="above right")
    line(c, P, *L2, BOX, dash="dashed", label="5x - 4y = 7", at=5.4, pos="right")
    q = meet(*L1, *L2)
    assert q == (3, 2) and 2 * q[0] + 3 * q[1] == 12 and 5 * q[0] - 4 * q[1] == 7
    dot(c, P, q, label="(3, 2)", pos="right", check=L1)
