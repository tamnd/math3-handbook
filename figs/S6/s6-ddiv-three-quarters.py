"""S6, Chapter 6, fig:ddiv-three-quarters. Three wholes shared by 4, as in the proof of prop:ddiv-fraction-division:
(a) three hundred squares, each cut into 4 equal blocks of 5 x 5 cells; one share gets one block of each whole, and
that block is shaded (a different corner in each whole); (b) the three blocks of the share put together on one
hundred square: 75 cells, so 3 / 4 = 0.75.

Method: the blocks of (a) are the cells of a 5 x 5 corner of each square. The program checks that each shaded block
is 1/4 of its whole, that the three blocks are different corners (so they fit side by side on one square), and that
together they are 75 cells of 100, which is 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BLOCKS = [(range(0, 5), range(0, 5)), (range(0, 5), range(5, 10)), (range(5, 10), range(0, 5))]
PARTS = [cells(r, k) for r, k in BLOCKS]
assert all(F(len(p), 100) == F(1, 4) for p in PARTS)
assert all(not (PARTS[i] & PARTS[j]) for i in range(3) for j in range(i + 1, 3))
SHARE = set().union(*PARTS)
assert F(len(SHARE), 100) == F(3, 4) == F(75, 100)
W = 2.4
GAP = 0.7


def cuts(c, x0, w):
    c.segment((x0 + w / 2, 0), (x0 + w / 2, w), color="ink", width=1.4)
    c.segment((x0, w / 2), (x0 + w, w / 2), color="ink", width=1.4)


@figure("s6-ddiv-three-quarters", size=(FULL, 2.0), panels=2, ratios=(3.3, 1), share=False, alt="Three hundred squares, each cut into four equal blocks of 25 cells, with one block shaded in each. The three shaded blocks fill three quarters of one hundred square: 75 cells.")
def three_quarters(a, b):
    kid(a)
    kid(b)
    for i, part in enumerate(PARTS):
        x0 = i * (W + GAP)
        square(a, 10, 10, shade=part, w=W, at=(x0, 0.0))
        cuts(a, x0, W)
    a.caption = "3 wholes"
    square(b, 10, 10, shade=SHARE, w=W)
    cuts(b, 0.0, W)
    b.caption = "one share"
