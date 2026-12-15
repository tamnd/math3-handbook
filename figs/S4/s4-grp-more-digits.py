"""S4, Chapter 2, fig:s4-grp-more-digits. A number line from 0 to 200 000 with a tick at each 10 000. The five-digit
numbers fill the band from 10 000 to 99 999, and the six-digit numbers start at 100 000. The points 98 765 and
102 345 sit on the two sides of 100 000.

Method: the bands run from 10**4 to 10**5 and from 10**5 on; the code checks the number of digits of each point and
that every five-digit number is less than every six-digit number (99 999 < 100 000).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, line_with_ticks, rect, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

P5, P6 = 98765, 102345
assert len(str(P5)) == 5 and len(str(P6)) == 6 and 99999 < 100000 and P5 < P6
SC = 12.5 / 200000


@figure("s4-grp-more-digits", size=(FULL, 1.6), alt="A number line from 0 to 200 000. A band from 10 000 to 99 999 holds the five-digit numbers, and a band from 100 000 on holds the six-digit numbers. The point 98 765 is in the first band and 102 345 is in the second.")
def more_digits(c):
    kid(c)
    X = line_with_ticks(c, 0, 200000, SC, 10000, every=10, size="normalsize")
    rect(c, X(10000), 0.35, X(100000), 0.75, fill=LIGHT, width=0.5)
    c.text(((X(10000) + X(100000)) / 2, 0.55), "five digits", size="normalsize")
    rect(c, X(100000), 0.35, X(200000) + 0.3, 0.75, fill=FILL, width=0.5)
    c.text(((X(100000) + X(200000)) / 2, 0.55), "six digits", size="normalsize")
    for v, pos in ((P5, "left"), (P6, "right")):
        c.circle((X(v), 0), 0.09, color=None, fill="accent")
        c.segment((X(v), 0), (X(v), 1.05), color="accent", width=0.6)
        c.label((X(v), 1.05), tex(v), pos="above " + pos, size="normalsize", color="accent", gap=1.0)
    c.path([(-0.3, -0.8), (X(200000) + 0.5, 1.6)], color=None)
