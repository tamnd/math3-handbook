"""D1, Chapter 14, fig:schur-coloring. A split of 1, ..., 13 into three sum-free sets, and why 14 cannot join it.

The disks 1 to 13 carry the color of their class: {1, 4, 10, 13}, {2, 3, 11, 12} and {5, 6, 7, 8, 9}. The disk 14
is white. Each arc joins two numbers of one class whose sum is 14, so 14 cannot join that class. The method: the
program checks that each class is sum-free (x + y = z with x = y allowed), and for each class it finds the pair
with sum 14 that the arc shows.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import vertex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CLASSES = [[1, 4, 10, 13], [2, 3, 11, 12], [5, 6, 7, 8, 9]]
CLASS = {x: k + 1 for k, cl in enumerate(CLASSES) for x in cl}
assert sorted(CLASS) == list(range(1, 14))
for cl in CLASSES:
    assert not [(x, y) for x in cl for y in cl if x + y in cl], cl
PAIRS = []
for k, cl in enumerate(CLASSES):
    pair = min((x, 14 - x) for x in cl if 14 - x in cl and x <= 14 - x)
    PAIRS.append((k + 1, pair))
assert PAIRS == [(1, (1, 13)), (2, (2, 12)), (3, (5, 9))], PAIRS
DX = 0.36


def pos(x):
    return ((x - 1) * DX, 0.0)


ALT = ("A row of fourteen numbered disks, 1 to 14. The disks 1, 4, 10, 13 have the first color, 2, 3, 11, 12 the "
       "second, and 5 to 9 the third; 14 is white. Three nested arcs above the row join 1 and 13, 2 and 12, and 5 "
       "and 9, each in the color of its class, and the label below the row says that each pair has the sum 14.")


@figure("d1-schur-coloring", size=(FULL, 1.45), alt=ALT)
def schur(c):
    for k, (x, y) in PAIRS:
        (x0, _), (x1, _) = pos(x), pos(y)
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2
        h = 0.12 + 0.11 * half
        pts = [(mid + half * math.cos(t), 0.2 + h * math.sin(t)) for t in [math.pi * i / 60 for i in range(61)]]
        c.path(pts, color=f"series{k}", width=1.0, dash=["solid", "dashed", "dotted"][k - 1])
    for x in range(1, 15):
        vertex(c, pos(x), color=CLASS.get(x), r=0.15, text=str(x))
    c.label((pos(7)[0], -0.2), r"1 + 13 = 2 + 12 = 5 + 9 = 14", pos="below", size="scriptsize")
