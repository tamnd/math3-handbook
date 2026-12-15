"""D11, Chapter 1, fig:atk-circle-six. Six points on a circle: 31 regions in general position, 30 for the hexagon.

Left: six points at uneven angles; the 15 points where two chords cross are marked. Right: the corners of a regular
hexagon; its three long diagonals meet at the centre, so only 13 inner points remain. The method: the program finds
the inner points and the number of chords through each, checks 15 points on two chords each on the left and 12
points on two chords with one point on three chords on the right, and counts 31 and 30 regions by Euler's formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import chords, inner_points, on_circle, regions  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEFT = on_circle([90, 140, 200, 250, 320, 20])
RIGHT = on_circle([90 + 60 * k for k in range(6)])
IL, IR = inner_points(LEFT), inner_points(RIGHT)
assert len(IL) == 15 and all(m == 2 for _, m in IL) and regions(LEFT) == 31
assert len(IR) == 13 and sorted(m for _, m in IR) == [2] * 12 + [3] and regions(RIGHT) == 30
assert any(abs(x[0]) < 1e-9 and abs(x[1]) < 1e-9 and m == 3 for x, m in IR)

ALT = ("Two circles with six points each and all fifteen chords. In the left circle the points are uneven and the "
       "fifteen crossing points of the chords are marked with dots; it has 31 regions. In the right circle the "
       "points are the corners of a regular hexagon, the three long diagonals meet at the centre, which is marked, "
       "and it has 30 regions.")


@figure("d11-atk-circle-six", size=(FULL, 2.2), panels=2, alt=ALT)
def circle_six(a, b):
    for c, pts, inner, words in ((a, LEFT, IL, "uneven points: 31 regions"), (b, RIGHT, IR, "a regular hexagon: 30 regions")):
        c.circle((0, 0), 1.0, color="ink", width=0.8)
        for p, q in chords(pts):
            c.segment(p, q, color="muted", width=0.6)
        for p in pts:
            c.point(p, r=1.8)
        for x, m in inner:
            c.point(x, r=2.6 if m == 3 else 1.3, color="accent")
        c.caption = words
