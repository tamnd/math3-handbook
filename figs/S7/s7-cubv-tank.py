"""S7, Chapter 10, fig:cubv-tank. A fish tank 50 cm long, 40 cm wide and 30 cm high, with water 20 cm deep.
The tank holds 50 x 40 x 30 = 60 000 cubic centimetres = 60 litres; the water is 50 x 40 x 20 = 40 000 cubic
centimetres = 40 litres.

Method: drawn in units of 10 cm (5 by 4 by 3). The water is a box 5 by 4 by 2 in the tint of the accent; the glass
is s7_cubv.glass() drawn over it. The asserts check the volumes in cubic centimetres and in litres.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import P, WATER, box, dim, glass, kid, tint  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H, D = 50, 40, 30, 20
U = 10
assert L * W * H == 60_000 and L * W * H // 1000 == 60
assert L * W * D == 40_000 and L * W * D // 1000 == 40
COLS = (WATER, tint("accent", 0.65), tint("accent", 0.72))


@figure("s7-cubv-tank", size=(FULL * 0.55, 1.6), alt="A glass fish tank 50 cm long, 40 cm wide and 30 cm high. Water fills it to a depth of 20 cm.")
def cubv_tank(c):
    kid(c)
    box(c, L / U, W / U, D / U, colors=COLS, width=0.4)
    glass(c, L / U, W / U, H / U)
    dim(c, P(0, 0, 0), P(L / U, 0, 0), "50 cm", "below")
    dim(c, P(0, 0, 0), P(0, 0, H / U), "30 cm", "left")
    dim(c, P(L / U, 0, 0), P(L / U, W / U, 0), "40 cm", "below right")
    c.arrow(P(L / U - 0.35, 0, 0), P(L / U - 0.35, 0, D / U), width=0.6, both=True)
    c.text(P(L / U - 0.35, 0, D / U * 0.78), "20 cm", pos="left", size="normalsize")
