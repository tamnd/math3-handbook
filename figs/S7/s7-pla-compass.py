"""S7, Chapter 1, fig:pla-compass. Left: the four directions north, east, south and west, with Ben in the middle
facing north; a quarter turn clockwise takes him to face east. Right: a clock; the minute hand turns clockwise
from 12 to 3 in 15 minutes, a quarter turn (S2, Chapter 11).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import SHADE, arc, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O, CL, R = (0.0, 0.0), (4.6, 0.0), 1.2
assert 60 * 90 // 360 == 15                   # a quarter of the 60 minutes of the clock


@figure("s7-pla-compass", size=(WIDE, 1.9), alt="Left: four arrows from a point to north, east, south and west. Ben stands at the point and faces north. A curved arrow shows a quarter turn clockwise from north to east. Right: a clock whose minute hand turns from 12 to 3.")
def pla_compass(c):
    kid(c, "normalsize")
    for d, name, pos in ((90, "N", "above"), (0, "E", "right"), (270, "S", "below"), (180, "W", "left")):
        c.arrow(O, polar(O, 1.5, d), width=0.9)
        c.label(polar(O, 1.5, d), name, pos=pos, math=False)
    c.polygon([polar(O, 0.38, 90), polar(O, 0.22, 225), polar(O, 0.22, 315)], fill=SHADE, width=0.6)
    c.path(arc(O, 1.05, 82, 10), color="accent", width=1.3, arrow="->")
    c.text(polar(O, 0.5, -40), "Ben", pos="right", size="normalsize")
    # the clock
    c.circle(CL, R, fill="white", color="ink", width=1.0)
    for h in range(12):
        p = polar(CL, R, 90 - 30 * h)
        q = polar(CL, R - (0.2 if h % 3 == 0 else 0.1), 90 - 30 * h)
        c.segment(p, q, width=0.8 if h % 3 == 0 else 0.5)
    for h, d in ((12, 90), (3, 0), (6, 270), (9, 180)):
        c.text(polar(CL, R - 0.36, d), str(h), size="normalsize")
    c.segment(CL, polar(CL, 0.65, 90), color="muted", width=1.0, dash="dashed")
    c.arrow(CL, polar(CL, 0.65, 0), width=1.6)
    c.path(arc(CL, 0.45, 80, 12), color="accent", width=1.2, arrow="->")
    c.point(CL, r=2.0)
