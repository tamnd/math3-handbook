"""Helpers for the figures of G8, Chapter 10 (scc): the regular dodecahedron, and curves in a disc.

The dodecahedron has the inradius 1 and the centre 0. Face 0 is the top, the faces 1 to 5 are its neighbours, and the
face f + 6 is opposite to the face f.
"""

import itertools
import math

import numpy as np

S5 = math.sqrt(5)
NORMALS = [np.array([0.0, 0.0, 1.0])]
for i in range(5):
    t = 2 * math.pi * i / 5
    NORMALS.append(np.array([2 / S5 * math.cos(t), 2 / S5 * math.sin(t), 1 / S5]))
NORMALS += [-n for n in NORMALS]


def _corners():
    out = []
    for i, j, k in itertools.combinations(range(12), 3):
        M = np.array([NORMALS[i], NORMALS[j], NORMALS[k]])
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        x = np.linalg.solve(M, np.ones(3))
        if all(n @ x < 1 + 1e-9 for n in NORMALS):
            out.append(x)
    return out


CORNERS = _corners()
assert len(CORNERS) == 20


def face(f):
    """The five corners of the face f in cyclic order."""
    n = NORMALS[f]
    pts = [x for x in CORNERS if abs(n @ x - 1) < 1e-9]
    u = pts[0] - n
    u = u / np.linalg.norm(u)
    v = np.cross(n, u)
    return sorted(pts, key=lambda x: math.atan2((x - n) @ v, (x - n) @ u))


def edges():
    """The 30 edges as (p, q, f, g) with the two faces f and g."""
    out = []
    for f, g in itertools.combinations(range(12), 2):
        pts = [x for x in CORNERS if abs(NORMALS[f] @ x - 1) < 1e-9 and abs(NORMALS[g] @ x - 1) < 1e-9]
        if len(pts) == 2:
            out.append((pts[0], pts[1], f, g))
    return out


assert len(edges()) == 30
DIHEDRAL = math.degrees(math.pi - math.acos(NORMALS[0] @ NORMALS[1]))
assert abs(DIHEDRAL - 116.565) < 1e-3
