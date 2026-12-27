"""S12, Chapter 8, fig:irr-diagonal. Four unit squares make a square of side 2. The tilted square on their four
diagonals holds four half squares, so its area is 2; its side d is the diagonal of one unit square.

Method: the tilted square has the corners (1, 0), (2, 1), (1, 2) and (0, 1). The code checks with exact integers
that its side squared is 1 + 1 = 2 and that its area by the shoelace formula is 2 (four triangles of area 1/2).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import MID, square  # noqa: E402

from mhb.figlib import figure  # noqa: E402

TILT = [(1, 0), (2, 1), (1, 2), (0, 1)]
shoelace = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(TILT, TILT[1:] + TILT[:1])) / 2
assert abs(shoelace) == 2
assert (TILT[1][0] - TILT[0][0]) ** 2 + (TILT[1][1] - TILT[0][1]) ** 2 == 2


@figure("s12-irr-diagonal", size=(2.0, 2.0), alt="Four unit squares make a square of side 2. A tilted square in colour joins the midpoints of the sides of the big square; each of its sides is the diagonal of one unit square, marked d.")
def diagonal(c):
    for x in (0, 1):
        for y in (0, 1):
            square(c, x, y, 1, fill="white")
    c.polygon(TILT, fill=MID, color="accent", width=1.0)
    c.segment((1, 0), (1, 2), color="ink", width=0.5)
    c.segment((0, 1), (2, 1), color="ink", width=0.5)
    c.label((1, 1), "2", pos="center", size="large", halo=True)
    c.label((0.5, 0.5), "d", pos="below left", color="accent", gap=1)
    c.label((0.5, 0), "1", pos="below")
    c.label((0, 0.5), "1", pos="left")
