"""D1, Chapter 1, fig:double-count-matrix. A table of 0s and 1s for 4 members and 5 activities, with its sums.

Row i is member i and column j is activity j; a filled cell with 1 means that the member takes part in the activity.
The row sums stand on the right and the column sums below. The method: the program computes both lists of sums from
the table, and checks that they differ as lists but have the same total, the number of 1s (here 11).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell  # noqa: E402

from mhb.figlib import figure  # noqa: E402

TABLE = [
    [1, 1, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 0, 1],
]
ROWS = [sum(r) for r in TABLE]
COLS = [sum(r[j] for r in TABLE) for j in range(len(TABLE[0]))]
ONES = sum(v for r in TABLE for v in r)
assert sum(ROWS) == sum(COLS) == ONES == 11
assert sorted(ROWS) != sorted(COLS)

ALT = ("A grid of 4 rows and 5 columns of 0s and 1s; the cells with 1 are filled. The rows are the members 1 to 4 "
       "and the columns the activities 1 to 5. The rows are 1 1 0 1 0, 0 1 1 0 0, 1 0 1 1 1 and 0 1 0 0 1. The row "
       "sums 3, 2, 4, 2 stand on the right and add up to 11; the column sums 2, 3, 2, 2, 2 stand below and add up "
       "to 11.")

S = 0.34


@figure("d1-double-count-matrix", size=(3.0, 2.3), alt=ALT)
def matrix(c):
    m, n = len(TABLE), len(TABLE[0])
    for i, row in enumerate(TABLE):
        y = -(i + 1) * S
        c.label((-0.08, y + S / 2), str(i + 1), pos="left", color="muted", size="footnotesize")
        for j, v in enumerate(row):
            cell(c, j * S, y, S, v == 1, text=str(v), size="footnotesize")
        c.label((n * S + 0.12, y + S / 2), str(ROWS[i]), pos="right", color="accent")
    for j in range(n):
        c.label((j * S + S / 2, 0.06), str(j + 1), pos="above", color="muted", size="footnotesize")
        c.label((j * S + S / 2, -m * S - 0.1), str(COLS[j]), pos="below", color="accent")
    c.label((n * S + 0.12, -m * S - 0.1), r"\Sigma = " + str(ONES), pos="below right")
    c.text((-0.5, -m * S / 2), "members", pos="left")
    c.text((n * S / 2, 0.42), "activities", pos="center")
