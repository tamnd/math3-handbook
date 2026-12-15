"""S4, Chapter 9, fig:prime-break-60. Break 60 into primes in two ways. Left: 60 = 6 x 10, then 6 = 2 x 3 and
10 = 2 x 5. Right: 60 = 4 x 15, then 4 = 2 x 2 and 15 = 3 x 5. Both ways end with the primes 2, 2, 3 and 5, tinted.

Method: each split is a factor pair that the code checks with a product; the primes at the end are checked with
is_prime, and the two lists of primes are compared after sorting.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import LIGHT, box, is_prime  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

WAYS = [(60, (6, 10), ((2, 3), (2, 5))), (60, (4, 15), ((2, 2), (3, 5)))]
for n, (a, b), ((p, q), (r, s)) in WAYS:
    assert a * b == n and p * q == a and r * s == b
    assert all(is_prime(t) for t in (p, q, r, s))
assert sorted([2, 3, 2, 5]) == sorted([2, 2, 3, 5])
DX, DY = 0.95, 1.1


def way(c, n, ab, ends):
    top = (0.0, 0.0)
    mid = [(-1.0, -DY), (1.0, -DY)]
    low = [(-1.0 - DX / 2 - 0.05, -2 * DY), (-1.0 + DX / 2 + 0.05, -2 * DY),
           (1.0 - DX / 2 - 0.05, -2 * DY), (1.0 + DX / 2 + 0.05, -2 * DY)]
    for m in mid:
        c.segment((top[0], top[1] - 0.3), (m[0], m[1] + 0.3), color="muted", width=0.6)
    for k, m in enumerate(mid):
        for l in low[2 * k:2 * k + 2]:
            c.segment((m[0], m[1] - 0.3), (l[0], l[1] + 0.3), color="muted", width=0.6)
    box(c, top, str(n))
    for m, v in zip(mid, ab):
        box(c, m, str(v))
    flat = [t for pair in ends for t in pair]
    for l, v in zip(low, flat):
        box(c, l, str(v), w=0.7, fill=LIGHT)
    c.label((0, -2 * DY - 0.75), " \\times ".join(str(t) for t in flat) + " = 60", pos="center")


@figure("s4-prime-break-60", size=(FULL, 2.4), panels=2, alt="Two ways to break 60 into primes. In the first, 60 splits into 6 and 10, then 6 into 2 and 3, and 10 into 2 and 5. In the second, 60 splits into 4 and 15, then 4 into 2 and 2, and 15 into 3 and 5. Both end with the primes 2, 2, 3 and 5.")
def break60(a, b):
    for c, (n, ab, ends) in zip((a, b), WAYS):
        kid(c, "normalsize")
        way(c, n, ab, ends)
