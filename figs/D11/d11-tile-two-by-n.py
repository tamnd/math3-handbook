"""D11, Chapter 8, fig:tile-two-by-n. All domino tilings of the 2 by n board for n = 1 to 5.

Row n lists the tilings of the board of 2 rows and n columns, first those that start with a vertical domino at the
left end, then those that start with two horizontal dominoes. The counts are 1, 2, 3, 5, 8, the Fibonacci numbers.
The method: the program lists the tilings by a search, sorts them by the start, and checks the counts and the split
d(n) = d(n - 1) + d(n - 2).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import domino_tilings, draw_tiles, is_tiling  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402


def starts_vertical(t):
    return any(sorted(d) == [(0, 0), (0, 1)] for d in t)


ROWS = []
for n in range(1, 6):
    region = [(x, y) for x in range(n) for y in range(2)]
    ts = domino_tilings(region)
    assert all(is_tiling(t, region) for t in ts)
    ts.sort(key=lambda t: not starts_vertical(t))
    ROWS.append(ts)
COUNTS = [len(r) for r in ROWS]
assert COUNTS == [1, 2, 3, 5, 8]
for n in range(3, 6):
    assert sum(starts_vertical(t) for t in ROWS[n - 1]) == COUNTS[n - 2]

S, GAP = 0.1, 0.1
ALT = ("Five rows of small boards, two squares high. Row n holds all the domino tilings of the board of two rows and "
       "n columns, for n from 1 to 5: 1, 2, 3, 5 and 8 tilings. In each row the tilings that start with a vertical "
       "domino come first and are shaded; the others start with two horizontal dominoes.")


@figure("d11-tile-two-by-n", size=(FULL, 1.9), alt=ALT)
def two_by_n(c):
    for n, ts in enumerate(ROWS, start=1):
        y0 = -(n - 1) * (2 * S + 0.16)
        c.label((-0.08, y0 + S), rf"n = {n}", pos="left", size="footnotesize")
        for k, t in enumerate(ts):
            x0 = k * (n * S + GAP)
            v = starts_vertical(t)
            draw_tiles(c, x0, y0, t, S, fill=lambda i, p: tint("accent", 0.7) if v else "white", width=0.8)
        c.label((len(ts) * (n * S + GAP), y0 + S), str(len(ts)), pos="right", size="footnotesize")
