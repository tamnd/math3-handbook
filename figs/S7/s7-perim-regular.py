"""S7, Chapter 5, fig:perim-regular. Shapes with all sides equal. (a) A square with sides of 7 cm: 4 x 7 = 28 cm.
(b) An equilateral triangle with sides of 5 cm: 3 x 5 = 15 cm. (c) A regular hexagon with sides of 3 cm:
6 x 3 = 18 cm. Each side has one mark, the sign of equal lengths.

Method: the corners of a regular polygon with n sides of length s lie on a circle of radius s / (2 sin(180/n)), at
equal steps of 360/n degrees; asserts check each side and the perimeter.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, side_label, sides  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def regular(n, s, start):
    r = s / (2 * math.sin(math.pi / n))
    return [(r * math.cos(math.radians(start + 360 * k / n)), r * math.sin(math.radians(start + 360 * k / n)))
            for k in range(n)]


SHAPES = [(4, 7, 225), (3, 5, 210), (6, 3, 240)]
POLYS = [regular(n, s, st) for n, s, st in SHAPES]
for (n, s, _), P in zip(SHAPES, POLYS):
    assert all(abs(x - s) < 1e-9 for x in sides(P)) and abs(perimeter(P) - n * s) < 1e-9


@figure("s7-perim-regular", size=(FULL, 1.5), panels=3, ratios=(1.15, 1, 0.9), alt="A square with sides of 7 centimetres, an equilateral triangle with sides of 5 centimetres and a regular hexagon with sides of 3 centimetres. Each side has a mark of equal length.")
def regular_fig(a, b, c):
    caps = ["4 × 7 = 28 cm", "3 × 5 = 15 cm", "6 × 3 = 18 cm"]
    for k, ((n, s, _), P, cap) in enumerate(zip(SHAPES, POLYS, caps)):
        cv = (a, b, c)[k]
        kid(cv, "normalsize")
        cv.polygon(P, fill=LIGHT, width=1.2)
        for p, q in zip(P, P[1:] + P[:1]):
            cv.equal_marks(p, q, 1)
        side_label(cv, P[0], P[1], f"{s}\\text{{ cm}}", gap=6)
        cv.caption = cap
