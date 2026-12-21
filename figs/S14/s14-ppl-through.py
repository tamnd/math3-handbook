"""S14, Chapter 5, fig:ppl-through. The line y = 2x - 1 and the point P = (7, 3); the parallel y = 2x - 11 through P
(dashed), and the perpendicular y = -1/2 x + 13/2 through P, which meets the line at (3, 5)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import LINE, dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = 2, -1
PT = (7, 3)
BOX = (-1, 9, -2, 8)


@figure("s14-ppl-through", size=(FULL * 0.6, 3.1), alt="A coordinate plane from -1 to 9 across and -2 to 8 up. The line y = 2x - 1 rises steeply on the left. A dashed line parallel to it, y = 2x - 11, passes through the point P = (7, 3). A third line through P falls gently and meets the first line at (3, 5), where a square mark shows a right angle. The segment from P to (3, 5) is drawn thick.")
def through(c):
    P = plane(halo(c), *BOX, ux=0.36, uy=0.36)
    mp = Fraction(-1, M)
    bpar, bperp = PT[1] - M * PT[0], PT[1] - mp * PT[0]
    assert bpar == -11 and bperp == Fraction(13, 2)
    line(c, P, M, B, BOX, label="y = 2x - 1", pos="right")
    line(c, P, M, bpar, BOX, dash="dashed", label="y = 2x - 11", pos="left")
    line(c, P, mp, bperp, BOX, color="ink", width=0.8)
    F = meet(M, B, mp, bperp)
    assert F == (3, 5)
    c.path([P(PT), P(F)], color="ink", width=LINE * 1.6)
    c.right_angle(P(F), P((F[0] + 1, F[1] + M)), P(PT))
    dot(c, P, PT, label="P = (7, 3)", pos=15, check=(mp, bperp))
    dot(c, P, F, label="(3, 5)", pos=200, check=(M, B))
