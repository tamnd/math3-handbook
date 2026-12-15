"""S14, Chapter 4, fig:tpt-opening. Two taxi rides, 3 km for 14 and 7 km for 22, and the line y = 2x + 8 through
them, with the slope triangle of run 4 and rise 8."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle

M, B = 2, 8
BOX = (0, 12, 0, 32)


@figure("s14-tpt-opening", size=(FULL * 0.6, 2.6), alt="A coordinate plane with the distance in km across, from 0 to 12, and the price up, from 0 to 32. Two dots mark the rides (3, 14) and (7, 22). A line through them rises to the right. A shaded right triangle between the dots has a run of 4 and a rise of 8.")
def opening(c):
    P = plane(c, *BOX, ux=0.3, uy=0.09, ystep=4, xevery=3, yevery=2)
    line(c, P, M, B, BOX, label="y = 2x + 8", at=10, pos="below right")
    assert slope_triangle(c, P, (3, 14), (7, 22)) == M
    for p in ((3, 14), (7, 22)):
        dot(c, P, p, label=f"({p[0]}, {p[1]})", pos="above left", check=(M, B), size="scriptsize")
