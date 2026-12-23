"""P8, Chapter 4, fig:tcd-convex. The Euclidean distance and the convex distance from a corner of the square to a disc.

K is a disc inside the open square, so no point of K shares a coordinate with the corner x = (1, 1). Panel (a) draws K
and the segment from x to its nearest point. Panel (b) draws the plane of the patterns, with the only pattern (1, 1).
The program checks the two distances 0.45 and sqrt(2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([0.5, 0.45])
X = np.array([1.0, 1.0])
RAD = np.linalg.norm(X - C) - 0.45
assert np.all(C + RAD < 1) and np.all(C - RAD > 0)
NEAR = C + RAD * (X - C) / np.linalg.norm(X - C)
assert math.isclose(np.linalg.norm(X - NEAR), 0.45)
T = np.linspace(0, 2 * math.pi, 181)
DISC = C + RAD * np.stack([np.cos(T), np.sin(T)], axis=1)
assert np.linalg.norm(DISC - X, axis=1).min() > 0.45 - 1e-9
assert np.all(DISC != X)

ALT = ("Two panels with the unit square. (a) A shaded disc K inside the square, and a segment from the corner (1, 1) to "
       "its nearest point. (b) The square of the patterns, with one dot at (1, 1) and an arrow from the origin to it.")


@figure("p8-tcd-convex", size=(FULL, 1.8), panels=2, alt=ALT)
def convex(a, b):
    for c in (a, b):
        c.view(-0.25, 1.35, -0.12, 1.15)
        for p, q in (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 1))):
            c.segment(p, q, color="muted", width=0.5)
    a.region([tuple(p) for p in DISC], color="accent")
    a.segment(tuple(X), tuple(NEAR), color="ink", width=1.1)
    a.point(tuple(NEAR), r=1.4)
    a.point(tuple(X), "x", pos="right")
    a.label(tuple(C), "K", pos="center")
    b.arrow((0, 0), (0.985, 0.985), color="ink", width=1.1)
    b.point((1, 1), "(1, 1)", pos="right", color="accent")
    b.point((0, 0), "0", pos="left", r=1.2)
    a.caption = "the square"
    b.caption = "the patterns"
