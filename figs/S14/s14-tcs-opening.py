"""S14, Chapter 6, fig:tcs-opening. Mai's coins: the lines x + y = 10 and 2x + 5y = 32 meet at (6, 4)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

L1 = (-1, 10)                              # x + y = 10
L2 = (Fraction(-2, 5), Fraction(32, 5))    # 2x + 5y = 32
BOX = (0, 12, 0, 11)


@figure("s14-tcs-opening", size=(FULL * 0.6, 2.9), alt="A coordinate plane from 0 to 12 across and 0 to 11 up. The line x + y = 10 falls from (0, 10) to (10, 0). The line 2x + 5y = 32 falls more gently, from (0, 6.4) toward the right. The two lines meet at the point (6, 4), marked with a dot.")
def opening(c):
    P = plane(c, *BOX, ux=0.32, uy=0.32, xevery=2, yevery=2)
    line(c, P, *L1, BOX, label="x + y = 10", at=1, pos="right")
    line(c, P, *L2, BOX, dash="dashed", label="2x + 5y = 32", at=9, pos="above right")
    q = meet(*L1, *L2)
    assert q == (6, 4) and q[0] + q[1] == 10 and 2 * q[0] + 5 * q[1] == 32
    dot(c, P, q, label="(6, 4)", pos="above right", check=L1)
