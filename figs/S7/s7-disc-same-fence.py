"""S7, Chapter 9, fig:disc-same-fence. Three pens, each with 62.8 m of fence. (a) A rectangle 21.4 m by 10 m: area
214 square metres. (b) A square with sides of 15.7 m: area 246.49 square metres. (c) A circle of radius 10 m: its
circumference is 2 x 3.14 x 10 = 62.8 m and its area 314 square metres, the most of the three.

Method: drawn to the same scale (1 unit = 1 m). The asserts check that each fence is 62.8 m and the three areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, PI, circ, close, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

RL, RW, SQ, R = 21.4, 10, 15.7, 10
assert close(2 * (RL + RW), 62.8) and close(4 * SQ, 62.8) and close(2 * PI * R, 62.8)
assert close(RL * RW, 214) and close(SQ * SQ, 246.49) and close(circ(R), 314)
assert RL * RW < SQ * SQ < circ(R)


@figure("s7-disc-same-fence", size=(FULL, 1.2), panels=3, ratios=(21.4, 15.7, 20), share=True, alt="Three pens drawn to the same scale, each with a fence 62.8 m long. (a) A rectangle 21.4 m by 10 m. (b) A square with sides of 15.7 m. (c) A circle with a radius of 10 m.")
def disc_same_fence(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.polygon([(0, 0), (RL, 0), (RL, RW), (0, RW)], fill=LIGHT, width=0.9)
    a.text((RL / 2, 0), "21.4 m", pos="below")
    a.text((0, RW / 2), "10 m", pos="left")
    a.view(-4, RL, -2, 20)
    a.caption = "a rectangle: 214 m$^2$"
    b.polygon([(0, 0), (SQ, 0), (SQ, SQ), (0, SQ)], fill=LIGHT, width=0.9)
    b.text((SQ / 2, 0), "15.7 m", pos="below")
    b.caption = "a square: 246.49 m$^2$"
    c.circle((R, R), R, fill=LIGHT, width=0.9)
    c.segment((R, R), (2 * R, R), width=0.8)
    c.text((R, 0), "radius 10 m", pos="below")
    c.caption = "a circle: 314 m$^2$"
