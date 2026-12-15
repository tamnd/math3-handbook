"""S4, Chapter 7, fig:s4-ord-practice. Three pictures for an exercise: write one expression for each. (a) 4 rows of 5
counters and 3 more rings: 4 x 5 + 3 = 23. (b) 2 rows of 3 counters and 4 rings: 2 x (3 + 4) = 14. (c) 3 rows of 6
counters with 4 of them crossed out: 3 x 6 - 4 = 14.

Method: each picture is drawn from its numbers, and the code counts what it draws (the counters that are not crossed
out) and checks each count against the value of its expression.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import value  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import counter, kid  # noqa: E402

S, R = 0.5, 0.18


def grid(c, rows, cols, kind=lambda i, j: "full", at=(0.0, 0.0)):
    n = 0
    for i in range(rows):
        for j in range(cols):
            k = kind(i, j)
            p = (at[0] + j * S, at[1] - i * S)
            counter(c, p, R, "ring" if k == "cross" else k)
            if k == "cross":
                c.segment((p[0] - R - 0.05, p[1] - R - 0.05), (p[0] + R + 0.05, p[1] + R + 0.05), color="ink", width=1.2)
            else:
                n += 1
    return n


@figure("s4-ord-practice", size=(FULL, 1.6), panels=3, ratios=(1.2, 1.25, 1.2), alt="Three pictures of counters. First, 4 rows of 5 full counters and 3 rings beside them. Second, 2 rows, each with 3 full counters and 4 rings. Third, 3 rows of 6 counters, and the last 4 counters are crossed out.")
def practice(a, b, c):
    for p in (a, b, c):
        kid(p)
    n = grid(a, 4, 5) + grid(a, 3, 1, lambda i, j: "ring", at=(5 * S + 0.3, -0.25))
    assert n == value(["4", "x", "5", "+", "3"]) == 23
    n = grid(b, 2, 7, lambda i, j: "full" if j < 3 else "ring")
    assert n == value(["2", "x", "(", "3", "+", "4", ")"]) == 14
    n = grid(c, 3, 6, lambda i, j: "cross" if i * 6 + j >= 14 else "full")
    assert n == value(["3", "x", "6", "-", "4"]) == 14
