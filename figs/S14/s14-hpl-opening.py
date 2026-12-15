"""S14, Chapter 11, fig:hpl-opening. The pens x and notebooks y that cost at most 20: the line 2x + 5y = 20 and
the 29 whole-number pairs in the triangle below it."""

from fractions import Fraction

from mhb.figlib import FILL, figure, tint
from _s14 import dot, line, plane

BOX = (0, 11, 0, 5)
PAIRS = [(x, y) for x in range(11) for y in range(5) if 2 * x + 5 * y <= 20]


@figure("s14-hpl-opening", size=(3.4, 2.0), alt="A coordinate plane with pens x across, from 0 to 11, and notebooks y up, from 0 to 5. The solid line 2x + 5y = 20 falls from (0, 4) to (10, 0). The triangle below it, down to the axes, is shaded. Dots mark the 29 whole-number pairs in the triangle, with the dots on the line and on the axes.")
def opening(c):
    assert len(PAIRS) == 29
    P = plane(c, *BOX, ux=0.3, names=("x", "y"))
    c.polygon([P((0, 0)), P((10, 0)), P((0, 4))], fill=tint("accent", 0.8), color=None, layer=FILL)
    line(c, P, Fraction(-2, 5), 4, BOX, color="ink", label="2x + 5y = 20", at=7, pos="above right")
    for p in PAIRS:
        dot(c, P, p, r=1.8)
