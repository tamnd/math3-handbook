"""S7, Chapter 11, fig:nets-not. Four patterns of six squares, and only one of them is a net of a cube. (a) Two rows
of three. (b) A row of four with a square above the first square and a square below the third. (c) A row of five
with one square above the second. (d) A row of four with two squares above the first two, side by side.

Method: folds() of s7_nets rolls a cube over each pattern. The asserts check that only (b) folds, and that each of
the others breaks a rule of prop:nets-not-net: (a) and (d) have four squares round a point, (c) has a row of five.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, folds, kid, runs, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
B = [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (2, 0)]
C = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (1, 1)]
D = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1)]
PATS = (A, B, C, D)


def block(cells):
    """True when four squares of the pattern meet round one point."""
    s = set(cells)
    return any({(x + 1, y), (x, y + 1), (x + 1, y + 1)} <= s for x, y in s)


assert [folds(p) for p in PATS] == [False, True, False, False]
assert block(A) and block(D) and not block(B) and not block(C)
assert max(runs(C)) == 5 and max(runs(B)) == 4


@figure("s7-nets-not", size=(FULL, 1.0), panels=4, ratios=(3.6, 4.6, 5.6, 4.6), share=True, alt="Four patterns of six squares: two rows of three; a row of four with one square above the first and one below the third; a row of five with one square above; a row of four with two squares above it side by side.")
def nets_not(a, b, c, d):
    for p, cells, cap in ((a, A, "two rows of three"), (b, B, "one above, one below"), (c, C, "a row of five"), (d, D, "two above")):
        kid(p)
        for x, y in cells:
            square(p, x, y, fill=LIGHT)
        p.view(-0.3, max(x for x, y in cells) + 1.3, -0.3, 3.3)
        p.caption = cap
