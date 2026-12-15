"""S7, Chapter 10, fig:cubv-stone. Find the volume of a stone with water. (a) A glass box 20 cm long and 15 cm wide
holds water to a depth of 10 cm. (b) Ben puts a stone in, and the water rises to 12 cm. The water goes up 2 cm, so the stone
takes the space of a box 20 by 15 by 2: 600 cubic centimetres.

Method: drawn in units of 4 cm (5 by 3.75 by 4). The water boxes are 10 and 12 cm deep; the stone is a closed
smooth curve at the bottom of the front face, drawn before the water so that it shows through the light tint. The
asserts check the rise and the volume.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import P, PALE_TOP, WATER, box, dim, glass, kid, tint  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H = 20, 15, 16
BEFORE, AFTER = 10, 12
U = 4
RISE = AFTER - BEFORE
assert RISE == 2 and L * W * RISE == 600
COLS = (WATER, tint("accent", 0.65), tint("accent", 0.72))
STONE = [P(2.6 + 1.1 * math.cos(t) * (1 + 0.08 * math.sin(3 * t)), 0, 0.75 + 0.62 * math.sin(t))
         for t in [k * 2 * math.pi / 40 for k in range(40)]]
assert min(p[1] for p in STONE) > 0.05 and max(p[1] for p in STONE) < AFTER / U


def tank(c, d, stone):
    box(c, L / U, W / U, d / U, colors=COLS, width=0.4)
    if stone:
        c.polygon(STONE, fill=PALE_TOP, width=0.7)
    glass(c, L / U, W / U, H / U)
    dim(c, P(0, 0, 0), P(L / U, 0, 0), "20 cm", "below")
    dim(c, P(L / U, 0, 0), P(L / U, W / U, 0), "15 cm", "below right")
    c.arrow(P(-0.3, 0, 0), P(-0.3, 0, d / U), width=0.6, both=True)
    c.text(P(-0.3, 0, d / U / 2), f"{d} cm", pos="left", size="normalsize")


@figure("s7-cubv-stone", size=(FULL * 0.8, 1.5), panels=2, share=True, alt="(a) A glass box 20 cm long and 15 cm wide, with water to a depth of 10 cm. (b) The same box with a stone at the bottom. The depth of the water is now 12 cm.")
def cubv_stone(a, b):
    kid(a)
    kid(b)
    tank(a, BEFORE, False)
    a.caption = "before"
    tank(b, AFTER, True)
    b.caption = "with the stone"
