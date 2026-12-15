"""S14, Chapter 6, fig:tcs-graph. The lines y = -x + 6 and y = x - 2 meet at (4, 2), the solution of x + y = 6,
x - y = 2."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

L1, L2 = (-1, 6), (1, -2)
BOX = (-1, 7, -3, 7)


@figure("s14-tcs-graph", size=(FULL * 0.55, 3.0), alt="A coordinate plane from -1 to 7 across and -3 to 7 up. The line y = -x + 6 falls through (0, 6) and (6, 0). The line y = x - 2 rises through (0, -2) and (2, 0). They meet at the point (4, 2), marked with a dot.")
def graph(c):
    P = plane(c, *BOX, ux=0.38, uy=0.38)
    line(c, P, *L1, BOX, label="y = -x + 6", at=0, pos="above right")
    line(c, P, *L2, BOX, dash="dashed", label="y = x - 2", pos="right")
    q = meet(*L1, *L2)
    assert q == (4, 2) and q[0] + q[1] == 6 and q[0] - q[1] == 2
    for p in ((0, 6), (6, 0)):
        dot(c, P, p, r=1.8, check=L1)
    for p in ((0, -2), (2, 0)):
        dot(c, P, p, r=1.8, check=L2)
    dot(c, P, q, label="(4, 2)", pos="right", check=L1)
