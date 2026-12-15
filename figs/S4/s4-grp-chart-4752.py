"""S4, Chapter 2, fig:s4-grp-chart-4752. (a) A place value chart with the number 4752: the digit 7 sits in the
hundreds place, and an arrow under each digit gives its value, 4000, 700, 50 and 2. (b) The 7 of 4752 as base ten
blocks: 7 flats of 100 each, so the 7 is worth 700.

Method: the value of each digit is the digit times 10 to the power of its place, computed from the digits of 4752;
the code checks that the values add back to 4752 and that the hundreds digit is 7.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import chart  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import base_ten, kid  # noqa: E402

N = 4752
D = [int(d) for d in str(N)]
VAL = [d * 10 ** (len(D) - 1 - i) for i, d in enumerate(D)]
assert VAL == [4000, 700, 50, 2] and sum(VAL) == N
HUND = 1                      # the index of the hundreds place, from the left
assert D[HUND] == 7
CW = 1.55


@figure("s4-grp-chart-4752", size=(FULL, 2.4), panels=2, ratios=(1.25, 1), share=False, alt="A place value chart with thousands, hundreds, tens and ones holding 4, 7, 5 and 2, with the values 4000, 700, 50 and 2 under the digits, and 7 flats of base ten blocks for the 7 hundreds.")
def chart_4752(a, b):
    kid(a)
    kid(b)
    xs = chart(a, str(N), ["thousands", "hundreds", "tens", "ones"], cw=CW, ch=0.8, hh=0.55, group=4,
               shade={HUND}, accent={HUND}, size="Large")
    for i, v in enumerate(VAL):
        x = xs[i] + CW / 2
        col = "accent" if i == HUND else "ink"
        a.arrow((x, -0.08), (x, -0.75), color=col, width=0.8)
        a.label((x, -0.8), str(v), pos="below", size="large", color=col, gap=1.0)
    a.caption = "the 7 is in the hundreds place"
    base_ten(b, hundreds=7, at=(0, 0), u=0.1, gap=0.12)
    b.label((3.75, -0.3), "7 \\times 100 = 700", pos="below", size="large", color="accent")
    b.caption = "7 hundreds"
