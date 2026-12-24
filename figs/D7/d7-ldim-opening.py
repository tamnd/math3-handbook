"""D7, Chapter 8, fig:ldim-opening. Largest lists of clubs for six people under the odd rule and under the even rule.

The method: each club is a row of six cells. The program checks the two rules, and it finds that no seventh club fits to
the left list and no ninth club to the right one. The bounds for all lists are proved in the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import product as words  # noqa: E402

from ldimkit import cells, product  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ODD = [[0 if j == i else 1 for j in range(6)] for i in reversed(range(6))]
EVEN = [[a, a, b, b, d, d] for a, b, d in words((0, 1), repeat=3)]


def fits(rows, parity):
    return (all(sum(r) % 2 == parity for r in rows)
            and all(product(r, s) % 2 == 0 for i, r in enumerate(rows) for s in rows[:i]))


assert len(ODD) == 6 and fits(ODD, 1) and len(EVEN) == 8 and fits(EVEN, 0)
ALL = [list(w) for w in words((0, 1), repeat=6)]
assert not any(fits([*ODD, w], 1) for w in ALL if w not in ODD)
assert not any(fits([*EVEN, w], 0) for w in ALL if w not in EVEN)
ALT = ("Two tables with a column for each of the people 1 to 6. The left table has six rows, and in each row all cells but "
       "one are filled. The right table has eight rows, and in each row the cells 1 and 2 are equal, 3 and 4 are equal, "
       "and 5 and 6 are equal.")


@figure("d7-ldim-opening", size=(FULL, 2.3), panels=2, aspect="equal", alt=ALT)
def opening(a, b):
    for c, rows in ((a, ODD), (b, EVEN)):
        top = len(rows) / 2
        cells(c, rows, at=(0, top))
        for j in range(6):
            c.label((j + 0.5, top + 0.45), str(j + 1), pos="center", size="footnotesize", color="muted")
