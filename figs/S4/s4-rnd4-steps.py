"""S4, Chapter 3, fig:s4-rnd4-steps. The steps to round 24 873 to the nearest thousand, in three place value charts.
(a) Find the rounding place: the thousands digit, 4, is outlined. (b) Look at the next digit on its right, the
hundreds digit 8, which is shaded: it is 5 or more, so round up. (c) The thousands digit goes up by one, 4 becomes 5,
and every digit on its right becomes 0: 25 000.

Method: the rounded number comes from rnd() of the kit and is checked against the rule: add one to the rounding
place when the next digit is 5 or more, and write zeros after it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import chart, rect, rnd  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, UNIT = 24873, 1000
S = str(N)
PLACE = len(S) - 4  # the index of the thousands digit, from the left
NEXT = PLACE + 1
assert S[PLACE] == "4" and int(S[NEXT]) >= 5
R = (int(S[: PLACE + 1]) + 1) * UNIT
assert R == rnd(N, UNIT) == 25000
HEADS = ["TTh", "Th", "H", "T", "O"]
CW, CH, HH = 0.85, 0.75, 0.5


@figure("s4-rnd4-steps", size=(FULL, 1.45), panels=3, alt="Three place value charts. In the first, the thousands digit 4 of 24 873 is outlined. In the second, the hundreds digit 8 next to it is shaded. In the third, the number is 25 000.")
def steps(a, b, c):
    for k, cv in enumerate((a, b, c)):
        kid(cv)
        digits = S if k < 2 else str(R)
        xs = chart(cv, digits, HEADS, cw=CW, ch=CH, hh=HH, group=3, gap=0.15, shade={NEXT} if k == 1 else (),
                   accent={PLACE} if k != 1 else (), size="Large", head_size="small")
        rect(cv, xs[PLACE] - 0.05, -0.05, xs[PLACE] + CW + 0.05, CH + 0.05, fill=None, color="accent", width=1.6)
        if k == 1:
            cv.arrow((xs[NEXT] + CW / 2, -0.6), (xs[NEXT] + CW / 2, -0.08), color="accent", width=1.0)
            cv.text((xs[NEXT] + CW / 2, -0.85), "5 or more", size="small", color="accent")
        else:
            cv.path([(xs[0], -0.9), (xs[0], -0.9)], color=None)
    a.caption = "Find the place"
    b.caption = "Look to the right"
    c.caption = "Round up"
