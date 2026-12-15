"""S4, Chapter 1, fig:s4-mil-count-time. Counting to a million, one number each second, with no sleep and no
stops, takes more than 11 days: a strip of 12 days, 11 of them full, and a part of the 12th.

Method: one day is 24 x 60 x 60 = 86 400 seconds. The code divides 1 000 000 by 86 400: 11 days and 49 600
seconds, which is 13 hours, 46 minutes and 40 seconds. The part of day 12 is drawn as 49 600 / 86 400 of a day.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import FILL  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

DAY = 24 * 60 * 60
assert DAY == 86_400
DAYS, REST = divmod(1_000_000, DAY)
assert (DAYS, REST) == (11, 49_600) and divmod(REST, 3600) == (13, 2800) and divmod(2800, 60) == (46, 40)
PART = F(REST, DAY)
W, H = 0.75, 0.7


@figure("s4-mil-count-time", size=(FULL, 1.3), alt="A strip of 12 boxes, one for each day. Days 1 to 11 are full, and a little more than half of day 12 is full: counting to a million, one number each second, takes 11 days and about 14 hours.")
def count_time(c):
    kid(c)
    for d in range(12):
        x = d * (W + 0.08)
        fill = float(PART) if d == DAYS else (1.0 if d < DAYS else 0.0)
        c.polygon([(x, 0), (x + W, 0), (x + W, H), (x, H)], color="ink", width=0.6, fill="white")
        if fill > 0:
            c.polygon([(x, 0), (x + W * fill, 0), (x + W * fill, H), (x, H)], color="ink", width=0.6, fill=FILL)
        c.text((x + W / 2, -0.25), str(d + 1), pos="center", size="small")
    c.text((-0.2, H / 2), "day", pos="left", size="normalsize")
