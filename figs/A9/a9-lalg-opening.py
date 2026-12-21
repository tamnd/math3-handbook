"""A9, Chapter 1, fig:lalg-opening. Two small rotations of a cube in the two orders.

The left panel turns the unit cube by t = 0.5 about the x axis and then about the y axis, the middle panel does the
two turns in the other order. The right panel shows both cubes from above, projected on the xy plane. The program
checks the numbers of the caption: the rotation that takes the first cube to the second turns by 0.245 about an axis
near the z axis, close to t^2 = 0.25.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T = 0.5


def rot(axis, t):
    c, s = math.cos(t), math.sin(t)
    if axis == 0:
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 1:
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


XY = rot(1, T) @ rot(0, T)      # about x, then about y
YX = rot(0, T) @ rot(1, T)      # about y, then about x
REL = XY @ YX.T                 # takes the second cube to the first
ANGLE = math.acos((np.trace(REL) - 1) / 2)
AXIS = np.array([REL[2, 1] - REL[1, 2], REL[0, 2] - REL[2, 0], REL[1, 0] - REL[0, 1]])
AXIS = AXIS / np.linalg.norm(AXIS)
assert round(ANGLE, 3) == 0.245 and abs(ANGLE - T ** 2) < 0.01
assert abs(AXIS[2]) > 0.9

H = 0.5
V = [np.array([x, y, z]) for x in (-H, H) for y in (-H, H) for z in (-H, H)]
FACES = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(V[i] - V[j])) == 2 * H]
assert len(EDGES) == 12

ALT = ("Three panels. Left: a cube turned by 0.5 about the x axis and then about the y axis, drawn over the dashed "
       "outline of the cube at rest. Middle: the same cube turned in the other order. Right: both turned cubes seen "
       "from above; their outlines differ by a small turn of about 14 degrees about the vertical axis.")


def cube(c, M, colour):
    for f in FACES:
        c.polygon3([M @ V[i] for i in f], fill=colour, k=0.82, opacity=0.8, edge="ink")
    for i, j in EDGES:
        c.segment3(V[i], V[j], color="muted", width=0.4, dash="dashed")
    c.segment3((0, 0, 0), (1.2, 0, 0), color="muted", width=0.5)
    c.label((1.2, 0, 0), "x", pos="right", size="footnotesize", halo=True)
    c.segment3((0, 0, 0), (0, 1.2, 0), color="muted", width=0.5)
    c.label((0, 1.2, 0), "y", pos="right", size="footnotesize", halo=True)
    c.segment3((0, 0, 0), (0, 0, 1.2), color="muted", width=0.5)
    c.label((0, 0, 1.2), "z", pos="above", size="footnotesize", halo=True)


@figure("a9-lalg-opening", size=(FULL, 2.0), panels=3, view=(-35, 22), alt=ALT)
def opening(a, b, c):
    cube(a, XY, "accent")
    a.text((0, -1.05), "x, then y", size="footnotesize", halo=True)
    cube(b, YX, "accent")
    b.text((0, -1.05), "y, then x", size="footnotesize", halo=True)
    for M, colour, dash in ((XY, "accent", "solid"), (YX, "ink", "dashed")):
        for i, j in EDGES:
            p, q = M @ V[i], M @ V[j]
            c.segment((p[0], p[1]), (q[0], q[1]), color=colour, width=0.8, dash=dash)
    c.point((0, 0))
    c.text((0, -1.05), "both, from above", size="footnotesize", halo=True)
