"""S14, Chapter 10, fig:mdl-opening. Two phone plans: A costs y = 4x + 50 and B costs y = x + 110 for x
gigabytes. The lines meet at (20, 130)."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

BOX = (0, 35, 0, 200)


@figure("s14-mdl-opening", size=(FULL * 0.6, 2.8), alt="A coordinate plane with gigabytes across, from 0 to 35, and cost up, from 0 to 200. The steep line of plan A starts at 50 on the cost axis. The flatter line of plan B starts at 110. They cross at the point (20, 130). Left of the crossing the line of plan A is lower; right of it the line of plan B is lower.")
def opening(c):
    M = meet(4, 50, 1, 110)
    assert M == (20, 130)
    P = plane(c, *BOX, ux=0.09, uy=0.0125, xstep=5, ystep=20, xevery=1, yevery=2, names=("gigabytes", "cost"))
    line(c, P, 4, 50, BOX, arrow="->", label="\\text{A: } y = 4x + 50", at=34, pos="right")
    line(c, P, 1, 110, BOX, color="ink", arrow="->", label="\\text{B: } y = x + 110", at=35, pos="right")
    c.path([P((20, 0)), P(M)], color="muted", width=0.6, dash="dotted")
    dot(c, P, M, label="(20, 130)", pos="above left", color="ink", check=(4, 50))
