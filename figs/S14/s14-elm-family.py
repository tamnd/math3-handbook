"""S14, Chapter 8, fig:elm-family. The lines x + y = 10 and x - y = 4 meet at (7, 3); their sum x = 7 and their
difference y = 3 pass through the same point."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane, vline

L1 = (-1, 10)   # x + y = 10
L2 = (1, -4)    # x - y = 4
BOX = (0, 10, 0, 8)


@figure("s14-elm-family", size=(FULL * 0.55, 2.6), alt="A coordinate plane from 0 to 10 across and 0 to 8 up. The line x + y = 10 falls, and the line x - y = 4 rises. They meet at the point (7, 3). A dotted vertical line x = 7 and a dotted horizontal line y = 3 also pass through (7, 3).")
def family(c):
    P = plane(c, *BOX, ux=0.34, uy=0.34, xevery=2, yevery=2)
    line(c, P, *L1, BOX, label="x + y = 10", at=3, pos="above right")
    line(c, P, *L2, BOX, dash="dashed", label="x - y = 4", at=10, pos="above left")
    q = meet(*L1, *L2)
    assert q == (7, 3)
    vline(c, P, 7, BOX, color="ink", width=0.8, dash="dotted", label="x = 7", pos="above")
    line(c, P, 0, 3, BOX, color="ink", width=0.8, dash="dotted", label="y = 3", at=0.2, pos="above right")
    dot(c, P, q, check=L1)
    c.label(P(q), "(7, 3)", pos="below right", size="small", gap=4.4, halo=True)   # four lines meet at the dot
