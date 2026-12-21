"""S14, Chapter 3, fig:yeq-intercepts. The line y = -1/2 x + 2 with its y-intercept 2 at (0, 2) and its
x-intercept 4 at (4, 0)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M, B = Fraction(-1, 2), 2
BOX = (-3, 6, -2, 4)


@figure("s14-yeq-intercepts", size=(FULL * 0.55, 2.2), alt="A coordinate plane from -3 to 6 across and -2 to 4 up. A line falls from upper left to lower right, through (0, 2) on the vertical axis, marked y-intercept 2, and (4, 0) on the horizontal axis, marked x-intercept 4.")
def intercepts(c):
    P = plane(halo(c), *BOX, ux=0.36)
    line(c, P, M, B, BOX)
    dot(c, P, (0, 2), check=(M, B), label=r"y\text{-intercept } 2", pos="above right", size="scriptsize")
    dot(c, P, (4, 0), check=(M, B), label=r"x\text{-intercept } 4", pos="above right", size="scriptsize")
