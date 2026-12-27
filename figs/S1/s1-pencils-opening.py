"""S1, Chapter 11, fig:pencils-opening. Three pencils whose ends do not line up. Which one is the longest?

Method: the pencils have lengths 5.0, 6.4 and 4.2; their left ends start at 2.4, 0.0 and 4.6, so the shortest pencil reaches furthest to the right; the code checks that this is so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PENCILS = [(2.4, 5.0, "accent!25"), (0.0, 6.4, "accent!45"), (4.6, 4.2, "accent!70")]


ALT = ("Three pencils lie one under the other, and no two ends line up. The top one starts in the middle. The "
       "second starts furthest to the left. The third starts furthest to the right and its tip is also furthest to "
       "the right.")


@figure("s1-pencils-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (x0, n, fill) in enumerate(PENCILS):
        o += pencil(x0, -k * 0.9, n, 0.42, fill)
    ends = [x0 + n for x0, n, _ in PENCILS]
    assert max(range(3), key=lambda k: ends[k]) == 2 and max(range(3), key=lambda k: PENCILS[k][1]) == 1
    return scaled(o, SCALE)
