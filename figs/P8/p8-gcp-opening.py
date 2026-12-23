"""P8, Chapter 8, fig:gcp-opening. Three points and the values of one Gaussian vector.

Two triangles with equal sides 0.8 and 2 around 0, one vector g, and the feet of the points on the line of g. The
program checks the positions of the feet and the means 0.48 and 1.20 of the largest value, which are the side times
3 / (2 sqrt(2 pi)).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

G = np.array([1.1, 0.75])
U = G / np.linalg.norm(G)


def triangle(side):
    r = side / math.sqrt(3)
    return [r * np.array([math.cos(t), math.sin(t)]) for t in np.radians([75, 195, 315])]


SETS = [triangle(0.8), triangle(2.0)]
for pts, side, mean in zip(SETS, (0.8, 2.0), (0.48, 1.20)):
    for p, q in ((0, 1), (1, 2), (0, 2)):
        assert math.isclose(np.linalg.norm(pts[p] - pts[q]), side)
    assert math.isclose(side * 1.5 / math.sqrt(2 * math.pi), mean, abs_tol=5e-3)
    assert max(range(3), key=lambda k: pts[k] @ G) == 0
    assert all(math.isclose((p @ U) * np.linalg.norm(G), p @ G) for p in pts)

ALT = ("Two panels with a line through 0 and an arrow g on it. (a) Three points near 0, whose feet on the line are "
       "close together. (b) Three points of a larger triangle, whose feet on the line are far apart. In both panels "
       "the foot of the first point is the farthest in the direction of g.")


@figure("p8-gcp-opening", size=(0.9 * FULL, 2.0), panels=2, alt=ALT)
def opening(a, b):
    for c, pts, words in ((a, SETS[0], "side $0.8$"), (b, SETS[1], "side $2$")):
        c.segment(tuple(-1.45 * U), tuple(1.75 * U), color="muted", width=0.7)
        c.arrow((0, 0), tuple(G), color="ink", width=1.0)
        c.label(tuple(G), "g", pos="below right")
        for k, p in enumerate(pts):
            foot = (p @ U) * U
            c.segment(tuple(p), tuple(foot), color="accent", width=0.7, dash="dashed")
            c.point(tuple(foot), color="accent", r=1.6)
            c.point(tuple(p), f"t_{k + 1}", pos=("above", "left", "below")[k], color="ink", r=2.0)
        c.caption = words
