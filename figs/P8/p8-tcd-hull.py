"""P8, Chapter 4, fig:tcd-hull. Two sets of patterns, their convex hulls and the shortest vector from the origin.

Panel (a) has the patterns (1, 0), (0, 1), (1, 1) in the plane, panel (b) the patterns (1, 1, 0), (0, 0, 1) in space,
drawn in an oblique projection with the edges of the cube. The program checks that <v, u> >= |v|^2 for each pattern u
and the nearest point v, and that the lengths are sqrt(1/2) and sqrt(2/3).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

FLAT = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
SPACE = np.array([[1.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
V2 = np.array([0.5, 0.5])
V3 = np.array([1.0, 1.0, 2.0]) / 3
for us, v, d in ((FLAT, V2, math.sqrt(1 / 2)), (SPACE, V3, math.sqrt(2 / 3))):
    assert np.all(us @ v >= v @ v - 1e-12) and math.isclose(np.linalg.norm(v), d)
assert np.allclose(V2, FLAT[:2].mean(axis=0)) and np.allclose(V3, SPACE[0] / 3 + 2 * SPACE[1] / 3)
assert math.isclose(math.sqrt(1 / 2), 0.707, abs_tol=5e-4) and math.isclose(math.sqrt(2 / 3), 0.816, abs_tol=6e-4)


def P(p):
    """The oblique picture of a point of space: the first axis comes to the front, the second goes to the right."""
    return (p[1] - 0.42 * p[0], p[2] - 0.30 * p[0])


ALT = ("Two panels. (a) The unit square with dots at three corners, all but the origin. The shaded triangle joins them, "
       "and an arrow goes from the origin to the middle of its long side. (b) A cube with dots at the corner (1, 1, 0) "
       "and at the corner (0, 0, 1). A thick segment joins them, and an arrow goes from the origin to the point of the "
       "segment at one third of the way from the upper corner.")


@figure("p8-tcd-hull", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def hull(a, b):
    a.view(-0.25, 1.35, -0.2, 1.2)
    for p, q in (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 1))):
        a.segment(p, q, color="muted", width=0.5)
    a.region([tuple(p) for p in FLAT], color="accent")
    a.arrow((0, 0), tuple(V2), color="ink", width=1.1)
    for p, name, pos in zip(FLAT, ("(1, 0)", "(0, 1)", "(1, 1)"), ("below", "left", "right")):
        a.point(tuple(p), name, pos=pos, color="accent")
    a.point((0, 0), "0", pos="left", r=1.2)
    a.label((0.68, 0.78), "V", pos="center")
    b.view(-0.75, 1.45, -0.5, 1.2)
    ax = np.eye(3)
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        for s in (0, 1):
            for t in (0, 1):
                p = s * ax[j] + t * ax[k]
                b.segment(P(p), P(p + ax[i]), color="muted", width=0.5)
    b.segment(P(SPACE[0]), P(SPACE[1]), color="accent", width=1.8)
    b.arrow((0, 0), P(V3), color="ink", width=1.1)
    b.point(P(SPACE[0]), "(1, 1, 0)", pos="right", color="accent")
    b.point(P(SPACE[1]), "(0, 0, 1)", pos="above", color="accent")
    b.point((0, 0), "0", pos="left", r=1.2)
    a.caption = "$n = 2$"
    b.caption = "$n = 3$"
