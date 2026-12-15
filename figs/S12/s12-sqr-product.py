"""S12, Chapter 7, fig:sqr-product. A square of side 6 made of 3 by 3 tiles, each a square of side 2. The area of
one tile is 4 and there are 9 tiles, so the area is 4 * 9 = 36, and the side is 2 * 3 = 6: the square root of
4 * 9 is the square root of 4 times the square root of 9.

Method: the tiles are drawn at the corners (2i, 2j) for i, j = 0, 1, 2. The code checks that the tiles cover the
area 36 with no overlap (the sum of their areas is the area of the big square) and that sqrt(36) = sqrt(4) * sqrt(9).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, MID, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T, K = 2, 3
tiles = [(T * i, T * j) for i in range(K) for j in range(K)]
assert len(tiles) * T * T == (T * K) ** 2 == 36
assert math.isqrt(4 * 9) == math.isqrt(4) * math.isqrt(9) == 6


@figure("s12-sqr-product", size=(WIDE, 2.4), alt="A square of side 6 cut into 9 tiles in 3 rows of 3. Each tile is a square of side 2 and area 4, and one tile is shaded. Braces show the side 2 of a tile and the side 6 of the big square.")
def product(c):
    for i, (x, y) in enumerate(tiles):
        square(c, x, y, T, fill=MID if i == 0 else LIGHT)
    c.label((1, 1), "4", pos="center", size="large")
    c.brace((T, -0.05), (0, -0.05), "2")
    c.brace((-0.05, 0), (-0.05, T * K), "2 \\cdot 3 = 6")
    c.text((T * K + 0.4, T * K / 2), "9 tiles of area 4", pos="right")
