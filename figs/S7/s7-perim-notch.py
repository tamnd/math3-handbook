"""S7, Chapter 5, fig:perim-notch. Two pieces cut from a card 6 cm by 4 cm, each piece 2 cm by 2 cm. (a) The piece
comes from a corner: the perimeter stays 2 x (6 + 4) = 20 cm. (b) The piece comes from the middle of the top side:
the two sides of the gap that go down are new, so the perimeter is 20 + 2 + 2 = 24 cm.

Method: the corners are on whole centimetres; asserts check 20 and 24 with perimeter().
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, grid, kid, perimeter, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W, H, S = 6, 4, 2
CORNER = [(0, 0), (W, 0), (W, H - S), (W - S, H - S), (W - S, H), (0, H)]
NOTCH = [(0, 0), (W, 0), (W, H), (4, H), (4, H - S), (2, H - S), (2, H), (0, H)]
assert perimeter(CORNER) == 2 * (W + H) == 20 and perimeter(NOTCH) == 20 + 2 * S == 24


@figure("s7-perim-notch", size=(FULL, 1.5), panels=2, alt="A card 6 by 4 centimetres. In the first picture a square of 2 centimetres is cut from a corner, and the perimeter stays 20 centimetres. In the second it is cut from the middle of the top side, and the perimeter is 24 centimetres.")
def notch(a, b):
    for c, P in ((a, CORNER), (b, NOTCH)):
        kid(c, "normalsize")
        grid(c, 0, 0, W, H, color="light", width=0.3)
        c.polygon(P, fill=LIGHT, width=1.2)
    rect(a, W - S, H - S, W, H, fill=None, color="muted", width=0.6, dash="dashed")
    rect(b, 2, H - S, 4, H, fill=None, color="muted", width=0.6, dash="dashed")
    for p, q in ((NOTCH[3], NOTCH[4]), (NOTCH[5], NOTCH[6])):
        b.segment(p, q, color="accent", width=2.6)
    b.text((3, H - S - 0.55), "2 new sides", color="accent", size="small")
    a.caption = "from a corner: 20 cm"
    b.caption = "from the middle: 24 cm"
