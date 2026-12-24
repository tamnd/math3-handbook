"""P8, Chapter 8, fig:gcp-maurey. The means of k vertices of a triangle with repetition.

The triangle has the side 1. For k = 3 and k = 8 the program lists the means of k vertices, checks their numbers 10 and
45, and checks that a mean lies in the circle of radius 1 / sqrt(2k) around the point x, as in the lemma of Maurey.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

V = np.array([[0, 0], [1, 0], [0.5, math.sqrt(3) / 2]])
WEIGHT = np.array([0.46, 0.13, 0.41])
X = WEIGHT @ V
assert math.isclose(WEIGHT.sum(), 1)
MEANS = {}
for k in (3, 8):
    pts = [np.mean(V[list(c)], axis=0) for c in itertools.combinations_with_replacement(range(3), k)]
    assert len(pts) == (k + 1) * (k + 2) // 2
    assert min(np.linalg.norm(p - X) for p in pts) < 1 / math.sqrt(2 * k)
    MEANS[k] = pts

ALT = ("Two copies of a triangle with a point x in it and a circle around x. (a) Ten dots form a coarse grid, and one of "
       "them is larger. The circle is wide. (b) Forty-five dots form a finer grid, and the circle is smaller.")


@figure("p8-gcp-maurey", size=(0.95 * FULL, 2.1), panels=2, alt=ALT)
def maurey(a, b):
    for c, k in ((a, 3), (b, 8)):
        c.polygon([tuple(map(float, p)) for p in V], color="ink", width=0.9)
        for p in MEANS[k]:
            c.point(tuple(map(float, p)), color="muted", r=1.4)
        c.circle(tuple(map(float, X)), 1 / math.sqrt(2 * k), color="accent", width=0.9)
        c.point(tuple(map(float, X)), "x", pos="right", color="accent", r=1.9)
        c.caption = f"$k = {k}$"
    a.point(tuple(map(float, (2 * V[0] + V[1]) / 3)), color="ink", r=2.6)
    for k, pos in enumerate(("below", "below", "above")):
        a.label(tuple(map(float, V[k])), f"v_{k + 1}", pos=pos)
