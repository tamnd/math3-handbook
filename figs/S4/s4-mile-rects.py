"""S4, milestone check, fig:s4-mile-rects. For question 9, three rectangles made of 12 squares each: 1 by 12, 2 by 6 and
3 by 4. Their sides give the factors of 12.

Method: each rectangle is drawn as a grid of unit squares, with one unit as 0.25 in, side by side; the code checks
that each rectangle has 12 squares and that the sides are all the factors of 12.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_front import FILL  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SIZES = [(12, 1), (6, 2), (4, 3)]
U = 0.25
assert all(w * h == 12 for w, h in SIZES)
assert sorted({s for wh in SIZES for s in wh}) == [d for d in range(1, 13) if 12 % d == 0]


@figure("s4-mile-rects", size=(FULL, 1.0), alt="Three rectangles of 12 squares: one row of 12, two rows of 6, and three rows of 4.")
def rects(c):
    x = 0.0
    for w, h in SIZES:
        for i in range(w):
            for j in range(h):
                c.polygon([(x + i * U, j * U), (x + (i + 1) * U, j * U), (x + (i + 1) * U, (j + 1) * U),
                           (x + i * U, (j + 1) * U)], fill=FILL, color="ink", width=0.5)
        x += w * U + 0.6
