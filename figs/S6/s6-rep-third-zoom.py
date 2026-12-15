"""S6, Chapter 7, fig:rep-third-zoom. Where is 1/3? Three number lines, each a zoom of a tenth of the one above: 0 to 1
in tenths, 0.3 to 0.4 in hundredths, 0.33 to 0.34 in thousandths. On each line 1/3 sits a third of the way from 0.3,
0.33 and 0.333, and never on a tick.

Method: each line runs from lo to lo + 10^-k with lo the decimal of 1/3 cut after k - 1 places; the point is at 1/3,
computed as a Fraction, and the program checks that it is not on a tick.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dot, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

T = F(1, 3)
U = 9.0
LINES = []
for k in range(3):
    step = F(1, 10 ** (k + 1))
    lo = F(int(T * 10 ** k), 10 ** k)
    assert lo < T < lo + 10 * step and ((T - lo) / step).denominator != 1
    LINES.append((lo, step, k + 1))


@figure("s6-rep-third-zoom", size=(FULL, 2.6), alt="Three number lines. The first goes from 0 to 1 in tenths, the second from 0.3 to 0.4 in hundredths, and the third from 0.33 to 0.34 in thousandths. On each line the point one third is between two ticks.")
def third_zoom(c):
    kid(c)
    for r, (lo, step, places) in enumerate(LINES):
        y = 2.6 - 1.3 * r

        def X(v):
            return float((F(v) - lo) / (10 * step)) * U

        c.path([(-0.15, y), (U + 0.3, y)], color="ink", width=0.7, arrow="->")
        for i in range(11):
            v = lo + i * step
            big = i in (0, 10)
            c.segment((X(v), y - (0.17 if big else 0.1)), (X(v), y + (0.17 if big else 0.1)), color="ink",
                      width=0.8 if big else 0.5)
            if big or i % 5 == 0:
                c.label((X(v), y - 0.2), dec(v), pos="below",
                        size="normalsize", gap=0.6)
        dot(c, X(T), y, label=r"\tfrac{1}{3}", size="normalsize")
        if r < 2:
            nlo = LINES[r + 1][0]
            c.segment((X(nlo), y - 0.55), (0, y - 1.05), color="muted", width=0.5, dash="dashed")
            c.segment((X(nlo + step), y - 0.55), (U, y - 1.05), color="muted", width=0.5, dash="dashed")
