"""D13, Chapter 13, fig:zsl-orientations. The three lines x_i = x_j of the triangle graph, drawn in the plane
U = {x_1 + x_2 + x_3 = 0} of R^3 in an orthonormal basis of U. In each of the 6 regions a small copy of the triangle
shows the acyclic orientation of the region: the edge ij points from i to j when x_i < x_j there. The key on the
right shows where the vertices 1, 2, 3 sit in each small copy. Checked below: each small copy lies inside its region
with a margin, the 6 orientations are distinct and acyclic, and the orientation is read from a point of the region."""

import math
from itertools import combinations, permutations

import numpy as np

from mhb.figlib import figure

F = np.array([[1, -1, 0], [1, 1, -2]], dtype=float)
F[0] /= np.linalg.norm(F[0])
F[1] /= np.linalg.norm(F[1])
R = 2.0
SMALL = 0.34
PAIRS = list(combinations(range(3), 2))
NRM = {e: F @ (np.eye(3)[e[0]] - np.eye(3)[e[1]]) for e in PAIRS}
VERT = [F @ np.eye(3)[k] for k in range(3)]
VERT = [v / np.linalg.norm(v) for v in VERT]          # directions of the vertices 1, 2, 3 in a copy


def to_x(y):
    return F.T @ y                                     # the point of U with coordinates y


# the 6 regions: one bisector direction between each pair of neighbouring lines
dirs = []
for e in PAIRS:
    n = NRM[e] / np.linalg.norm(NRM[e])
    t = np.array([-n[1], n[0]])
    dirs += [t, -t]
angles = sorted(math.atan2(t[1], t[0]) for t in dirs)
mids = [(angles[i] + angles[(i + 1) % 6] + (2 * math.pi if i == 5 else 0)) / 2 for i in range(6)]
CENTERS = [1.22 * np.array([math.cos(a), math.sin(a)]) for a in mids]

ORIENT = []
for ctr in CENTERS:
    x = to_x(ctr)
    arcs = [(i, j) if x[i] < x[j] else (j, i) for i, j in PAIRS]
    for k in range(3):                                 # the copy stays in the region
        p = ctr + SMALL * VERT[k]
        for e in PAIRS:
            assert abs(NRM[e] @ p) / np.linalg.norm(NRM[e]) > 0.15
            assert np.sign(NRM[e] @ p) == np.sign(NRM[e] @ ctr)
    ORIENT.append(arcs)
assert len({tuple(sorted(a)) for a in ORIENT}) == 6
for arcs in ORIENT:                                    # acyclic: some order of 1, 2, 3 agrees with every arc
    assert any(all(p.index(i) < p.index(j) for i, j in arcs) for p in permutations(range(3)))


def chord(nrm):
    n = nrm / np.linalg.norm(nrm)
    d = np.array([-n[1], n[0]])
    return -R * d, R * d


KEY = np.array([R + 1.2, 0.0])
KS = 0.55
ALT = ("A disc cut by three lines through its center into six regions. In each region a small triangle with three "
       "dots has an arrow on each side; the six triangles show six different orientations, none with a directed "
       "cycle. On the right a key triangle names its corners 1, 2 and 3.")


@figure("d13-zsl-orientations", size=(3.9, 2.45), aspect="equal", alt=ALT)
def orientations(c):
    for e in PAIRS:
        p, q = chord(NRM[e])
        c.segment(tuple(p), tuple(q), width=1.0)
        c.label(tuple(q * 1.04), f"x_{e[0] + 1} = x_{e[1] + 1}", pos=math.degrees(math.atan2(q[1], q[0])))
    for ctr, arcs in zip(CENTERS, ORIENT):
        pts = [ctr + SMALL * v for v in VERT]
        for p in pts:
            c.point(tuple(p), r=1.3)
        for i, j in arcs:
            u = (pts[j] - pts[i]) / np.linalg.norm(pts[j] - pts[i])
            c.arrow(tuple(pts[i] + 0.07 * u), tuple(pts[j] - 0.07 * u), color="accent", width=0.8)
    kp = [KEY + KS * v for v in VERT]
    for i, j in PAIRS:
        c.segment(tuple(kp[i]), tuple(kp[j]), width=0.8)
    for k, p in enumerate(kp):
        c.point(tuple(p), r=1.3)
        c.label(tuple(p), str(k + 1), pos=math.degrees(math.atan2(VERT[k][1], VERT[k][0])))
