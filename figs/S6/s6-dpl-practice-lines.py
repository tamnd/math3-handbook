"""S6, Chapter 2, fig:dpl-practice-lines. Two number lines for the exercises: (a) from 0.6 to 0.7 in hundredths, with
the points A at 0.62 and B at 0.68; (b) from 2.4 to 2.41 in thousandths, with the points C at 2.403 and D at 2.409.
Only the two ends of each line have their numbers.

Method: the points are Fractions on lines drawn with dnumline() and no labels, then the two end labels; the program
checks that each point is on a tick.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LINES = [(F(6, 10), F(1, 100), {"A": F(62, 100), "B": F(68, 100)}),
         (F(240, 100), F(1, 1000), {"C": F(2403, 1000), "D": F(2409, 1000)})]
for lo, st, pts in LINES:
    for v in pts.values():
        assert lo < v < lo + 10 * st and ((v - lo) / st).denominator == 1


@figure("s6-dpl-practice-lines", size=(WIDE, 1.9), alt="Two number lines. The first goes from 0.6 to 0.7 in hundredths, with points A and B. The second goes from 2.4 to 2.41 in thousandths, with points C and D.")
def practice_lines(c):
    kid(c)
    for i, (lo, st, pts) in enumerate(LINES):
        y = -1.6 * i
        X = dnumline(c, lo, lo + 10 * st, st, y=y, unit=9.0 / float(10 * st), label_every=100, major=10 * st)
        c.label((X(lo + 10 * st), y - 0.2), dec(lo + 10 * st), pos="below", gap=1.0)
        for name, v in pts.items():
            dot(c, X(v), y, label=name)
        c.text((-0.6, y), f"({'ab'[i]})", pos="left", size="normalsize")
