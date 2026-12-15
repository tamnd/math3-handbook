"""S4, Chapter 9, fig:prime-practice. Three numbers to break into primes, with empty boxes to fill. (a) 18 splits
into 2 and a box, and the box into two more boxes. (b) 45 splits into a box and 9. (c) 100 splits into 10 and 10.

Method: the hidden numbers are 9 = 3 x 3 for 18 = 2 x 9, 5 for 45 = 5 x 9 with 9 = 3 x 3, and 10 = 2 x 5; the code
checks each product and that the ends are prime.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import LIGHT, box, is_prime  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 2 * 9 == 18 and 3 * 3 == 9 and 5 * 9 == 45 and 10 * 10 == 100 and 2 * 5 == 10
assert all(is_prime(p) for p in (2, 3, 5))
DY = 1.1
Q = ""


def split(c, top, left, right, ends_left, ends_right):
    mid = [(-0.95, -DY), (0.95, -DY)]
    c.segment((0, -0.3), (mid[0][0], -DY + 0.3), color="muted", width=0.6)
    c.segment((0, -0.3), (mid[1][0], -DY + 0.3), color="muted", width=0.6)
    box(c, (0, 0), top)
    for (x, y), v, ends in zip(mid, (left, right), (ends_left, ends_right)):
        box(c, (x, y), v)
        if ends:
            for dx, e in zip((-0.45, 0.45), ends):
                c.segment((x, y - 0.3), (x + dx, y - DY + 0.3), color="muted", width=0.6)
                box(c, (x + dx, y - DY), e, w=0.6, fill=LIGHT)


@figure("s4-prime-practice", size=(FULL, 1.9), panels=3, alt="Three numbers that split into boxes. 18 splits into 2 and an empty box, and the empty box splits into two more empty boxes. 45 splits into an empty box and 9, and 9 splits into two empty boxes. 100 splits into 10 and 10, and each 10 splits into two empty boxes.")
def practice(a, b, c):
    for k in (a, b, c):
        kid(k, "normalsize")
    split(a, "18", "2", Q, None, (Q, Q))
    split(b, "45", Q, "9", None, (Q, Q))
    split(c, "100", "10", "10", (Q, Q), (Q, Q))
