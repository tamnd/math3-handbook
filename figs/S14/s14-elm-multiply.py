"""S14, Chapter 8, fig:elm-multiply. The lines x + 2y = 7 and 3x - y = 7 meet at (3, 2); twice the second plus the
first is 7x = 21, the vertical line x = 3 through the same point."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane, vline

L1 = (Fraction(-1, 2), Fraction(7, 2))   # x + 2y = 7
L2 = (3, -7)                             # 3x - y = 7
BOX = (0, 7, -1, 5)


@figure("s14-elm-multiply", size=(FULL * 0.55, 2.5), alt="A coordinate plane from 0 to 7 across and -1 to 5 up. The line x + 2y = 7 falls gently from (0, 3.5). The line 3x - y = 7 rises steeply. They meet at the point (3, 2). A dotted vertical line, x = 3, passes through the same point.")
def multiply(c):
    P = plane(c, *BOX, ux=0.4, uy=0.4)
    line(c, P, *L1, BOX, label="x + 2y = 7", at=Fraction(1, 2), pos="above right")
    line(c, P, *L2, BOX, dash="dashed", label="3x - y = 7", at=4, pos="right")
    q = meet(*L1, *L2)
    assert q == (3, 2) and 2 * (3 * q[0] - q[1]) + (q[0] + 2 * q[1]) == 21 and 7 * q[0] == 21
    vline(c, P, 3, BOX, color="ink", width=0.8, dash="dotted", label="7x = 21", pos="above")
    dot(c, P, q, label="(3, 2)", pos="right", check=L1)
