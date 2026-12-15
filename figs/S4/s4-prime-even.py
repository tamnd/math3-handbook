"""S4, Chapter 9, fig:prime-even. Even numbers in 2 rows: 4, 6, 8, 10 and 12 tiles each make a rectangle of 2 rows.
So each even number larger than 2 has the factor 2 and is not prime.

Method: for each even n the code draws 2 rows of n // 2 tiles and checks that n // 2 >= 2, so the rectangle is not a
single row.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

EVEN = [4, 6, 8, 10, 12]
assert all(n % 2 == 0 and n // 2 >= 2 for n in EVEN)
U = 0.34


@figure("s4-prime-even", size=(FULL, 1.25), alt="Five rectangles of tiles, each with 2 rows: 4 is 2 times 2, 6 is 2 times 3, 8 is 2 times 4, 10 is 2 times 5, and 12 is 2 times 6.")
def even(c):
    kid(c, "normalsize")
    x = 0.0
    for n in EVEN:
        k = n // 2
        tiles(c, 2, k, at=(x, 0), u=U)
        c.label((x + k * U / 2, -2 * U - 0.35), f"{n} = 2 \\times {k}", pos="center")
        x += k * U + 0.6
