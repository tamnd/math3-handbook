"""S4, Chapter 9, fig:prime-table. The rectangles of 1 to 12 tiles. A number with one rectangle, a single row, is
tinted: 2, 3, 5, 7 and 11. The number 1 also has one rectangle, a single tile, but it has only one factor.

Method: shapes(n) for n = 1 to 12 gives the rectangles with rows <= columns; the code checks that the numbers with
one rectangle are 1 and the primes up to 12, and that the tinted numbers are the primes from primes(12).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import FILL, LIGHT, primes, shapes, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

P = primes(12)
assert P == [2, 3, 5, 7, 11]
assert [n for n in range(1, 13) if len(shapes(n)) == 1] == [1] + P
U = 0.28
W = 3.8
H = 2.9


@figure("s4-prime-table", size=(FULL, 3.3), alt="A table of the rectangles of 1 to 12 tiles, in three rows of four cells. The numbers 2, 3, 5, 7 and 11 are tinted: each has only one rectangle, a single row. The number 1 has one tile. The numbers 4, 6, 8, 9, 10 and 12 have two or three rectangles.")
def table(c):
    kid(c, "normalsize")
    for n in range(1, 13):
        i, j = divmod(n - 1, 4)
        x0, y0 = j * W, -i * (H + 0.2)
        prime = n in P
        c.polygon([(x0, y0 - H), (x0 + W - 0.15, y0 - H), (x0 + W - 0.15, y0), (x0, y0)], color="muted",
                  width=0.5, fill=LIGHT if prime else None)
        c.label((x0 + 0.35, y0 - 0.35), f"{n}", pos="center")
        y = y0 - 0.75
        for r, k in shapes(n):
            tiles(c, r, k, at=(x0 + 0.15, y), u=U, fill=FILL if prime else "white", width=0.6)
            y -= r * U + 0.2
