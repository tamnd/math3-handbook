"""S7, Chapter 3, fig:shp-opening. The story of the chapter: Lan's kite in the sky above a small house. The kite has
four sides, two short ones at the top and two long ones at the bottom, and two cross sticks inside it. The house has a
triangle roof, a square window and a rectangle door.

Method: the kite is the kite of Section 4 scaled by 1.6; asserts check that its cross sticks meet at a right angle
and that the long stick cuts the short stick in half.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, PAPER, QUADS, SHADE, kid, shift  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

KITE = shift(QUADS["kite"][0], 6.2, 1.7, 1.6)
BOT, RIGHT, TOP, LEFT = KITE
CROSS = (TOP[0], LEFT[1])
assert abs(BOT[0] - TOP[0]) < 1e-9 and abs(LEFT[1] - RIGHT[1]) < 1e-9        # one stick upright, one level
assert abs(CROSS[0] - LEFT[0] - (RIGHT[0] - CROSS[0])) < 1e-9               # the long stick halves the short one
HAND = (3.3, 0.0)
TAIL = [BOT, (6.9, 1.2), (7.5, 0.8), (7.2, 0.35), (7.8, 0.0)]


@figure("s7-shp-opening", size=(WIDE, 1.75), alt="A kite with four sides and two cross sticks flies above a small house. Its string goes down to the ground and its tail has three bows. The house has a triangle roof, a square window and a rectangle door.")
def shp_opening(c):
    kid(c)
    c.segment((-0.3, 0.0), (9.0, 0.0), color="muted", width=0.6)
    c.polygon([(0.0, 0.0), (2.2, 0.0), (2.2, 1.7), (0.0, 1.7)], fill=PAPER, color="ink", width=LINE)
    c.polygon([(-0.25, 1.7), (2.45, 1.7), (1.1, 2.75)], fill=SHADE, color="ink", width=LINE)
    c.polygon([(0.3, 0.75), (0.95, 0.75), (0.95, 1.4), (0.3, 1.4)], fill="white", color="ink", width=0.7)
    c.polygon([(1.3, 0.0), (1.9, 0.0), (1.9, 1.15), (1.3, 1.15)], fill=LIGHT, color="ink", width=0.7)
    c.path([CROSS, (5.0, 1.6), HAND], color="muted", width=0.5, smooth=True)
    c.polygon(KITE, fill=LIGHT, color="ink", width=LINE)
    c.segment(BOT, TOP, color="accent", width=0.8)
    c.segment(LEFT, RIGHT, color="accent", width=0.8)
    c.path(TAIL, color="ink", width=0.5, smooth=True)
    for p in TAIL[1:4]:
        c.polygon([(p[0] - 0.14, p[1] + 0.1), (p[0] + 0.14, p[1] - 0.1), (p[0] + 0.14, p[1] + 0.1),
                   (p[0] - 0.14, p[1] - 0.1)], fill=SHADE, color="ink", width=0.4)
