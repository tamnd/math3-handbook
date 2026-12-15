"""S7, Chapter 10, fig:cubv-opening. The opening story: which box holds more? (a) Ben fills his box with cubes:
4 long, 3 wide and 2 high, 24 cubes. (b) Lan fills her box: 3 long, 3 wide and 3 high, 27 cubes. Ben's box is longer,
Lan's box is taller, and Lan's box holds 3 cubes more.

Method: each box is a list of unit cubes drawn back to front (s7_cubv.cubes). The asserts count the cubes and check
the counts against length times width times height.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import block, cubes, dim, kid, P  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BEN = block(4, 3, 2)
LAN = block(3, 3, 3)
assert len(BEN) == 4 * 3 * 2 == 24
assert len(LAN) == 3 * 3 * 3 == 27
assert len(LAN) - len(BEN) == 3


@figure("s7-cubv-opening", size=(FULL, 1.6), panels=2, share=True, alt="(a) Ben's box filled with cubes: 4 cubes long, 3 wide and 2 high. (b) Lan's box filled with cubes: 3 long, 3 wide and 3 high. Lan's box is taller and shorter.")
def cubv_opening(a, b):
    kid(a)
    kid(b)
    cubes(a, BEN)
    dim(a, P(0, 0, 0), P(4, 0, 0), "4 cubes", "below")
    dim(a, P(0, 0, 0), P(0, 0, 2), "2", "left")
    dim(a, P(4, 0, 0), P(4, 3, 0), "3", "below right")
    a.caption = "Ben's box"
    cubes(b, LAN)
    dim(b, P(0, 0, 0), P(3, 0, 0), "3 cubes", "below")
    dim(b, P(0, 0, 0), P(0, 0, 3), "3", "left")
    dim(b, P(3, 0, 0), P(3, 3, 0), "3", "below right")
    b.caption = "Lan's box"
