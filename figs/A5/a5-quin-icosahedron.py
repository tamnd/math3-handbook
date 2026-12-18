"""A5, Chapter 9, fig:quin-icosahedron. The icosahedron with an axis of order 5, 3 and 2.

The vertices are the cyclic permutations of (0, +-1, +-phi). The program checks 12 vertices, 30 edges (pairs at
distance 2) and 20 faces, that the rotation of order 5 about the axis through a vertex permutes the vertices, and
the count 1 + 6*4 + 10*2 + 15*1 = 60 of the rotations by their axes.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure

PHI = (1 + math.sqrt(5)) / 2
V = []
for s1, s2 in itertools.product((1, -1), repeat=2):
    for i in range(3):
        p = [0.0, 0.0, 0.0]
        p[(i + 1) % 3], p[(i + 2) % 3] = s1 * 1.0, s2 * PHI
        V.append(np.array(p))
V = np.array(V)
assert len(V) == 12
E = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(np.linalg.norm(V[i] - V[j]) - 2) < 1e-9]
F = [t for t in itertools.combinations(range(12), 3) if all((a, b) in E for a, b in itertools.combinations(t, 2))]
assert len(E) == 30 and len(F) == 20


def rot(axis, ang):
    a = axis / np.linalg.norm(axis)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K


def permutes(R):
    W = V @ R.T
    return all(min(np.linalg.norm(W - v, axis=1)) < 1e-9 for v in V)


A5V = V[0]
FACE = V[list(F[0])].mean(axis=0)
EDGE = (V[E[0][0]] + V[E[0][1]]) / 2
assert permutes(rot(A5V, 2 * math.pi / 5)) and permutes(rot(FACE, 2 * math.pi / 3)) and permutes(rot(EDGE, math.pi))
assert 1 + (12 // 2) * 4 + (20 // 2) * 2 + (30 // 2) * 1 == 60

ALT = ("An icosahedron, twenty triangular faces in a light tint with grey edges. Three axes pass through its "
       "centre: one through a vertex and the opposite vertex, labelled 5; one through the centres of two opposite "
       "faces, labelled 3; one through the midpoints of two opposite edges, labelled 2.")


@figure("a5-quin-icosahedron", size=(3.0, 2.8), view=(25, 18), alt=ALT)
def icosahedron(c):
    for t in F:
        c.polygon3([V[i] for i in t], k=0.9, opacity=0.55, edge="muted")
    for d, name in ((A5V, "5"), (FACE, "3"), (EDGE, "2")):
        u = d / np.linalg.norm(d) * 2.35
        c.segment3(-u, u, color="accent", width=0.9)
        c.label(tuple(u), name, pos="auto", color="accent", size="footnotesize")
