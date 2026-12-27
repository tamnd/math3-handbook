"""S14, Chapter 2, fig:slp-graph-line. The graph of y = 1/2 x + 1 with two slope triangles from A = (0, 1): to
B = (1, 3/2), run 1 and rise 1/2, and to C = (4, 3), run 4 and rise 2."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane, slope_triangle
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = Fraction(1, 2), 1
BOX = (-2, 5, -1, 4)


@figure("s14-slp-graph-line", size=(FULL * 0.65, 2.6), alt="A coordinate plane from -2 to 5 across and -1 to 4 up, with the line y = 1/2 x + 1. From A = (0, 1) a small tinted triangle reaches B = (1, 3/2) with the run 1 and the rise 1/2, and a larger tinted triangle with the same corner A reaches C = (4, 3) with the run 4 and the rise 2.")
def graph_line(c):
    P = plane(halo(c), *BOX, ux=0.48)
    line(c, P, M, B, BOX, label=r"y = \tfrac{1}{2}x + 1", at=2.4, pos="above left")
    a, b, cc = (0, 1), (1, Fraction(3, 2)), (4, 3)
    assert slope_triangle(c, P, a, cc) == M
    assert slope_triangle(c, P, a, b, rise=r"\tfrac{1}{2}", fill=0.7, size="scriptsize") == M
    for p, name, pos in ((a, "A", "above left"), (b, "B", "above left"), (cc, "C", "above left")):
        dot(c, P, p, check=(M, B), r=2.0, label=name, pos=pos)
