"""S4, Chapter 3, fig:s4-rnd4-practice. Three number lines for the exercises, each with a point and its number, and
the dashed middle: (a) 6280 between 6000 and 7000, (b) 36 500 between 30 000 and 40 000, (c) 749 000 between 700 000
and 800 000. There are no hops: the reader finds the nearer end.

Method: round_line() of the kit with the hops off; the code checks the answers of the exercise with rnd(): 6000,
40 000 and 700 000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CASES = [(6280, 1000), (36500, 10000), (749000, 100000)]
assert [rnd(n, u) for n, u in CASES] == [6000, 40000, 700000]


@figure("s4-rnd4-practice", size=(FULL, 3.0), alt="Three number lines with a dashed middle and a point: 6280 between 6000 and 7000, 36 500 between 30 000 and 40 000, and 749 000 between 700 000 and 800 000.")
def practice(c):
    kid(c)
    for k, (n, u) in enumerate(CASES):
        y = -2.0 * k
        c.text((0, y + 0.5), f"({'abc'[k]})", pos="right", size="large")
        round_line(c, n, u, y=y, x0=1.0, length=12.0, hops=False)
