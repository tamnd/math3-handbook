"""S4, milestone check, fig:s4-mile-line. For question 1, a number line from 0 to 100 000 with a long tick at each ten
thousand and the points A at 30 000 and B at 75 000, halfway between 70 000 and 80 000.

Method: the line from the kit of Chapter 1 with one unit as 0.00009 in; the code checks that A lies on a tick and
that B is the middle of its two ticks.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import line, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POINTS = {"A": 30_000, "B": 75_000}
assert POINTS["A"] % 10_000 == 0 and POINTS["B"] == (70_000 + 80_000) // 2


@figure("s4-mile-line", size=(FULL, 1.2), alt="A number line from 0 to 100 000 with ticks at each ten thousand. An arrow marks A at the fourth tick, 30 000. An arrow marks B halfway between 70 000 and 80 000.")
def mile_line(c):
    X = line(c, 0, 100_000, 10_000, 9.0 / 100_000, size="small", fmt=tex, every=2)
    for name, v in POINTS.items():
        c.arrow((X(v), 0.75), (X(v), 0.2), color="accent", width=0.9)
        c.label((X(v), 0.75), name, pos="above", size="normalsize", math=False, gap=1)
