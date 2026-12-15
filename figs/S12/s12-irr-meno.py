"""S12, Chapter 8, fig:irr-meno. The three tries of Plato's Meno: (a) the square with the side 2 and the area 4, cut
into unit squares; (b) the square with the doubled side 4 and the area 16, made of four squares of side 2; (c) the
same four squares, and the tilted square on their four diagonals, with the area 8.

Method: the three panels share one scale. The tilted square has the corners (2, 0), (4, 2), (2, 4) and (0, 2); the
code computes its area with the shoelace formula and checks that it is 8, twice the area of the square in (a).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, MID, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TILT = [(2, 0), (4, 2), (2, 4), (0, 2)]


def area(pts):
    s = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


assert area(TILT) == 8 == 2 * 2 ** 2 and area([(0, 0), (4, 0), (4, 4), (0, 4)]) == 16


def grid(c, n):
    for k in range(1, n):
        c.segment((k, 0), (k, n), color="muted", width=0.35)
        c.segment((0, k), (n, k), color="muted", width=0.35)


@figure("s12-irr-meno", size=(WIDE, 1.9), panels=3, alt="Three squares at one scale. Left: a square of side 2 cut into four unit squares, area 4. Middle: a square of side 4 made of four squares of side 2, area 16. Right: the same four squares with a tilted square on their four diagonals, area 8.")
def meno(a, b, c):
    square(a, 0, 0, 2, fill=LIGHT)
    grid(a, 2)
    a.label((1, 1), "4", pos="center", size="large", halo=True)
    a.label((1, 0), "2", pos="below")
    a.caption = "area 4"
    square(b, 0, 0, 4, fill=LIGHT)
    b.segment((2, 0), (2, 4), color="ink", width=0.6)
    b.segment((0, 2), (4, 2), color="ink", width=0.6)
    b.label((2, 2), "16", pos="center", size="large", halo=True)
    b.label((2, 0), "4", pos="below")
    b.caption = "area 16"
    square(c, 0, 0, 4, fill="white")
    c.segment((2, 0), (2, 4), color="muted", width=0.5)
    c.segment((0, 2), (4, 2), color="muted", width=0.5)
    c.polygon(TILT, fill=MID, color="accent", width=1.0)
    c.label((2, 2), "8", pos="center", size="large", halo=True)
    c.label((2, 0), "4", pos="below")
    c.caption = "area 8"
