"""D11, Chapter 1, fig:atk-opening. Points on a circle, all chords between them, and the number of regions.

The panels have n = 1, 2, ..., 6 points on a circle, placed at uneven angles so that no three chords meet in one
point inside the disc. The method: the program counts the regions by Euler's formula (see _d11.py), checks the
counts 1, 2, 4, 8, 16, 31 against 1 + C(n, 2) + C(n, 4), and checks that every inner point lies on exactly two
chords.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import binom, chords, inner_points, on_circle, regions  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ANGLES = {1: [90], 2: [90, 250], 3: [90, 215, 330], 4: [80, 160, 250, 345], 5: [85, 150, 215, 290, 10],
          6: [90, 140, 200, 250, 320, 20]}
COUNTS = [1, 2, 4, 8, 16, 31]
for n, a in ANGLES.items():
    pts = on_circle(a)
    assert len(a) == n and regions(pts) == COUNTS[n - 1] == 1 + binom(n, 2) + binom(n, 4)
    assert all(m == 2 for _, m in inner_points(pts))

ALT = ("Six circles in a row. The first has one point on it and no chords, the second two points and one chord, and "
       "so on up to six points with all fifteen chords. Under the circles are the numbers of regions: 1, 2, 4, 8, 16 "
       "and 31.")


@figure("d11-atk-opening", size=(FULL, 1.25), panels=6, alt=ALT)
def opening(*cs):
    for n, c in zip(range(1, 7), cs):
        pts = on_circle(ANGLES[n])
        c.circle((0, 0), 1.0, color="ink", width=0.8)
        for p, q in chords(pts):
            c.segment(p, q, color="accent", width=0.8)
        for p in pts:
            c.point(p, r=1.6)
        c.caption = f"{COUNTS[n - 1]} region" + ("s" if n > 1 else "")
