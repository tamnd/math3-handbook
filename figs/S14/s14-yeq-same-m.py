"""S14, Chapter 3, fig:yeq-same-m. The lines y = 1/2 x + b for b = -3, -1, 1 and 3: the same slope, each one the line
y = 1/2 x moved up or down."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

M = Fraction(1, 2)
BOX = (-4, 5, -5, 6)


@figure("s14-yeq-same-m", size=(FULL * 0.6, 2.6), alt="A coordinate plane from -4 to 5 across and -5 to 6 up. Four lines with the same slope 1/2 cross the vertical axis at -3, -1, 1 and 3. The lines never meet.")
def same_m(c):
    P = plane(halo(c), *BOX, ux=0.3, xevery=2, yevery=2)
    for b in (-3, -1, 1, 3):
        name = r"y = \tfrac{1}{2}x" + ("" if b == 0 else f" {'+' if b > 0 else '-'} {abs(b)}")
        line(c, P, M, b, BOX, label=name, at=-4, pos="left", size="scriptsize")
        dot(c, P, (0, b), check=(M, b), r=2.0)
