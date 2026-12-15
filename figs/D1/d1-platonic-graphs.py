"""D1, Chapter 13, fig:platonic-graphs. The five Platonic solids as plane graphs, with v - e + f.

The method: the program builds the corners of each solid in space (the icosahedron and the dodecahedron from the
golden ratio), joins two corners when their distance is the least distance between corners, and finds a face as a
cycle of p corners in one plane with all other corners on one side. It draws the graph by Tutte's method: the corners
of that face go on a regular polygon, and every other corner sits at the average of its neighbours, which is a
linear system. The inner corners are then pushed outwards along their rays (r becomes r^0.55) so that the
rings are easier to see. The program then traces the faces of the drawing, checks that their number is 4, 6, 8, 12 or 20,
that each has p sides, and that v - e + f = 2.
"""

import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d1color import crossings, faces, outer_face  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PHI = (1 + 5 ** 0.5) / 2


def signs(v):
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(a * b for a, b in zip(s, v)))
    return out


def cyc(v):
    return {v, (v[1], v[2], v[0]), (v[2], v[0], v[1])}


SOLIDS = {
    "tetrahedron": [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)],
    "cube": sorted(signs((1, 1, 1))),
    "octahedron": sorted(signs((1, 0, 0)) | signs((0, 1, 0)) | signs((0, 0, 1))),
    "dodecahedron": sorted(signs((1, 1, 1)) | {w for s in signs((0, 1 / PHI, PHI)) for w in cyc(s)}),
    "icosahedron": sorted({w for s in signs((0, 1, PHI)) for w in cyc(s)}),
}
P_SIDES = {"tetrahedron": 3, "cube": 4, "octahedron": 3, "dodecahedron": 5, "icosahedron": 3}
F_COUNT = {"tetrahedron": 4, "cube": 6, "octahedron": 8, "dodecahedron": 12, "icosahedron": 20}


def graph(pts):
    P = np.asarray(pts, float)
    d = {(i, j): np.linalg.norm(P[i] - P[j]) for i in range(len(P)) for j in range(i + 1, len(P))}
    m = min(d.values())
    return [k for k, x in d.items() if abs(x - m) < 1e-9]


def a_face(pts, edges, p):
    P = np.asarray(pts, float)
    adj = {i: {j for e in edges for j in e if i in e and j != i} for i in range(len(P))}
    for path in itertools.permutations(range(len(P)), p):
        if path[0] != 0 or any(path[k + 1] not in adj[path[k]] for k in range(p - 1)) or path[0] not in adj[path[-1]]:
            continue
        n = np.cross(P[path[1]] - P[path[0]], P[path[2]] - P[path[0]])
        side = (P - P[path[0]]) @ n
        if np.all(np.abs(side[list(path)]) < 1e-9) and (np.all(side < 1e-9) or np.all(side > -1e-9)):
            return list(path)
    raise AssertionError("no face")


def tutte(n, edges, outer):
    pos = np.zeros((n, 2))
    for k, v in enumerate(outer):
        a = math.pi / 2 + 2 * math.pi * k / len(outer)
        pos[v] = (math.cos(a), math.sin(a))
    inner = [v for v in range(n) if v not in outer]
    idx = {v: k for k, v in enumerate(inner)}
    A = np.zeros((len(inner), len(inner)))
    b = np.zeros((len(inner), 2))
    for v in inner:
        nb = [j for e in edges for j in e if v in e and j != v]
        A[idx[v], idx[v]] = len(nb)
        for j in nb:
            if j in idx:
                A[idx[v], idx[j]] -= 1
            else:
                b[idx[v]] += pos[j]
    if inner:
        sol = np.linalg.solve(A, b)
        for v in inner:
            pos[v] = sol[idx[v]]
    for v in inner:                       # spread the inner rings: r -> r^0.55, checked below for crossings
        r = float(np.linalg.norm(pos[v]))
        if r > 1e-9:
            pos[v] *= r ** -0.45
    return {v: tuple(pos[v]) for v in range(n)}


DRAW = {}
for name, pts in SOLIDS.items():
    E = graph(pts)
    outer = a_face(pts, E, P_SIDES[name])
    pos = tutte(len(pts), E, outer)
    fs = faces(pos, E)
    assert len(fs) == F_COUNT[name] and all(len(f) == P_SIDES[name] for f in fs), name
    outer_face(pos, fs)
    assert not crossings({e: [pos[e[0]], pos[e[1]]] for e in E}), name
    v, e, f = len(pts), len(E), len(fs)
    assert v - e + f == 2
    DRAW[name] = (pos, E, (v, e, f))
assert [DRAW[n][2] for n in SOLIDS] == [(4, 6, 4), (8, 12, 6), (6, 12, 8), (20, 30, 12), (12, 30, 20)]

ALT = ("Five plane graphs in a row. The tetrahedron: a triangle with a vertex in the middle, 4 - 6 + 4 = 2. The "
       "cube: a square inside a square with corners joined, 8 - 12 + 6 = 2. The octahedron: a triangle inside a "
       "triangle, 6 - 12 + 8 = 2. The dodecahedron: a pentagon outside with two rings of vertices inside, all faces "
       "pentagons, 20 - 30 + 12 = 2. The icosahedron: a triangle outside with smaller triangles packed inside, "
       "12 - 30 + 20 = 2.")


@figure("d1-platonic-graphs", size=(FULL, 1.5), panels=5, alt=ALT)
def platonic(*panels):
    for c, name in zip(panels, SOLIDS):
        pos, E, vef = DRAW[name]
        for i, j in E:
            c.segment(pos[i], pos[j], width=0.6)
        for p in pos.values():
            c.point(p, r=1.2)
        c.label((0, min(p[1] for p in pos.values()) - 0.08), r"%d - %d + %d = 2" % vef, pos="below", size="scriptsize")
        c.caption = name
