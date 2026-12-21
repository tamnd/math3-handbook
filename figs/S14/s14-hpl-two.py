"""S14, Chapter 11, fig:hpl-two. Two half-planes: y > x + 1, open and above a dashed line, and y <= -x/2 + 2,
closed and below a solid line."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, half_plane, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

BOX = (-4, 4, -4, 4)
U = 0.2
GAP = 2.8


@figure("s14-hpl-two", size=(FULL * 0.95, 2.0), alt="Two coordinate planes side by side, each from -4 to 4. In the left plane the line y = x + 1 is dashed and the region above it is shaded. In the right plane the line y = -x/2 + 2 is solid and the region below it is shaded.")
def two(c):
    P = plane(halo(c), *BOX, ux=U, xstep=1, ystep=1, xevery=2, yevery=2)
    half_plane(c, P, 1, 1, BOX, above=True, strict=True)
    c.label(P((2, 3)), "y > x + 1", pos="right", size="small", gap=4)
    dot(c, P, (-1, 0), color="ink", check=(1, 1))
    P = plane(halo(c), *BOX, ux=U, xstep=1, ystep=1, xevery=2, yevery=2, at=(GAP, 0))
    half_plane(c, P, Fraction(-1, 2), 2, BOX, above=False)
    c.label(P((0.3, 3.6)), r"y \leq -\tfrac{1}{2}x + 2", pos="right", size="small", gap=4)
    dot(c, P, (0, 2), color="ink", check=(Fraction(-1, 2), 2))
    dot(c, P, (4, 0), color="ink", check=(Fraction(-1, 2), 2))
