"""S14, Chapter 4, fig:tpt-spring. The length of a spring: (2, 14) and (5, 20) as points (w, L), the line
L = 2w + 10 through them, the slope triangle of run 3 and rise 6, and the L-intercept 10."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle

M, B = 2, 10
BOX = (0, 8, 0, 28)


@figure("s14-tpt-spring", size=(FULL * 0.55, 2.7), alt="A coordinate plane with the load w in kg across, from 0 to 8, and the length L in cm up, from 0 to 28. A line rises from the hollow dot (0, 10) through the dots (2, 14) and (5, 20). A shaded triangle between the two dots has a run of 3 and a rise of 6.")
def spring(c):
    P = plane(c, *BOX, ux=0.38, uy=0.1, ystep=2, yevery=2, names=("w", "L"))
    line(c, P, M, B, BOX, label="L = 2w + 10", at=7, pos="below right")
    assert slope_triangle(c, P, (2, 14), (5, 20)) == M
    for p in ((2, 14), (5, 20)):
        dot(c, P, p, label=f"({p[0]}, {p[1]})", pos="above left", check=(M, B), size="scriptsize")
    dot(c, P, (0, B), hollow=True, check=(M, B))
