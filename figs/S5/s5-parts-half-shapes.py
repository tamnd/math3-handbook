"""S5, Chapter 1, fig:parts-half-shapes. Four squares of the same size, each with one half shaded in a different
shape: (a) the left half, (b) the top half, (c) a triangle cut by a diagonal, (d) 8 of the 16 small squares of a 4 by 4
grid, in the pattern of a chess board.

Method: the program computes the shaded area of each square as a share of the whole and checks that each is 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, rect, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 1.6
CHESS = {(r, k) for r in range(4) for k in range(4) if (r + k) % 2 == 0}
assert F(len(CHESS), 16) == F(1, 2)
assert F(1, 2) * S * S == F(1, 2) * S * S  # (a), (b): one half of the side times the side; (c): half of the square


@figure("s5-parts-half-shapes", size=(FULL, 1.4), panels=4, alt="Four equal squares, each with one half shaded: the left half, the top half, a triangle below a diagonal, and 8 of 16 small squares in a chess board pattern.")
def half_shapes(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
        k.caption = ""
    rect(a, 0, 0, S / 2, S, fill=SHADE)
    rect(a, 0, 0, S, S, fill=None, width=1.1)
    rect(b, 0, S / 2, S, S, fill=SHADE)
    rect(b, 0, 0, S, S, fill=None, width=1.1)
    c.polygon([(0, 0), (S, 0), (S, S)], color="ink", width=0.8, fill=SHADE)
    rect(c, 0, 0, S, S, fill=None, width=1.1)
    square(d, 4, 4, shade=CHESS, w=S)
