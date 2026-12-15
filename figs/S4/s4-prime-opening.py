"""S4, Chapter 9, fig:prime-opening. Lan and Ben make rectangles of square tiles. (a) Lan has 12 tiles and makes a
rectangle of 3 rows of 4, and one of 2 rows of 6. (b) Ben has 7 tiles. In one row they make a rectangle, but in 2 rows
one tile is left over.

Method: the rectangles of 12 come from shapes(12); for 7 the code checks that shapes(7) is only 1 by 7 and that
7 = 2 x 3 + 1, so 2 rows of 3 leave one tile.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import FILL, LIGHT, shapes, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert (3, 4) in shapes(12) and (2, 6) in shapes(12)
assert shapes(7) == [(1, 7)]
assert divmod(7, 2) == (3, 1)
U = 0.42


@figure("s4-prime-opening", size=(FULL, 2.3), panels=2, ratios=(1, 1), share=False, alt="Two pictures of tiles. Lan has 12 tiles: she makes a rectangle of 3 rows of 4 and a rectangle of 2 rows of 6. Ben has 7 tiles: one row of 7 makes a rectangle, but 2 rows of 3 leave one tile over.")
def opening(a, b):
    kid(a, "normalsize")
    kid(b, "normalsize")
    tiles(a, 3, 4, at=(0, 0), u=U)
    a.text((2 * U, -3 * U - 0.35), "3 rows of 4")
    tiles(a, 2, 6, at=(0, -3 * U - 0.9), u=U)
    a.text((3 * U, -5 * U - 1.25), "2 rows of 6")
    a.caption = "Lan: 12 tiles"
    tiles(b, 1, 7, at=(0, 0), u=U, fill=LIGHT)
    b.text((3.5 * U, -U - 0.35), "1 row of 7")
    tiles(b, 2, 3, at=(0, -U - 0.9), u=U, fill=LIGHT)
    tiles(b, 1, 1, at=(3 * U + 0.35, -U - 0.9 - U), u=U, fill=FILL)
    b.text((3 * U + 0.35 + U / 2, -3 * U - 0.9 - 0.3), "left over", size="footnotesize")
    b.text((1.5 * U, -3 * U - 1.25), "2 rows of 3")
    b.caption = "Ben: 7 tiles"
