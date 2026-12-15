"""S6, Chapter 3, fig:rnd-chart-compare. A place value chart with the columns ones, tenths and hundredths and the
masses of the three pumpkins: 2.30 (Lan), 2.25 (Ben) and 2.08 (Kim), with the names on the left. The 0 that fills
the hundredths of 2.3 is grey. A frame marks the tenths column, the first place from the left where the digits are
not all the same.

Method: the rows are chart_digits() of each mass, with the empty hundredths of 2.3 filled by a 0; the program finds
the first column where the digits differ and frames it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, kid, place_chart, rect  # noqa: E402
from _s6_dpl import HEADS, chart_digits  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS = [("Lan", F(23, 10)), ("Ben", F(225, 100)), ("Kim", F(208, 100))]
CW, CH = 2.0, 0.75
digits = [chart_digits(v, 1, 2) for _, v in ROWS]
FILLED = [(r, j) for r, d in enumerate(digits) for j, x in enumerate(d) if x == ""]
assert FILLED == [(0, 2)]
FIRST = next(j for j in range(3) if len({d[j] for d in digits}) > 1)
assert FIRST == 1


@figure("s6-rnd-chart-compare", size=(WIDE, 2.4), alt="A place value chart with ones, tenths and hundredths. The rows are Lan 2.30, Ben 2.25 and Kim 2.08. The 0 at the end of 2.30 is grey. The tenths column is framed.")
def chart_compare(c):
    kid(c)
    rows = [[x if x != "" else "0" for x in d] for d in digits]
    xs = place_chart(c, HEADS[3:6], rows, cw=CW, ch=CH, point_after=0)
    n = len(rows)
    top = (n + 1) * CH
    for r, j in FILLED:
        yb = top - (r + 2) * CH
        rect(c, xs[j], yb, xs[j + 1], yb + CH, fill=GREY, width=0.5)
        c.label(((xs[j] + xs[j + 1]) / 2, yb + CH / 2), "0", pos="center")
    for r, (name, _) in enumerate(ROWS):
        c.text((xs[0] - 0.2, top - (r + 1.5) * CH), name, pos="left", size="large")
    rect(c, xs[FIRST] + 0.14, 0.06, xs[FIRST + 1] - 0.06, top - CH - 0.06, fill=None, color="accent", width=1.6)
