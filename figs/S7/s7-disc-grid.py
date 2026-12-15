"""S7, Chapter 9, fig:disc-grid. A circle of radius 5 cm on squares of 1 cm. The squares that lie all inside the
circle are dark (60 of them). The squares that are cut by the circle but have their middle inside it are light (20).
The other cut squares are white (8). So the area is about 60 + 20 = 80 square centimetres.

Method: the squares are [i, i+1] x [j, j+1] for i, j from -5 to 4. A square is whole when its four corners are at
most 5 from the centre, and it is cut when its nearest point is closer than 5 but it is not whole. The asserts check
the three counts, and that 80 is between the inner bound 2 x 5 x 5 = 50 and the outer bound 4 x 5 x 5 = 100, and
close to 3.14 x 5 x 5 = 78.5.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, SHADE, circ, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 5
WHOLE, HALF, LESS = [], [], []
for i in range(-R, R):
    for j in range(-R, R):
        far = max(math.hypot(x, y) for x in (i, i + 1) for y in (j, j + 1))
        near = math.hypot(min(max(0, i), i + 1), min(max(0, j), j + 1))
        if far <= R:
            WHOLE.append((i, j))
        elif near < R:
            (HALF if math.hypot(i + 0.5, j + 0.5) < R else LESS).append((i, j))
assert (len(WHOLE), len(HALF), len(LESS)) == (60, 20, 8)
assert 2 * R * R < len(WHOLE) + len(HALF) < 4 * R * R and abs(len(WHOLE) + len(HALF) - circ(R)) < 2


def sq(i, j):
    return [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]


@figure("s7-disc-grid", size=(WIDE, 2.3), alt="A circle of radius 5 cm drawn on squares of 1 cm. The 60 squares inside the circle are dark. The 20 squares that the circle cuts, with more than half inside, are light. The 8 squares with less than half inside are white.")
def disc_grid(c):
    kid(c)
    for i, j in WHOLE:
        c.polygon(sq(i, j), fill=SHADE, color=None)
    for i, j in HALF:
        c.polygon(sq(i, j), fill=LIGHT, color=None)
    c.grid(-R, R, -R, R, step=1)
    c.circle((0, 0), R, width=1.1)
    c.point((0, 0), r=1.5)
    c.segment((0, 0), (R, 0), width=1.0)
    c.text((2.5, 0), "5 cm", pos="above")
    c.text((5.6, 3.6), "dark: whole squares", pos="right")
    c.text((5.6, 2.8), "light: more than half", pos="right")
    c.text((5.6, 2.0), "white: less than half", pos="right")
