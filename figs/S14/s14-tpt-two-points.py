"""S14, Chapter 4, fig:tpt-two-points. The line y = 3x - 1 through (1, 2) and (3, 8), with the slope triangle of
run 2 and rise 6, and the y-intercept -1."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = 3, -1
BOX = (-2, 4, -4, 10)


@figure("s14-tpt-two-points", size=(FULL * 0.55, 3.0), alt="A coordinate plane from -2 to 4 across and -4 to 10 up. A steep line rises through the dots (1, 2) and (3, 8). A shaded right triangle between them has a run of 2 and a rise of 6. A hollow dot marks where the line crosses the vertical axis, at -1.")
def two_points(c):
    P = plane(halo(c), *BOX, ux=0.42, uy=0.21, yevery=2)
    line(c, P, M, B, BOX, label="y = 3x - 1", at=3.4, pos="right")
    assert slope_triangle(c, P, (1, 2), (3, 8)) == M
    for p in ((1, 2), (3, 8)):
        dot(c, P, p, label=f"({p[0]}, {p[1]})", pos="above left", check=(M, B), size="scriptsize")
    dot(c, P, (0, B), hollow=True, check=(M, B))
