"""N20, Chapter 5, fig:mdns-touching. A ball that touches the support, and the picture after a blow-up at the touching point.

The support in (a) is the curve y = -x^2/4 with a branch (t^2/5, -t). The program checks that it stays outside the open ball around
p = (0, 1) with radius 1, and that the blow-up with the factor 100 is close to the line and the ray of (b).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

FLAT = [(x, -x * x / 4) for x in np.linspace(-1.75, 1.75, 81)]
DOWN = [(t * t / 5, -t) for t in np.linspace(0, 1.15, 41)]
for x, y in FLAT + DOWN:
    assert math.hypot(x, y - 1) >= 1 - 1e-12
assert all(abs(100 * -(w / 100) ** 2 / 4) < 0.01 and abs(100 * (w / 100) ** 2 / 5) < 0.01 for w in np.linspace(-1.5, 1.5, 31))
ALT = ("Two panels. (a) A shaded disc around p with radius R. A curve below the disc touches it at the lowest point y, and a branch of "
       "the curve goes down from y. (b) The disc has become a shaded upper half-plane. The support is the boundary line and "
       "a ray that goes down from 0.")


@figure("n20-mdns-touching", size=(FULL * 0.88, 2.2), panels=2, share=False, ratios=[1, 1], alt=ALT)
def draw(one, two):
    one.region([(math.cos(a), 1 + math.sin(a)) for a in np.linspace(0, 2 * math.pi, 120)], color="light", k=0.5)
    one.circle((0, 1), 1, color="muted", width=0.8)
    one.segment((0, 1), (0, 0), color="ink", width=0.6, dash="dashed")
    one.label((0, 0.55), "R", pos="right", gap=3)
    for p in (FLAT, DOWN):
        one.path(p, color="accent", width=1.5)
    one.point((0, 1), r=1.8)
    one.label((0, 1), "p", pos="above", gap=3)
    one.point((0, 0), r=1.9)
    one.label((0, 0), "y", pos="below left", gap=4)
    one.label((1.15, -0.6), r"\operatorname{supp}\nu", pos="below", color="accent", gap=5)
    two.region([(-1.6, 0), (1.6, 0), (1.6, 1.6), (-1.6, 1.6)], color="light", k=0.5)
    two.segment((-1.6, 0), (1.6, 0), color="accent", width=1.5)
    two.segment((0, 0), (0, -1.25), color="accent", width=1.5)
    two.arrow((0, 0), (0, -0.62), color="ink", width=1.1)
    two.label((0, -0.45), "e", pos="right", gap=4)
    two.point((0, 0), r=1.9)
    two.label((0, 0), "0", pos="above", gap=4)
    two.label((1.6, 0), r"e^\perp", pos="right", gap=4)
    two.label((0, -1.05), r"\operatorname{supp}\tau", pos="right", color="accent", gap=6)
    two.text((0, 1.05), "no points", pos="center")
