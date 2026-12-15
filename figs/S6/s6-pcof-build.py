"""S6, Chapter 10, fig:pcof-build. A bar for 400 cut into 10 equal parts of 40, so each part is 10 %. Three parts are
shaded: 30 % is 120. Half of the next part is hatched: 5 % is 20. Together they make 35 %, which is 140.

Method: bar_model() with 10 parts of 40; the half part is a hatched rect(); the asserts check 3 x 40 = 120,
40 / 2 = 20 and 120 + 20 = 35 / 100 x 400.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, bar_model, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLE = 400
TEN = WHOLE // 10
assert 3 * TEN == 120 and TEN // 2 == 20 and 3 * TEN + TEN // 2 == F(35, 100) * WHOLE == 140
U = 0.014
H = 0.6


@figure("s6-pcof-build", size=(WIDE, 1.7), alt="A bar for 400 cut into 10 parts of 40. Three parts are shaded, 30 percent, which is 120. Half of the next part is hatched, 5 percent, which is 20.")
def build(c):
    kid(c)
    xs = bar_model(c, [TEN] * 10, labels=["40"] * 3 + [""] * 7, unit=U, h=H, shade={0, 1, 2},
                   total="400 = 100\\,\\%", size="normalsize")
    xm = (xs[3] + xs[4]) / 2
    rect(c, xs[3], 0.0, xm, H, fill=LIGHT, width=0.5)
    hatch(c, xs[3], 0.0, xm, H, step=0.1)
    rect(c, xs[3], 0.0, xs[4], H, fill=None, width=0.8)
    c.brace((xs[3], -0.1), (xs[0], -0.1), "30\\,\\% = 120", size="normalsize")
    c.segment((xm, -0.05), (xm, -0.35), color="muted", width=0.5)
    c.label((xm + 0.05, -0.35), "5\\,\\% = 20", pos="below", size="normalsize")
