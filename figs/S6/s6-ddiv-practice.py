"""S6, Chapter 6, fig:ddiv-practice. Two number lines for the exercises: (a) from 0 to 3 in tenths with hops of 0.6
from 0 to 3; (b) from 0 to 1 in hundredths, labelled every 0.25, with hops of 0.25 from 0 to 1.

Method: the number of hops is end / step, checked to be a whole number; the hops start at 0.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, hop, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LINES = [(3, F(3, 5), "0.1", 5, "1"), (1, F(1, 4), "0.05", 5, "0.25")]
for end, step, *_ in LINES:
    assert (end / step).denominator == 1


@figure("s6-ddiv-practice", size=(FULL, 2.0), alt="Two number lines. (a) From 0 to 3 in tenths, with 5 hops of 0.6. (b) From 0 to 1 in steps of 0.05, with 4 hops of 0.25.")
def practice(c):
    kid(c)
    for r, (end, step, tick, every, major) in enumerate(LINES):
        y = 1.5 - 1.5 * r
        X = dnumline(c, 0, end, tick, y=y, unit=12.0 / (end * 2.2) if end > 1 else 5.4, label_every=every,
                     small="normalsize", major=major)
        for k in range(int(end / step)):
            hop(c, X(k * step), X((k + 1) * step), y=y, height=0.45)
        c.text((-0.5, y + 0.3), "(a)" if r == 0 else "(b)", pos="left", size="normalsize")
