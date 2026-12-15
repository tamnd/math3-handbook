"""S4, Chapter 9, fig:prime-square-10. Why the sieve to 100 can stop after 7. (a) 91 tiles make 7 rows of 13: the
short side is 7, less than 10. (b) A square of 10 by 10 has 100 tiles; a square of 11 by 11, dashed, has 121, more
than 100. So a rectangle of at most 100 tiles has a short side of at most 10.

Method: the code checks 7 x 13 = 91, 10 x 10 = 100 and 11 x 11 = 121, and that for every n up to 100 and every factor
pair (a, b) with a <= b, a <= 10.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import LIGHT, factors, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 7 * 13 == 91 and 10 * 10 == 100 and 11 * 11 == 121
assert all(a <= 10 for n in range(1, 101) for a in factors(n) if a <= n // a)
U = 0.22


@figure("s4-prime-square-10", size=(FULL, 2.3), panels=2, ratios=(1.3, 1), share=False, alt="Two pictures of tiles. A rectangle of 7 rows of 13 tiles, 91 tiles, with the short side 7 marked. A square of 10 rows of 10 tiles, 100 tiles, inside a dashed square of 11 by 11.")
def square10(a, b):
    kid(a, "normalsize")
    kid(b, "normalsize")
    x0, y0, x1, y1 = tiles(a, 7, 13, at=(0, 0), u=U)
    a.brace((x0 - 0.05, y0), (x0 - 0.05, y1), "7")
    a.label(((x0 + x1) / 2, y1), "13", pos="above")
    a.caption = "$7 \\times 13 = 91$"
    tiles(b, 10, 10, at=(0, 0), u=U, fill=LIGHT, width=0.8)
    s = 11 * U
    b.polygon([(0, -s), (s, -s), (s, 0), (0, 0)], color="accent", width=0.8, dash="dashed")
    b.caption = "$10 \\times 10 = 100$, $11 \\times 11 = 121$"
