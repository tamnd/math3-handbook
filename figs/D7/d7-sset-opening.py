"""D7, Chapter 6, fig:sset-opening. The 16 subsets of [4] in five levels.

The method: the sets of each size are placed in a row, and a line joins two sets when one has one element more. The
program tests all families of 7 pairwise incomparable sets, so that the caption is right: there is none.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import box, covers, level, places  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEVELS = [level(4, k) for k in range(5)]
SETS = [s for r in LEVELS for s in r]
AT = places(LEVELS, dx=1.25, dy=1.0)
LINES = covers(SETS)
assert len(SETS) == 16 and len(LINES) == 32


def largest():
    clash = [[set(a) <= set(b) or set(b) <= set(a) for b in SETS] for a in SETS]
    best = 0
    for m in range(1 << 16):
        if m.bit_count() > best:
            f = [i for i in range(16) if m >> i & 1]
            if not any(clash[a][b] for a in f for b in f if a < b):
                best = len(f)
    return best


assert largest() == 6
ALT = ("The 16 subsets of the numbers 1 to 4 in five rows, with the empty set at the bottom and the set 1234 at the "
       "top. Lines join each set to the sets with one more element. The six pairs in the middle row are marked.")


@figure("d7-sset-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], color="muted", width=0.5)
    for s in SETS:
        box(c, AT[s], s, 0.32, 0.17, marked=len(s) == 2)
