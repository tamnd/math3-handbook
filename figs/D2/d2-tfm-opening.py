"""D2, Chapter 6, fig:tfm-opening. The 11 domino tilings of a strip of 3 rows and 4 columns.

The method: tfmkit.tilings lists the tilings by covering the first free cell in reading order, and the program checks
that there are 11, that each covers the 12 cells by adjacent pairs, and that they are different.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402
from tfmkit import draw_tiling, is_tiling, tilings  # noqa: E402

M, N = 3, 4
TS = tilings(M, N)
assert len(TS) == 11 and all(is_tiling(t, M, N) for t in TS)
assert len({frozenset(t) for t in TS}) == 11

ALT = ("Eleven small drawings of a strip of 3 rows and 4 columns, each covered by six dominoes in a different way. "
       "Upright dominoes have one colour and flat dominoes another.")


@figure("d2-tfm-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    for i, t in enumerate(TS):
        row, col = divmod(i, 6)
        x0 = col * 5.0 + (2.5 if row == 1 else 0.0)
        y0 = -row * 4.2
        draw_tiling(c, t, x0, y0)
