"""S4, Chapter 1, fig:s4-mil-dots. How many is a million? (a) a thousand dots, 40 across and 25 down; (b) a grid
of a thousand small squares, 40 across and 25 down, where each small square stands for a picture like (a). The grid
stands for a thousand thousands: a million dots.

Method: (a) draws 40 x 25 dots and (b) 40 x 25 squares; the code counts them and checks 40 x 25 = 1000 and
1000 x 1000 = 1 000 000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import FILL, LIGHT  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

COLS, ROWS = 40, 25
assert COLS * ROWS == 1000 and (COLS * ROWS) ** 2 == 1_000_000
STEP = 0.1


@figure("s4-mil-dots", size=(FULL, 1.9), panels=2, ratios=(1, 1), share=True, alt="A thousand dots in 25 rows of 40. Next to it, a thousand small squares in 25 rows of 40; each small square stands for a picture of a thousand dots, so the grid stands for a million dots.")
def dots(a, b):
    kid(a)
    kid(b)
    n = 0
    for r in range(ROWS):
        for k in range(COLS):
            a.circle((k * STEP, -r * STEP), 0.032, color=None, fill="accent")
            n += 1
    assert n == 1000
    a.caption = "1000 dots"
    m = 0
    for r in range(ROWS):
        for k in range(COLS):
            x, y = k * STEP, -r * STEP
            b.polygon([(x - 0.045, y - 0.045), (x + 0.045, y - 0.045), (x + 0.045, y + 0.045), (x - 0.045, y + 0.045)],
                      color="ink", width=0.2, fill=FILL if (r, k) == (0, 0) else LIGHT)
            m += 1
    assert m == 1000
    b.caption = "1000 pictures like (a)"
