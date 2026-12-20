"""S7, Chapter 4, fig:symm-diagonal-mirror. A line of symmetry that runs corner to corner across the squares. The
shaded squares in the lower right have their mirror images in the upper left; the corner P goes to P', and the
dashed segment PP' crosses the line at a right angle.

Method: the line is y = x, so the square (i, j) goes to (j, i) and the point (x, y) to (y, x); the asserts check
that no shaded square is cut by the line and that the midpoint of PP' lies on the line.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, cells, grid, kid, mirror, reflect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N = 6
SHAPE = [(2, 0), (3, 0), (4, 0), (4, 1), (5, 1), (4, 2), (3, 1)]
IMAGE = [(j, i) for i, j in SHAPE]
assert all(i > j for i, j in SHAPE)
P = (5.0, 2.0)
P2 = reflect(P, (0, 0), (1, 1))
assert abs(P2[0] - 2.0) < 1e-9 and abs(P2[1] - 5.0) < 1e-9
M = ((P[0] + P2[0]) / 2, (P[1] + P2[1]) / 2)
assert abs(M[0] - M[1]) < 1e-9


@figure("s7-symm-diagonal-mirror", size=(WIDE, 1.9), alt="A 6 by 6 grid with a line of symmetry from the bottom left corner to the top right corner. A shape in the lower right and its mirror image in the upper left. A point P and its image P' are joined by a dashed segment that meets the line at a right angle.")
def symm_diagonal_mirror(c):
    kid(c, "normalsize")
    cells(c, SHAPE, fill=SHADE)
    cells(c, IMAGE, fill=LIGHT)
    grid(c, 0, 0, N, N)
    mirror(c, (-0.4, -0.4), (N + 0.4, N + 0.4))
    c.segment(P, P2, color="ink", width=0.7, dash="dashed")
    c.right_angle(M, P, (N, N), s=5)
    c.point(P, r=1.7)
    c.point(P2, r=1.7)
    c.label(P, "P", pos="above right")
    c.label(P2, "P'", pos="above")
