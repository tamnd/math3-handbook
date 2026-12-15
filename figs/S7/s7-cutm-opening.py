"""S7, Chapter 7, fig:cutm-opening. The three new beds of the school garden on a plan with squares of 1 m. Bed A is a
parallelogram (base 4 m, height 3 m, area 12 m²), bed B is a triangle (base 4 m, height 3 m, area 6 m²) and bed C is
a trapezoid (parallel sides 5 m and 3 m, height 3 m, area 12 m²). Their slanted edges cut squares into pieces, so the
squares are hard to count.

Method: corners on grid points; the asserts check each area with the shoelace formula and with the rules of the
chapter.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, kid, mid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = [(1, 1), (5, 1), (7, 4), (3, 4)]
B = [(8, 1), (12, 1), (9, 4)]
C = [(14, 1), (19, 1), (18, 4), (15, 4)]
assert area(A) == 4 * 3 == 12
assert area(B) == 4 * 3 / 2 == 6
assert area(C) == (5 + 3) * 3 / 2 == 12


@figure("s7-cutm-opening", size=(FULL, 1.55), alt="A plan on squares of 1 m with three garden beds. Bed A is a parallelogram 4 m along the bottom and 3 m high. Bed B is a triangle 4 m along the bottom and 3 m high. Bed C is a trapezoid 5 m along the bottom, 3 m along the top and 3 m high. Their slanted edges cut many squares into pieces.")
def cutm_opening(c):
    kid(c)
    c.grid(0, 20, 0, 5, step=1)
    for name, bed in (("A", A), ("B", B), ("C", C)):
        c.polygon(bed, fill=LIGHT, width=1.0)
        c.text(mid(bed), name)
    c.text((0.5, 4.5), "1 m", size="small")
