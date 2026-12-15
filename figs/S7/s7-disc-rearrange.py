"""S7, Chapter 9, fig:disc-rearrange. The sectors of a circle laid top to bottom, for 8, 16 and 32 sectors. The
light sectors (from the bottom half) have the arc at the bottom, and the dark ones (from the top half) have the arc
at the top. The more sectors, the closer the shape comes to a parallelogram with a base of half the circumference
and a height of the radius.

Method: strip() from the helper lays the sectors; neighbours share a straight side (asserted in the helper). The
asserts here check that the pieces still have the area of the circle, and that the base and the height come close
to pi x r and r: for 32 sectors the base is within 0.2 % of pi x r and the height within 0.5 % of r.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, SHADE, kid, shoelace, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 2.0
ROWS = [(n, -3.0 * i) for i, n in enumerate((8, 16, 32))]
for n, y in ROWS:
    d, u, base, h = strip(n, R, 0, y)
    assert abs(sum(shoelace(p) for p in d + u) - math.pi * R * R) < 0.01 * math.pi * R * R
    assert base < math.pi * R and h < R
    if n == 32:
        assert math.pi * R - base < 0.002 * math.pi * R and R - h < 0.005 * R


@figure("s7-disc-rearrange", size=(WIDE, 2.4), alt="Three rows. In each row the sectors of a circle lie side by side, one with its tip up and the next with its tip down. With 8 sectors the top and the bottom are wavy. With 16 they are less wavy, and with 32 the shape looks almost like a parallelogram.")
def disc_rearrange(c):
    kid(c)
    for n, y in ROWS:
        d, u, base, h = strip(n, R, 0, y)
        for p in d:
            c.polygon(p, fill=LIGHT, width=0.5)
        for p in u:
            c.polygon(p, fill=SHADE, width=0.5)
        c.text((-0.3, y + h / 2), f"{n} sectors", pos="left")
