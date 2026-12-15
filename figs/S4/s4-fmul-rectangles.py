"""S4, Chapter 8, fig:s4-fmul-rectangles. All the rectangles of 24 tiles: 1 row of 24, 2 rows of 12, 3 rows of 8 and
4 rows of 6. Each rectangle is a factor pair of 24.

Method: the rectangles are the factor pairs of 24 from the kit, found by trial division; the code counts the tiles of
each rectangle and checks that the pairs are (1, 24), (2, 12), (3, 8) and (4, 6).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import pairs, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 24
PAIRS = pairs(N)
assert PAIRS == [(1, 24), (2, 12), (3, 8), (4, 6)]
U = 0.2


@figure("s4-fmul-rectangles", size=(FULL, 2.3), alt="Four rectangles of square tiles, each with 24 tiles. The first is 1 row of 24 tiles. The second is 2 rows of 12. The third is 3 rows of 8. The fourth is 4 rows of 6. Each has a label such as 2 times 12.")
def rectangles(c):
    kid(c)
    # the long row on top, the other three under it side by side
    assert tiles(c, 1, 24, at=(0, 0.95), u=U) == N
    c.label((24 * U + 0.15, 0.95 + U / 2), "1 \\times 24", pos="right", size="large", gap=0)
    x = 0.0
    for r, k in PAIRS[1:]:
        assert tiles(c, r, k, at=(x, 0.6 - r * U), u=U) == N
        c.label((x + k * U / 2, 0.6 - r * U - 0.08), f"{r} \\times {k}", pos="below", size="large", gap=0)
        x += k * U + 0.55
