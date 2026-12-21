"""S14, Chapter 3, fig:yeq-same-b. The lines y = 2x + 2, y = 1/2 x + 2, y = 2 and y = -x + 2 through (0, 2)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-4, 4, -3, 6)


@figure("s14-yeq-same-b", size=(FULL * 0.55, 2.6), alt="A coordinate plane from -4 to 4 across and -3 to 6 up. Four lines pass through the point (0, 2): y = 2x + 2 rises steeply, y = 1/2 x + 2 rises gently, y = 2 is horizontal and y = -x + 2, dashed, falls.")
def same_b(c):
    P = plane(halo(c), *BOX, ux=0.3, xevery=2, yevery=2)
    line(c, P, 2, 2, BOX, label="y = 2x + 2", pos="right")
    line(c, P, Fraction(1, 2), 2, BOX, label=r"y = \tfrac{1}{2}x + 2", at=4, pos="right")
    line(c, P, 0, 2, BOX, color="muted", label="y = 2", at=4, pos="below right")
    line(c, P, -1, 2, BOX, color="ink", dash="dashed", label="y = -x + 2", at=4, pos="right")
    dot(c, P, (0, 2), color="ink")
