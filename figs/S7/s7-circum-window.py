"""S7, Chapter 8, fig:circum-window. A window made of a rectangle 1 m wide and 1.5 m high with a semicircle on top.
The frame goes all round it: 1.5 m up, half of 3.14 m over the top, which is 1.57 m, and 1.5 m down, with 1 m at
the bottom. That is 5.57 m.

Method: one drawing unit is 1 m. The asserts check the drawn outline (sides and arc) against 1.5 + 1 + 1.5 + pi / 2
and the label against 3.14.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, circ, kid, length  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

W, H = 1.0, 1.5
TOP = circ((W / 2, H), W / 2, 0, 180, n=240)
OUT = [(0, H), (0, 0), (W, 0), (W, H)] + TOP[:-1]          # from the top left, down, across, up and over
assert abs(length(OUT, closed=True) - (2 * H + W + math.pi * W / 2)) < 1e-4
assert abs(2 * H + W + PI * W / 2 - 5.57) < 1e-9


@figure("s7-circum-window", size=(HALF, 2.4), alt="A window: a rectangle 1 m wide and 1.5 m high with a semicircle on top. The frame goes all round it.")
def circum_window(c):
    kid(c)
    c.polygon(OUT, fill=LIGHT, color=None)
    c.segment((0, H), (W, H), color="muted", width=0.5)
    c.segment((W / 2, 0), (W / 2, H + W / 2), color="muted", width=0.5)
    c.segment((0, H / 2), (W, H / 2), color="muted", width=0.5)
    c.path([(0, H), (0, 0), (W, 0), (W, H)], color="ink", width=1.6)
    c.path(TOP, color="accent", width=1.6)
    c.text((W / 2, -0.05), "1 m", pos="below")
    c.text((-0.05, H / 2), "1.5 m", pos="left")
    c.text((W + 0.05, H / 2), "1.5 m", pos="right")
    c.text((W / 2 + 0.42, H + 0.38), "half a circle", pos="right")
