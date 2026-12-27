"""S4, Chapter 3, fig:s4-rnd4-opening. Lan, Ben and Kim at a football match. The board of the stadium shows the
exact number of people, 24 873; the next day the newspaper says "About 25 000 people at the match".

Method: the newspaper number is the board number rounded to the nearest thousand with rnd() of the kit; the code
checks that it is 25 000 and that it is 127 away from the exact number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import FILL, LIGHT, child, rnd, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 24873
R = rnd(N, 1000)
assert R == 25000 and R - N == 127


@figure("s4-rnd4-opening", size=(FULL, 2.6), alt="Lan, Ben and Kim stand next to the board of a stadium that shows 24 873 people. Beside it a newspaper page says: About 25 000 people at the match.")
def opening(c):
    kid(c)
    for i, name in enumerate(("Lan", "Ben", "Kim")):
        child(c, 0.5 + 1.05 * i, 0.3, name, s=1.45)
    # the board of the stadium on two legs
    x0, x1 = 3.4, 8.2
    c.rounded_rect(x0, 2.0, x1, 4.2, 0.15, color="ink", width=1.2, fill=FILL)
    c.segment((x0 + 0.7, 2.0), (x0 + 0.7, 0.3), color="ink", width=1.2)
    c.segment((x1 - 0.7, 2.0), (x1 - 0.7, 0.3), color="ink", width=1.2)
    c.text(((x0 + x1) / 2, 3.75), "People today", size="large")
    c.rounded_rect(x0 + 0.4, 2.3, x1 - 0.4, 3.35, 0.1, color="ink", width=0.8, fill="white")
    c.label(((x0 + x1) / 2, 2.82), tex(N), pos="center", size="Huge")
    # the newspaper
    p0, p1 = 9.0, 13.3
    c.polygon([(p0, 0.3), (p1, 0.3), (p1, 4.2), (p0, 4.2)], color="ink", width=0.8, fill=LIGHT)
    c.text(((p0 + p1) / 2, 3.75), "The Town News", size="large")
    c.segment((p0 + 0.2, 3.45), (p1 - 0.2, 3.45), color="ink", width=0.6)
    c.text(((p0 + p1) / 2, 3.05), "About", size="Large")
    c.label(((p0 + p1) / 2, 2.45), tex(R), pos="center", size="Huge", color="accent")
    c.text(((p0 + p1) / 2, 1.85), "people at the match", size="normalsize")
    for k in range(4):
        y = 1.35 - 0.28 * k
        c.segment((p0 + 0.3, y), (p1 - 0.3 - (0.9 if k == 3 else 0), y), color="ink", width=0.4)
