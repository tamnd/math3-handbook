"""S4, Chapter 8, fig:s4-fmul-practice. Three rectangles of tiles for an exercise: 2 rows of 9, 3 rows of 5 and 4 rows
of 4. Each one shows a number and one of its factor pairs.

Method: the rectangles are drawn from their rows and columns; the code counts the tiles and checks that each pair is
a factor pair of its number: 18, 15 and 16.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import pairs, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

RECTS = [(2, 9), (3, 5), (4, 4)]
assert [r * k for r, k in RECTS] == [18, 15, 16] and all((r, k) in pairs(r * k) for r, k in RECTS)
U = 0.3


@figure("s4-fmul-practice", size=(FULL, 1.6), panels=3, ratios=(1.4, 1, 1), alt="Three rectangles of square tiles: 2 rows of 9 tiles, 3 rows of 5 tiles, and 4 rows of 4 tiles.")
def practice(a, b, c):
    for p, (r, k) in zip((a, b, c), RECTS):
        kid(p)
        assert tiles(p, r, k, u=U) == r * k
