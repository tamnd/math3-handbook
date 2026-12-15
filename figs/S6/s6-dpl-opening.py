"""S6, Chapter 2, fig:dpl-opening. Stacks of paper drawn to scale from the side: 1 sheet, 10 sheets, 100 sheets and
1000 sheets, where one sheet is 0.1 mm thick. A brace beside each stack gives its height: 0.1 mm, 1 mm, 10 mm and
100 mm.

Method: the height of n sheets is n x 1/10 mm, computed as a Fraction and drawn at 0.03 units for each millimetre;
the label of each brace is dec() of that height.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SHEET = F(1, 10)  # mm
COUNTS = [1, 10, 100, 1000]
U = 0.03  # drawing units for 1 mm
W = 1.6
HEIGHTS = [n * SHEET for n in COUNTS]
assert HEIGHTS == [F(1, 10), 1, 10, 100]


@figure("s6-dpl-opening", size=(WIDE, 2.6), alt="Four stacks of paper seen from the side, drawn to scale. One sheet is 0.1 mm thick, 10 sheets are 1 mm, 100 sheets are 10 mm and 1000 sheets are 100 mm high.")
def opening(c):
    kid(c)
    c.segment((-0.3, 0), (4 * 2.9 - 0.4, 0), color="ink", width=0.8)
    for i, (n, hmm) in enumerate(zip(COUNTS, HEIGHTS)):
        x = i * 2.9
        h = float(hmm) * U
        if n == 1:
            c.segment((x, 0.012), (x + W, 0.012), color="accent", width=1.2)
        else:
            rect(c, x, 0, x + W, h, fill=LIGHT)
            step = hmm / 10
            for m in range(1, 10):
                yy = float(step * m) * U
                if h > 0.4:
                    c.segment((x, yy), (x + W, yy), width=0.3)
        c.text((x + W / 2, -0.12), f"{n} sheet" + ("s" if n > 1 else ""), pos="below", size="normalsize")
        lab = dec(hmm) + r"\ \text{mm}"
        if h > 0.3:
            c.brace((x + W + 0.1, h), (x + W + 0.1, 0), lab)
        else:
            c.label((x + W / 2, max(h, 0.02) + 0.1), lab, pos="above")
