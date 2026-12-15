"""S6, Chapter 2, fig:dpl-zoom. Three number lines, one under the other. The top line goes from 0 to 1 in tenths.
The middle line stretches the piece from 0.3 to 0.4 and cuts it into hundredths. The bottom line stretches the piece
from 0.34 to 0.35 and cuts it into thousandths, with a dot at 0.347. Dashed lines join the ends of each piece to the
line below.

Method: each line is dnumline() over a piece of length 1, 1/10 and 1/100, drawn 9 units long (unit 9, 90 and 900);
the piece that the next line stretches is shaded on the line above.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LINES = [(F(0), F(1, 10)), (F(3, 10), F(1, 100)), (F(34, 100), F(1, 1000))]
POINT = F(347, 1000)
L = 9.0
for (lo, st), (lo2, st2) in zip(LINES, LINES[1:]):
    assert lo <= lo2 and lo2 + 10 * st2 <= lo + 10 * st and st2 * 10 == st
assert LINES[-1][0] <= POINT <= LINES[-1][0] + 10 * LINES[-1][1]


@figure("s6-dpl-zoom", size=(WIDE, 2.9), alt="Three number lines. The top one goes from 0 to 1 in tenths. The middle one stretches 0.3 to 0.4 into hundredths. The bottom one stretches 0.34 to 0.35 into thousandths and has a dot at 0.347.")
def zoom(c):
    kid(c)
    ys = [0.0, -1.7, -3.4]
    maps = []
    for (lo, st), y in zip(LINES, ys):
        X = dnumline(c, lo, lo + 10 * st, st, y=y, unit=L / float(10 * st), major=10 * st, small="small",
                     size="normalsize", over=0.3)
        maps.append(X)
    for i in range(2):
        lo2, st2 = LINES[i + 1]
        a, b = lo2, lo2 + 10 * st2
        X = maps[i]
        c.polygon([(X(a), ys[i] - 0.06), (X(b), ys[i] - 0.06), (X(b), ys[i] + 0.06), (X(a), ys[i] + 0.06)],
                  fill=SHADE, color="accent", width=0.6)
        Y = maps[i + 1]
        c.segment((X(a), ys[i] - 0.55), (Y(a), ys[i + 1] + 0.2), dash="dashed", width=0.5)
        c.segment((X(b), ys[i] - 0.55), (Y(b), ys[i + 1] + 0.2), dash="dashed", width=0.5)
    dot(c, maps[2](POINT), ys[2], label=dec(POINT))
