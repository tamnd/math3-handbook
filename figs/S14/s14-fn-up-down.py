"""S14, Chapter 1, fig:fn-up-down. The line of y = 2x - 1 goes up from left to right, and the line of y = -x + 3
goes down. Two inputs 1 and 2 are marked on each line, with the outputs."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-4, 4, -4, 5)


@figure("s14-fn-up-down", size=(FULL * 0.6, 3.0), alt="A coordinate plane from -4 to 4 across and -4 to 5 up. A solid line through (0, -1), (1, 1) and (2, 3), going up to the right, labelled y = 2x - 1. A dashed line through (0, 3), (1, 2) and (2, 1), going down to the right, labelled y = -x + 3.")
def up_down(c):
    P = plane(halo(c), *BOX, ux=0.4)
    line(c, P, 2, -1, BOX, label="y = 2x - 1", at=2.5, pos="right")
    line(c, P, -1, 3, BOX, dash="dashed", color="ink", label="y = -x + 3", at=3.6, pos="below left")
    for x in (1, 2):
        dot(c, P, (x, 2 * x - 1), check=(2, -1))
        dot(c, P, (x, -x + 3), check=(-1, 3), color="ink")
