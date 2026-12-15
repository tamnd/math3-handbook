"""S4, Chapter 5, fig:s4-lmul-opening. The floor of the school hall on squared paper: 46 tiles along and 25 tiles
across, with a thicker line after every ten tiles. Ben stands on the left with his answer 322, Kim on the right with
her answer 1150.

Method: squared(46, 25) draws one small square for each tile; the program checks that the tiles are 46 x 25 = 1150,
that Ben's 322 is 230 + 92 (the error of the chapter), and that the floor holds more than 20 rows of 40 = 800 tiles.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import MID, check, child, squared  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

W, H = 46, 25
check("tiles", W * H, 1150)
check("Ben", 46 * 5 + 46 * 2, 322)
assert 20 * 40 < W * H


@figure("s4-lmul-opening", size=(FULL, 2.6), alt="A floor of square tiles, 46 tiles long and 25 tiles wide, with a thicker line after every ten tiles. Ben says 322 tiles and Kim says 1150 tiles.")
def opening(c):
    kid(c)
    u = 0.1
    x0 = 1.6
    squared(c, W, H, at=(x0, 0.0), u=u, fills=[[MID]])
    c.label((x0 + W * u / 2, H * u + 0.3), str(W), pos="center")
    c.label((x0 - 0.3, H * u / 2), str(H), pos="center")
    child(c, 0.5, 0.0, "Ben", s=1.3)
    c.label((0.5, 2.0), "322", pos="center", size="Large")
    xk = x0 + W * u + 1.1
    child(c, xk, 0.0, "Kim", s=1.3)
    c.label((xk, 2.0), "1150", pos="center", size="Large")
