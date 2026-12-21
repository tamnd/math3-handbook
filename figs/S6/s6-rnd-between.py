"""S6, Chapter 3, fig:rnd-between. Two number lines. The top line goes from 0.3 to 0.4 in hundredths, with a dot at
0.35, in the middle. The bottom line stretches the piece from 0.35 to 0.36 and cuts it into thousandths, with a dot
at 0.355. Dashed lines join the ends of the piece to the line below. There is always a decimal between two decimals.

Method: dnumline() over a piece of length 1/10 and 1/100, both 9 units long; each dot is the middle of its line,
(lo + hi) / 2, computed with Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import FILL, WIDE, figure  # noqa: E402

LINES = [(F(3, 10), F(1, 100)), (F(35, 100), F(1, 1000))]
MIDS = [lo + 5 * st for lo, st in LINES]
assert MIDS == [F(35, 100), F(355, 1000)] and LINES[1][0] == MIDS[0]
L = 9.0


@figure("s6-rnd-between", size=(WIDE, 2.1), alt="Two number lines. The top one goes from 0.3 to 0.4 in hundredths with a dot at 0.35. The bottom one stretches 0.35 to 0.36 into thousandths with a dot at 0.355.")
def between(c):
    kid(c)
    ys = [0.0, -1.8]
    maps = []
    for (lo, st), y, m in zip(LINES, ys, MIDS):
        X = dnumline(c, lo, lo + 10 * st, st, y=y, unit=L / float(10 * st), major=10 * st, small="small",
                     size="normalsize", over=0.3)
        maps.append(X)
        dot(c, X(m), y, label=dec(m))
    X, Y = maps
    a, b = LINES[1][0], LINES[1][0] + 10 * LINES[1][1]
    band = [(X(a), -0.06), (X(b), -0.06), (X(b), 0.06), (X(a), 0.06)]
    c.polygon(band, fill=SHADE, color=None, layer=FILL)    # under the line, so the line shows through
    c.polygon(band, color="accent", width=0.6)
    c.segment((X(a), -0.55), (Y(a), ys[1] + 0.2), dash="dashed", width=0.5)
    c.segment((X(b), -0.55), (Y(b), ys[1] + 0.2), dash="dashed", width=0.5)
