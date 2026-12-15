"""S4, Chapter 7, fig:s4-ord-bracket-arrays. Brackets in pictures: (a) (5 + 3) x 4, 4 rows of 5 counters and 3 rings,
32 in all; (b) 3 x (4 + 5), 3 rows of 4 counters and 5 rings, 27 in all.

Method: each row is the sum in the brackets, drawn as counters of two kinds; the code counts all the counters and
checks the count against the value of the expression with the brackets first.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import value  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import counter, kid  # noqa: E402

CASES = [(4, 5, 3, ["(", "5", "+", "3", ")", "x", "4"]), (3, 4, 5, ["3", "x", "(", "4", "+", "5", ")"])]
assert value(CASES[0][3]) == 32 and value(CASES[1][3]) == 27
S, R = 0.5, 0.18


def rows(c, n, p, q):
    count = 0
    for i in range(n):
        for j in range(p + q):
            x = j * S + (0.25 if j >= p else 0.0)
            counter(c, (x, -i * S), R, "full" if j < p else "ring")
            count += 1
    c.label(((p - 1) * S / 2, 0.25), str(p), pos="above", gap=2)
    c.label(((p + (q - 1) / 2) * S + 0.25, 0.25), str(q), pos="above", gap=2)
    c.label((-0.3, -(n - 1) * S / 2), str(n), pos="left", gap=2)
    return count


@figure("s4-ord-bracket-arrays", size=(FULL, 2.1), panels=2, alt="Two pictures of counters. First, 4 rows, each with 5 full counters and 3 rings. Second, 3 rows, each with 4 full counters and 5 rings.")
def bracket_arrays(a, b):
    for c, (n, p, q, toks) in zip((a, b), CASES):
        kid(c)
        assert rows(c, n, p, q) == value(toks)
    a.caption = "$(5 + 3) \\times 4 = 32$"
    b.caption = "$3 \\times (4 + 5) = 27$"
