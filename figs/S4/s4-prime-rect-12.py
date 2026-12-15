"""S4, Chapter 9, fig:prime-rect-12. All the rectangles of 12 tiles: 1 row of 12, 2 rows of 6 and 3 rows of 4. Each
rectangle gives a factor pair of 12.

Method: shapes(12) lists the rectangles with rows <= columns; the code checks that they are the factor pairs
1 x 12, 2 x 6 and 3 x 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import shapes, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

S = shapes(12)
assert S == [(1, 12), (2, 6), (3, 4)]
U = 0.38


@figure("s4-prime-rect-12", size=(FULL, 1.6), alt="Three rectangles of 12 tiles: 1 row of 12, 2 rows of 6, and 3 rows of 4. Under them: 1 times 12, 2 times 6, 3 times 4.")
def rect12(c):
    kid(c, "normalsize")
    x = 0.0
    for r, k in S:
        tiles(c, r, k, at=(x, 0), u=U)
        c.label((x + k * U / 2, -3 * U - 0.3), f"{r} \\times {k}", pos="center")
        x += k * U + 0.8
