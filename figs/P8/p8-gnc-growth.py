"""P8, Chapter 12, fig:gnc-growth. Separated points with small balls.

Six points in a region of the plane have distances of at least a = 0.8. The circles have the radius a / 2, and the
small discs have the radius a / r with r = 6. The program checks the distances and that the small discs are in the region.
"""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

A, R = 0.8, 6


def edge(u):
    return 1.1 + 0.12 * math.cos(3 * u + 0.4) + 0.08 * math.sin(2 * u)


def place(u, s):
    return (1.4 * s * edge(u) * math.cos(u), s * edge(u) * math.sin(u))


RIM = [place(u, 1) for u in np.linspace(0, 2 * math.pi, 181).tolist()]
POINTS = [(-1.05, 0.25), (-0.2, 0.6), (0.72, 0.62), (1.05, -0.2), (0.1, -0.35), (-0.75, -0.6)]
assert all(math.dist(p, q) >= A for p, q in combinations(POINTS, 2))
for x, y in POINTS:
    for t in np.linspace(0, 2 * math.pi, 60).tolist():
        px, py = x + A / R * math.cos(t), y + A / R * math.sin(t)
        assert math.hypot(px / 1.4, py) < edge(math.atan2(py, px / 1.4))

ALT = ("A light region with six dots. Around each dot are a large dashed circle and a small grey disc. The large circles "
       "do not overlap.")


@figure("p8-gnc-growth", size=(0.62 * FULL, 1.95), alt=ALT)
def growth(c):
    c.view(-1.8, 1.8, -1.3, 1.35)
    c.region(RIM, color="muted", k=0.88)
    for i, p in enumerate(POINTS, 1):
        c.circle(p, A / 2, color="ink", width=0.6, dash="dashed")
        c.circle(p, A / R, color="accent", width=0.6, fill="light")
        c.point(p, color="ink", r=1.2)
        c.label((p[0] + 0.1, p[1] + 0.09), f"t_{i}", pos="above right", size="footnotesize", gap=0.5)
