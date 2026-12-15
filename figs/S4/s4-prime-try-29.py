"""S4, Chapter 9, fig:prime-try-29. Is 29 prime? Put 29 counters in 2 rows, in 3 rows and in 5 rows. Each time some
counters are left over, drawn as rings: 1 for 2 rows, 2 for 3 rows and 4 for 5 rows.

Method: for k = 2, 3 and 5 the code takes divmod(29, k), draws k rows of the quotient and the remainder as rings in
the next column, and checks that no remainder is 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import counter, kid  # noqa: E402

N = 29
TRIES = {k: divmod(N, k) for k in (2, 3, 5)}
assert TRIES == {2: (14, 1), 3: (9, 2), 5: (5, 4)}
assert all(r > 0 for _, r in TRIES.values())
S = 0.36
R = 0.13


def rows(c, k, at):
    q, r = TRIES[k]
    x0, y0 = at
    for i in range(k):
        for j in range(q):
            counter(c, (x0 + j * S, y0 - i * S), R, "full")
    for i in range(r):
        counter(c, (x0 + q * S, y0 - i * S), R, "ring")
    return x0, y0 - (k - 1) * S


@figure("s4-prime-try-29", size=(FULL, 1.7), alt="Twenty nine counters in three tries. In 2 rows of 14, one counter is left over. In 3 rows of 9, two counters are left over. In 5 rows of 5, four counters are left over.")
def try29(c):
    kid(c, "normalsize")
    _, yb = rows(c, 2, (0, 0))
    c.text((15 * S + 0.3, -S / 2), "2 rows: 1 left", pos="right")
    _, yb = rows(c, 3, (0, yb - 0.75))
    c.text((10 * S + 0.3, yb + S), "3 rows: 2 left", pos="right")
    x5 = 15 * S + 3.4
    rows(c, 5, (x5, 0))
    c.text((x5 + 6 * S + 0.2, -2 * S), "5 rows: 4 left", pos="right")
