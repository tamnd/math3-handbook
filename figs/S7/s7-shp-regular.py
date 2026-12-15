"""S7, Chapter 3, fig:shp-regular. Equal sides and equal angles of Section 1. (a) A regular hexagon: six equal sides
(one tick on each) and six equal angles (one arc in each). (b) A hexagon with six equal sides whose angles are not
equal: 130, 100, 130, 130, 100 and 130 degrees. (c) A rectangle: four equal angles but sides that are not all equal.

Method: the hexagon of (b) is built from six sides of length 1 in the directions 0, 50, 130, 180, 230 and 310
degrees; asserts check that it closes up and that its angles are the ones above.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, corner, corner_arc, frame, kid, polar, regular, side, square_mark, ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

HEX = regular((1.1, 1.0), 1.0, 6, start=0)
DIRS = [0, 50, 130, 180, 230, 310]
ODD = [(0.6, 0.15)]
for d in DIRS[:-1]:
    ODD.append(polar(ODD[-1], 1.0, d))
assert abs(polar(ODD[-1], 1.0, DIRS[-1])[0] - ODD[0][0]) < 1e-9 and abs(polar(ODD[-1], 1.0, DIRS[-1])[1] - ODD[0][1]) < 1e-9
ANGLES = [round(corner(ODD, i)) for i in range(6)]
assert ANGLES == [130, 130, 100, 130, 130, 100], ANGLES
assert all(abs(corner(HEX, i) - 120) < 1e-9 for i in range(6))
RECT = [(0.15, 0.45), (2.05, 0.45), (2.05, 1.55), (0.15, 1.55)]


@figure("s7-shp-regular", size=(FULL, 1.3), panels=3, share=True, alt="Three shapes. A regular hexagon with a tick on each side and an arc in each corner. A hexagon with a tick on each side but corners of two sizes. A rectangle with a square mark in each corner but long and short sides.")
def shp_regular(a, b, c):
    for k in (a, b, c):
        kid(k, "normalsize")
        frame(k, -0.05, -0.05, 2.25, 2.05)
    a.polygon(HEX, fill=LIGHT, color="ink", width=LINE)
    for i in range(6):
        ticks(a, *side(HEX, i))
        corner_arc(a, HEX, i)
    a.caption = "regular"
    b.polygon(ODD, fill="white", color="ink", width=LINE)
    for i in range(6):
        ticks(b, *side(ODD, i))
        corner_arc(b, ODD, i, n=1 if ANGLES[i] == 130 else 2)
    b.caption = "equal sides only"
    c.polygon(RECT, fill="white", color="ink", width=LINE)
    for i in range(4):
        ticks(c, *side(RECT, i), n=1 + i % 2)
        square_mark(c, RECT, i)
    c.caption = "equal angles only"
