"""N20, Chapter 8, fig:curr-tentacle. The disc with tentacles from the side: the lids replace the holes, so only the sides add area.

The program checks the added area k * 2 pi k^-2 = 2 pi/k and the volume k * pi k^-4 = pi/k^3 for some k.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

for k in range(1, 20):
    r = k**-2
    assert np.allclose([k * 2 * math.pi * r, k * math.pi * r * r], [2 * math.pi / k, math.pi / k**3])
FEW, MANY = (3, 0.085), (9, 0.028)
ALT = ("Two panels. (a) A horizontal segment, the disc from the side, with three thin fingers of height one that stand on it. "
       "(b) The same segment with nine thinner fingers of the same height.")


def outline(n, r):
    pts, xs = [(-1, 0)], [-1 + (2 * i + 1) / n for i in range(n)]
    assert all(b - a > 2 * r for a, b in zip(xs, xs[1:]))
    for x in xs:
        pts += [(x - r, 0), (x - r, 1), (x + r, 1), (x + r, 0)]
    return pts + [(1, 0)], xs


@figure("n20-curr-tentacle", size=(FULL * 0.95, 1.75), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    for c, (n, r) in ((one, FEW), (two, MANY)):
        pts, xs = outline(n, r)
        for x in xs:
            c.region([(x - r, 0), (x + r, 0), (x + r, 1), (x - r, 1)], color="series1", k=0.75)
        c.path(pts, color="series1", width=1.3)
        for x in (-1, 1):
            c.point((x, 0), r=1.9)
        c.arrow((-1.14, 0), (-1.14, 1), color="muted", width=0.7, both=True)
        c.label((-1.14, 0.5), "1", pos="left", gap=3)
        c.label((1, 0), "S_k", pos="above right", color="series1", gap=4)
