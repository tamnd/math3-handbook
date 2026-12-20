"""A6, Chapter 13, fig:csa-maximal-subfields. The maximal subfields of H: one for each pair +-w on the unit sphere.

The unit sphere of the pure quaternions P = R i + R j + R ij is drawn by its outline and its equator. Three lines
through the origin join the pairs +-i, +-j and +-w with w = (i + j + ij)/sqrt 3; each pair gives the subfield
R + R w, isomorphic to C. The program checks with the multiplication of H that each of the three w has w^2 = -1 (so
R + R w is a field isomorphic to C) and lies on the unit sphere.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def qmul(x, y):
    a, b = -1, -1
    return (x[0] * y[0] + a * x[1] * y[1] + b * x[2] * y[2] - a * b * x[3] * y[3],
            x[0] * y[1] + x[1] * y[0] + b * (x[3] * y[2] - x[2] * y[3]),
            x[0] * y[2] + x[2] * y[0] + a * (x[1] * y[3] - x[3] * y[1]),
            x[0] * y[3] + x[3] * y[0] + x[1] * y[2] - x[2] * y[1])


S = 1 / math.sqrt(3)
POINTS = {"i": (1.0, 0.0, 0.0), "j": (0.0, 1.0, 0.0), "w": (S, S, S)}
for v in POINTS.values():
    sq = qmul((0.0, *v), (0.0, *v))
    assert abs(sq[0] + 1) < 1e-12 and all(abs(t) < 1e-12 for t in sq[1:])
    assert abs(sum(t * t for t in v) - 1) < 1e-12

ALT = ("A sphere in space, drawn by its outline and its equator, with dashes for the hidden half of the equator. "
       "Three lines pass through the centre and meet the sphere at opposite points, labelled plus and minus i, plus "
       "and minus j, and plus and minus w. Each line stands for one subfield isomorphic to C.")

T = np.linspace(0, 2 * math.pi, 73)


@figure("a6-csa-maximal-subfields", size=(FULL, 2.4), view=(-55, 20), alt=ALT)
def maximal_subfields(c):
    c.point((0, 0, 0), r=1.2)
    cam = c.camera
    e = cam.eye
    u = np.cross(e, [0, 0, 1.0])
    u /= np.linalg.norm(u)
    w = np.cross(e, u)
    c.path([tuple(math.cos(t) * u + math.sin(t) * w) for t in T], color="muted", width=0.7)
    eq = [(math.cos(t), math.sin(t), 0.0) for t in T]
    for k in range(len(T) - 1):
        mid = (np.asarray(eq[k]) + np.asarray(eq[k + 1])) / 2
        c.segment(eq[k], eq[k + 1], color="muted", width=0.5, dash="solid" if cam.depth(mid) >= 0 else "dashed")
    for name, v in POINTS.items():
        col = "accent" if name == "w" else "ink"
        p, q = np.asarray(v), -np.asarray(v)
        c.segment(tuple(p), tuple(q), color=col, width=0.8)
        c.point(tuple(p), name, pos="auto", color=col)
        c.point(tuple(q), "-" + name, pos="auto", color=col)
