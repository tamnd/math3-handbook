"""S12, Chapter 8, fig:irr-paper. An A4 sheet, 210 mm by 297 mm, cut in half into two A5 sheets; the top A5 sheet is
cut in half again into two A6 sheets. Each sheet has its name, and the A4 sheet has its two sides.

Method: the sizes are the ISO sizes in millimetres, A4 = 210 x 297, A5 = 148 x 210, A6 = 105 x 148. The code checks
that the ratio of the long side to the short side is within 0.01 of sqrt(2) for each size, and draws 1 cm as 0.1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, MID  # noqa: E402

from mhb.figlib import figure  # noqa: E402

SIZES = {"A4": (210, 297), "A5": (148, 210), "A6": (105, 148)}
for w, h in SIZES.values():
    assert abs(h / w - 2 ** 0.5) < 0.01
W, H = (v / 100 for v in SIZES["A4"])


def rect(c, x0, y0, x1, y1, fill):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=0.8)


@figure("s12-irr-paper", size=(2.2, 2.6), alt="A portrait A4 sheet of 210 by 297 millimetres. A line across the middle cuts it into two A5 sheets. The upper A5 sheet is cut again by a vertical line into two A6 sheets.")
def paper(c):
    rect(c, 0, 0, W, H / 2, LIGHT)
    rect(c, 0, H / 2, W / 2, H, MID)
    rect(c, W / 2, H / 2, W, H, MID)
    c.text((W / 2, H / 4), "A5", size="large")
    c.text((W / 4, 3 * H / 4), "A6")
    c.text((3 * W / 4, 3 * H / 4), "A6")
    c.label((W / 2, 0), r"210\ \text{mm}", pos="below")
    c.label((W, H / 2), r"297\ \text{mm}", pos="right")
