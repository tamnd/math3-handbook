"""S14, Chapter 5, fig:ppl-parallel. The lines y = 1/2 x + b for b = -3, -1, 1 and 3: the same slope, so they never
meet, and each is the lowest line moved up."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import line, plane, slope_triangle
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

H = Fraction(1, 2)
BS = (-3, -1, 1, 3)
BOX = (-4, 4, -5, 5)


@figure("s14-ppl-parallel", size=(FULL * 0.6, 3.0), alt="A coordinate plane from -4 to 4 across and -5 to 5 up. Four parallel lines rise gently to the right, all with the slope one half. They cross the vertical axis at -3, -1, 1 and 3. A small shaded triangle with a run of 2 and a rise of 1 sits on the lowest line.")
def parallel(c):
    P = plane(halo(c), *BOX, ux=0.4, uy=0.4)
    for b in BS:
        line(c, P, H, b, BOX, label=f"y = \\tfrac{{1}}{{2}}x {'+' if b > 0 else '-'} {abs(b)}", at=4, pos="right")
    assert slope_triangle(c, P, (0, -3), (2, -2)) == H
