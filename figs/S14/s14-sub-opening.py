"""S14, Chapter 7, fig:sub-opening. The ribbon: the lines y = 2x + 1 and x + y = 7 meet at (2, 5)."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

L1 = (2, 1)     # y = 2x + 1
L2 = (-1, 7)    # x + y = 7
BOX = (0, 7, 0, 8)


@figure("s14-sub-opening", size=(FULL * 0.55, 2.8), alt="A coordinate plane from 0 to 7 across and 0 to 8 up. The line y = 2x + 1 rises steeply from (0, 1). The line x + y = 7 falls from (0, 7) to (7, 0). The two lines meet at the point (2, 5), marked with a dot.")
def opening(c):
    P = plane(c, *BOX, ux=0.4, uy=0.4)
    line(c, P, *L1, BOX, label="y = 2x + 1", at=3.2, pos="right")
    line(c, P, *L2, BOX, dash="dashed", label="x + y = 7", at=6, pos="above right")
    q = meet(*L1, *L2)
    assert q == (2, 5) and q[0] + q[1] == 7
    dot(c, P, q, label="(2, 5)", pos="left", check=L1)
