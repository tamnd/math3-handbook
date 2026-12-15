"""S14, Chapter 3, fig:yeq-opening. The height of a candle, y = -2t + 20, from t = 0 to t = 10: the line meets the
vertical axis at 20 and the horizontal axis at 10."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

M, B = -2, 20
BOX = (0, 12, 0, 22)


@figure("s14-yeq-opening", size=(FULL * 0.6, 2.4), alt="A graph with hours across from 0 to 12 and cm up from 0 to 22. A solid segment falls from (0, 20) on the vertical axis to (10, 0) on the horizontal axis. Both end points are marked and labelled.")
def opening(c):
    P = plane(c, *BOX, ux=0.24, uy=0.09, xstep=1, ystep=2, xevery=2, yevery=2, names=("hours", "cm"))
    line(c, P, M, B, (0, 10, 0, 22), arrow="")
    dot(c, P, (0, 20), check=(M, B), label="(0, 20)", pos="right")
    dot(c, P, (10, 0), check=(M, B), label="(10, 0)", pos="above right")
