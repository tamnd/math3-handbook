"""S6, Chapter 10, fig:pcof-scores. Two hundred squares for two quizzes. (a) A quiz of 20 questions: the square is cut
by thick lines into 20 blocks of 5 cells (half columns), and 17 blocks are shaded: 85 cells, 85 %. (b) A quiz of 25
questions: the square is cut into 25 blocks of 2 by 2 cells, and 21 blocks are shaded: 84 cells, 84 %.

Method: square() with the shaded cells built from the blocks, filled column of blocks by column of blocks; thick
segments mark the blocks; the asserts check 17 x 5 = 85 and 21 x 4 = 84.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

W, GAP = 2.2, 0.9


def blocks(bh, bw, k):
    """The cells of the first k blocks of bh rows by bw columns, counted down each column of blocks."""
    per_col = 10 // bh
    out = set()
    for b in range(k):
        bc, br = divmod(b, per_col)
        out |= {(br * bh + r, bc * bw + q) for r in range(bh) for q in range(bw)}
    return out


A = blocks(5, 1, 17)
B = blocks(2, 2, 21)
assert len(A) == 85 == F(17, 20) * 100 and len(B) == 84 == F(21, 25) * 100


def lines(c, x0, bh, bw):
    for k in range(1, 10 // bw):
        x = x0 + k * bw * W / 10
        c.segment((x, 0), (x, W), color="ink", width=1.3)
    for r in range(1, 10 // bh):
        y = W - r * bh * W / 10
        c.segment((x0, y), (x0 + W, y), color="ink", width=1.3)


@figure("s6-pcof-scores", size=(WIDE, 2.2), alt="Two hundred squares. The first is cut into 20 blocks of 5 cells, with 17 blocks shaded. The second is cut into 25 blocks of 4 cells, with 21 blocks shaded.")
def scores(c):
    kid(c)
    square(c, 10, 10, shade=A, w=W)
    lines(c, 0.0, 5, 1)
    square(c, 10, 10, shade=B, at=(W + GAP, 0.0), w=W)
    lines(c, W + GAP, 2, 2)
    c.text((W / 2, -0.25), "(a) 17 out of 20", pos="below")
    c.text((W + GAP + W / 2, -0.25), "(b) 21 out of 25", pos="below")
