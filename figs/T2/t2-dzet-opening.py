"""T2, Chapter 10, fig:dzet-opening. The partial sums of 1 - 1/3 + 1/5 - ... and the Gaussian integers of small norm.

The program checks that the 24th partial sum differs from pi/4 by less than 1/49, that 36 Gaussian integers have a norm
from 1 to 10, and that they form 9 classes of four associates.
"""

import math

from mhb.figlib import FULL, figure

TERMS = 24
SUMS, total = [], 0.0
for k in range(TERMS):
    total += (-1) ** k / (2 * k + 1)
    SUMS.append(total)
assert abs(SUMS[-1] - math.pi / 4) < 1 / 49
assert all(SUMS[k] > math.pi / 4 for k in range(0, TERMS, 2)) and all(SUMS[k] < math.pi / 4 for k in range(1, TERMS, 2))

BOX = [(x, y) for x in range(-4, 5) for y in range(-4, 5)]
INSIDE = [(x, y) for x, y in BOX if 0 < x * x + y * y <= 10]
CLASSES = {min([(x, y), (-y, x), (-x, -y), (y, -x)]) for x, y in INSIDE}
assert len(INSIDE) == 36 and len(CLASSES) == 9

ALT = ("Left: 24 points that jump above and below a dashed line at the height pi/4 and come closer to it. Right: the "
       "points with integer coordinates and a circle of radius sqrt(10) around 0. The 36 points inside or on the "
       "circle are large, without the center.")


@figure("t2-dzet-opening", size=(FULL, 2.3), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def plot(c, d):
    sx, sy = 0.4, 20.0                                   # the first partial sum is 1, the axis starts at 0.6

    def at(k, v):
        return k * sx, (v - 0.6) * sy

    c.axes(0, TERMS * sx, 0, 0.44 * sy, xlabel="k", ylabel="", xticks=(8 * sx, 16 * sx, 24 * sx),
           xticklabels=("8", "16", "24"), yticks=(0.2 * sy, 0.4 * sy), yticklabels=("0.8", "1"), zero="", over=0.5)
    c.label((0, 0), "0.6", pos="left")
    c.segment(at(0, math.pi / 4), at(TERMS, math.pi / 4), color="muted", width=0.8, dash="dashed")
    c.polyline([at(k + 1, v) for k, v in enumerate(SUMS)], color="light", width=0.6)
    for k, v in enumerate(SUMS):
        c.point(at(k + 1, v), color="accent", r=1.7)
    c.label(at(TERMS, math.pi / 4), r"\frac{\pi}{4}", pos="right")

    d.circle((0, 0), math.sqrt(10), color="muted", width=0.8, fill="accent!12")
    for p in BOX:
        if p == (0, 0):
            d.point(p, color="ink", hollow=True, r=1.8)
        elif p in INSIDE:
            d.point(p, color="accent", r=2.3)
        else:
            d.point(p, color="muted", r=0.9)
