"""S5, Chapter 7, fig:mixed-proper-improper. Strips of the same length in quarters: (top) 3/4, less than one whole;
(middle) 4/4, one whole; (bottom) two strips end to end with 7 quarters shaded, more than one whole.

Method: the program checks 3/4 < 1, 4/4 = 1 and 7/4 > 1, and shades the first k quarters of each row.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 3.2, 0.6
assert F(3, 4) < 1 and F(4, 4) == 1 and F(7, 4) > 1


@figure("s5-mixed-proper-improper", size=(FULL, 2.2), alt="Three rows of strips cut into quarters, each strip one whole long. First row: one strip with 3 quarters shaded. Second row: one strip with all 4 quarters shaded. Third row: two strips end to end with 7 quarters shaded, 4 in the first strip and 3 in the second.")
def proper_improper(c):
    kid(c)
    strip(c, 4, 3, at=(0, 0), length=L, h=H)
    strip(c, 4, 4, at=(0, -0.9), length=L, h=H)
    strip(c, 4, 4, at=(0, -1.8), length=L, h=H)
    strip(c, 4, 3, at=(L, -1.8), length=L, h=H)
    c.segment((L, 0.85), (L, -1.95), color="accent", width=0.9, dash="dashed")
    c.label((L, 0.85), "1", pos="above", color="accent")
    for y, t, w in ((0, fr(3, 4), "less than 1"), (-0.9, fr(4, 4), "one whole"),
                    (-1.8, fr(7, 4), "more than 1")):
        c.label((2 * L + 0.3, y + H / 2), t + "\\text{ " + w + "}", pos="right")
