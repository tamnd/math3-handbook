"""S5, Chapter 6, fig:common-multiples. A number line from 0 to 24. Hops of 4 above the line land on the multiples of
4; hops of 6 under the line land on the multiples of 6. The two kinds of hops meet at 12 and at 24, the common
multiples; 12 is the first.

Method: the program lists the multiples of 4 and of 6 up to 24 and checks that the common ones are 12 and 24.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TOP = 24
M4 = set(range(4, TOP + 1, 4))
M6 = set(range(6, TOP + 1, 6))
COMMON = sorted(M4 & M6)
assert COMMON == [12, 24]


@figure("s5-common-multiples", size=(FULL, 1.9), alt="A number line from 0 to 24. Hops of 4 above the line land on 4, 8, 12, 16, 20 and 24. Hops of 6 below the line land on 6, 12, 18 and 24. Both kinds of hops land on 12 and on 24.")
def multiples(c):
    kid(c, "normalsize")
    X = numline(c, 0, TOP, 1, unit=0.33, below="none", above="none", arrows="->")
    for v in sorted({0} | M4 | M6):
        c.label((X(v), -0.95 if v in M6 and v not in M4 else -0.95), str(v), pos="below", gap=0.5)
    prev = 0
    for v in sorted(M4):
        hop(c, X(prev), X(v), height=0.45, label=None, size="normalsize")
        prev = v
    prev = 0
    for v in sorted(M6):
        hop(c, X(prev), X(v), height=0.45, below=True, color="ink", size="normalsize")
        prev = v
    for v in COMMON:
        dot(c, X(v), 0.0)
    c.text((X(TOP) + 0.6, 0.35), "hops of 4", pos="right")
    c.text((X(TOP) + 0.6, -0.35), "hops of 6", pos="right")
