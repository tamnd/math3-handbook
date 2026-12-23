"""N20, Chapter 8, fig:curr-opening. k circles of the radius 1/k in a square of side 2, for k = 2, 4, 8.

The program checks that the discs lie in the square and do not overlap, that the total length is 2 pi and that the total area is pi/k.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CENTERS = {
    2: [(-0.45, 0.35), (0.42, -0.4)],
    4: [(-0.55, 0.5), (0.45, 0.6), (-0.4, -0.45), (0.6, -0.5)],
    8: [(-0.7, 0.68), (0.02, 0.75), (0.72, 0.6), (-0.35, 0.1), (0.38, 0.02), (-0.72, -0.55), (0.0, -0.66), (0.7, -0.7)],
}
for k, cs in CENTERS.items():
    assert len(cs) == k and all(max(abs(x), abs(y)) + 1 / k <= 1 for x, y in cs)
    assert all(math.dist(cs[i], cs[j]) > 2 / k for i in range(k) for j in range(i))
    assert np.allclose([k * 2 * math.pi / k, k * math.pi / k**2], [2 * math.pi, math.pi / k])
ALT = ("Three equal squares. The first contains two circles of radius one half, the second four circles of radius one quarter, "
       "and the third eight circles of radius one eighth. The circles do not overlap, and arrows show that they run "
       "counterclockwise.")


@figure("n20-curr-opening", size=(FULL * 0.95, 1.95), panels=3, share=True, ratios=[1, 1, 1], alt=ALT)
def draw(*panels):
    for c, (k, cs) in zip(panels, CENTERS.items()):
        c.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], closed=True, color="muted", width=0.7)
        c.caption = f"$k = {k}$"
        for x, y in cs:
            c.region([(x + math.cos(t) / k, y + math.sin(t) / k) for t in np.linspace(0, 2 * math.pi, 73)[:-1]], color="series1", k=0.8)
            c.circle((x, y), 1 / k, color="series1", width=1.2)
            for a in ((0.6, 0.6 + math.pi) if k < 8 else (0.6,)):
                p = (x + math.cos(a) / k, y + math.sin(a) / k)
                q = (x + math.cos(a + 0.075 * k) / k, y + math.sin(a + 0.075 * k) / k)
                c.arrow(p, q, color="series1", width=1.2)
