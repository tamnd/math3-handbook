"""S4, Chapter 3, fig:s4-rnd4-nine. Rounding 9960 to the nearest hundred. (Top) On the line from 9900 to 10 000,
9960 is 60 from 9900 and 40 from 10 000, so it rounds up to 10 000. (Bottom) In the chart, 99 hundreds and one more
hundred make 100 hundreds: the 9s turn into 0s and a new digit 1 comes on the left.

Method: round_line() of the kit for the line; the code checks rnd(9960, 100) = 10 000 and that the number of
hundreds goes from 99 to 100.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import chart, rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 9960
R = rnd(N, 100)
assert R == 10000 and N // 100 == 99 and R // 100 == 100
HEADS = ["TTh", "Th", "H", "T", "O"]


@figure("s4-rnd4-nine", size=(FULL, 3.0), alt="A number line from 9900 to 10 000 with 9960 on it, 60 from 9900 and 40 from 10 000. Under it two place value charts: 9960 and 10 000.")
def nine(c):
    kid(c)
    round_line(c, N, 100, y=0.0, x0=0.5, length=12.5)
    y = -4.0
    chart(c, " " + str(N), HEADS, at=(1.2, y), cw=0.8, ch=0.75, hh=0.5, gap=0.2, shade={1, 2},
          size="Large", head_size="small")
    c.arrow((5.8, y + 0.6), (7.4, y + 0.6), color="accent", width=1.2)
    c.text((6.6, y + 0.95), "round up", size="small", color="accent")
    chart(c, str(R), HEADS, at=(8.0, y), cw=0.8, ch=0.75, hh=0.5, gap=0.2, accent={0, 1, 2},
          size="Large", head_size="small")
