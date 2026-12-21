"""S14, Chapter 3, fig:yeq-read. A line through (0, 3), (2, -2) and (4, -7), with the slope -5/2 and the
y-intercept 3, drawn on a grid for the reader to read."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = Fraction(-5, 2), 3
BOX = (-2, 5, -8, 5)


@figure("s14-yeq-read", size=(FULL * 0.5, 2.9), alt="A coordinate plane from -2 to 5 across and -8 to 5 up. A line falls steeply to the right through the grid corners (0, 3), (2, -2) and (4, -7), which are marked with dots.")
def read(c):
    P = plane(halo(c), *BOX, ux=0.22, xevery=2, yevery=2)
    line(c, P, M, B, BOX)
    for p in ((0, 3), (2, -2), (4, -7)):
        dot(c, P, p, check=(M, B), r=2.0)
