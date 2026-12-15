"""S7, Chapter 11, fig:nets-eleven. The 11 nets of a cube. First row: the six nets with a row of four squares, one
square above the row and one below it. Second row: the three nets with a row of three squares in the middle, the
net with two rows of three, and the net with three rows of two.

Method: hexominoes() of s7_nets builds all patterns of six squares, one for each shape up to turning and flipping,
and the asserts check that there are 35 of them. folds() rolls a cube over each one; exactly 11 fold. Each net is
turned so that its longest row lies across, and the asserts check the groups of the caption: 6 with a row of four,
3 with one row of three, 1 with two rows of three, 1 with rows of two only.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, folds, hexominoes, kid, norm, runs, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ALL = hexominoes()
assert len(ALL) == 35
NETS = [s for s in ALL if folds(s)]
assert len(NETS) == 11


def across(cells):
    """Turn the pattern so that its longest row goes across and it is wider than tall."""
    best = None
    pts = list(cells)
    for _ in range(4):
        pts = [(-y, x) for x, y in pts]
        for q in (pts, [(-x, y) for x, y in pts]):
            q = norm(q)
            w = max(x for x, y in q) + 1
            key = (-max(runs(q)), -w, q)
            if best is None or key < best[0]:
                best = (key, q)
    return list(best[1])


SHAPES = [across(s) for s in NETS]
FOUR = [s for s in SHAPES if runs(s)[0] == 4]
ONE3 = [s for s in SHAPES if runs(s)[0] == 3 and runs(s).count(3) == 1]
TWO3 = [s for s in SHAPES if runs(s).count(3) == 2]
TWOS = [s for s in SHAPES if runs(s)[0] == 2]
assert (len(FOUR), len(ONE3), len(TWO3), len(TWOS)) == (6, 3, 1, 1)
ROWS = [FOUR, ONE3 + TWO3 + TWOS]


@figure("s7-nets-eleven", size=(FULL, 2.3), alt="The 11 nets of a cube, in two rows. The first row has six nets, each with a row of four squares and one square above and one below the row. The second row has five nets.")
def nets_eleven(c):
    kid(c)
    s = 0.55
    for r, row in enumerate(ROWS):
        x0 = 0.0
        y0 = -r * 4.0 * s
        for cells in row:
            for x, y in cells:
                square(c, x0 + x * s, y0 + y * s, s=s, fill=LIGHT, width=0.7)
            x0 += (max(x for x, y in cells) + 1) * s + 0.75
