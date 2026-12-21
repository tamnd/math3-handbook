"""S14, Chapter 2, fig:slp-steeper. Lines through the origin: y = 1/3 x, y = x and y = 3x, solid, and y = -x,
dashed."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-4, 4, -4, 4)


@figure("s14-slp-steeper", size=(FULL * 0.55, 2.7), alt="A coordinate plane from -4 to 4 in both directions. Three solid lines through the origin go up to the right: y = 1/3 x is the flattest, y = x is in the middle, and y = 3x is the steepest. A dashed line y = -x goes down to the right.")
def steeper(c):
    P = plane(halo(c), *BOX, ux=0.32, yevery=2, xevery=2)
    line(c, P, Fraction(1, 3), 0, BOX, label=r"y = \tfrac{1}{3}x", at=4, pos="right")
    line(c, P, 1, 0, BOX, label="y = x", at=4, pos="right")
    line(c, P, 3, 0, BOX, label="y = 3x", pos="right")
    line(c, P, -1, 0, BOX, color="ink", dash="dashed", label="y = -x", at=4, pos="right")
