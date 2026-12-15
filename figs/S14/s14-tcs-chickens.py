"""S14, Chapter 6, fig:tcs-chickens. Chickens and rabbits: the heads give x + y = 12, the legs give x + 2y = 17, and
the lines meet at (7, 5)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

L1 = (-1, 12)                             # x + y = 12
L2 = (Fraction(-1, 2), Fraction(17, 2))   # x + 2y = 17
BOX = (0, 14, 0, 12)


@figure("s14-tcs-chickens", size=(FULL * 0.55, 2.7), alt="A coordinate plane with the number of chickens across, from 0 to 14, and the number of rabbits up, from 0 to 12. The line x + y = 12 falls from (0, 12) to (12, 0). The line x + 2y = 17 falls more gently, from (0, 8.5). They meet at the point (7, 5), marked with a dot.")
def chickens(c):
    P = plane(c, *BOX, ux=0.28, uy=0.28, xevery=2, yevery=2)
    line(c, P, *L1, BOX, label="x + y = 12", at=1, pos="right")
    line(c, P, *L2, BOX, dash="dashed", label="x + 2y = 17", at=11, pos="above right")
    q = meet(*L1, *L2)
    assert q == (7, 5) and 2 * q[0] + 4 * q[1] == 34
    dot(c, P, q, label="(7, 5)", pos="above right", check=L1)
