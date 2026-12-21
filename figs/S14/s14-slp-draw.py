"""S14, Chapter 2, fig:slp-draw. The line through (-3, 4) with the slope -2/3: three walks of 3 to the right and
2 down reach (0, 2), (3, 0) and (6, -2)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = Fraction(-2, 3), 2
BOX = (-6, 7, -4, 6)


@figure("s14-slp-draw", size=(FULL * 0.62, 2.5), alt="A coordinate plane from -5 to 7 across and -3 to 6 up. Starting at (-3, 4), three dashed walks each go 3 to the right and 2 down, reaching (0, 2), (3, 0) and (6, -2). A line passes through all four points.")
def draw(c):
    P = plane(halo(c), *BOX, ux=0.3, yevery=2, xevery=2)
    line(c, P, M, B, BOX, color="muted")
    pts = [(-3, 4), (0, 2), (3, 0), (6, -2)]
    for p, q in zip(pts, pts[1:]):
        assert slope_triangle(c, P, p, q, size="scriptsize") == M
    for p in pts:
        dot(c, P, p, check=(M, B), r=2.0)
    dot(c, P, pts[0], check=(M, B), r=2.0, label="(-3, 4)", pos="left", size="scriptsize")
