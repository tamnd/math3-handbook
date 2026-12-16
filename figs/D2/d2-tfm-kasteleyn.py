"""D2, Chapter 6, fig:tfm-kasteleyn. One domino tiling of the 8 by 8 board.

The method: tfmkit.tilings with a fixed seed shuffles the two choices at each free cell and returns the first tiling
found. The program checks that it covers the 64 cells by 32 dominoes of adjacent cells, and that the product formula
of Kasteleyn, Temperley and Fisher gives 12,988,816 for the board.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402
from tfmkit import draw_tiling, is_tiling, tilings  # noqa: E402

T = tilings(8, 8, limit=1, seed=6)[0]
assert len(T) == 32 and is_tiling(T, 8, 8)
prod = 1.0
for j in range(1, 5):
    for k in range(1, 5):
        prod *= 4 * math.cos(j * math.pi / 9) ** 2 + 4 * math.cos(k * math.pi / 9) ** 2
assert round(prod) == 12988816

ALT = ("An 8 by 8 board covered by 32 dominoes. The flat dominoes have one colour and the upright dominoes "
       "another.")


@figure("d2-tfm-kasteleyn", size=(2.9, 2.9), alt=ALT)
def board(c):
    draw_tiling(c, T, 0, 0, gap=0.07)
