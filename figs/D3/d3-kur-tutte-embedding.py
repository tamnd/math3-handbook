"""D3, Chapter 12, fig:kur-tutte-embedding. Tutte drawings of the cube and of the dodecahedron.

The outer face is fixed as a regular polygon, and every other vertex sits at the average of its neighbours. The
method: the program solves the linear system of eq:kur-barycentre with numpy. For the cube (vertices are 3-bit
numbers, the outer square is 0, 1, 3, 2) it checks that the inner square is the outer square scaled by 1/3. For both
graphs it traces the faces of the drawing (at each vertex the neighbours in the order of their angles), checks
Euler's formula, and checks that every face other than the outer one is a convex polygon.
"""

import math
import os
import sys
from itertools import combinations

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def tutte(n, edges, outer, r):
    adj = {v: [] for v in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    pos = np.zeros((n, 2))
    for p, v in zip(ring(len(outer), r, start=90.0 + 180.0 / len(outer)), outer):
        pos[v] = p
    inner = [v for v in range(n) if v not in outer]
    idx = {v: i for i, v in enumerate(inner)}
    A = np.zeros((len(inner), len(inner)))
    b = np.zeros((len(inner), 2))
    for v in inner:
        A[idx[v], idx[v]] = len(adj[v])
        for w in adj[v]:
            if w in idx:
                A[idx[v], idx[w]] -= 1
            else:
                b[idx[v]] += pos[w]
    pos[inner] = np.linalg.solve(A, b)
    return [tuple(p) for p in pos], adj


def faces(pos, adj):
    """The face walks: after the dart (u, v) comes (v, w), with w the neighbour of v next clockwise from u."""
    order = {v: sorted(ns, key=lambda w: math.atan2(pos[w][1] - pos[v][1], pos[w][0] - pos[v][0]))
             for v, ns in adj.items()}
    seen, out = set(), []
    for u in adj:
        for v in adj[u]:
            if (u, v) in seen:
                continue
            walk = []
            while (u, v) not in seen:
                seen.add((u, v))
                walk.append(u)
                o = order[v]
                u, v = v, o[(o.index(u) - 1) % len(o)]
            out.append(walk)
    return out


def area(pts):
    return sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts))) / -2


def convex(pts):
    k = len(pts)
    turns = [(pts[(i + 1) % k][0] - pts[i][0]) * (pts[(i + 2) % k][1] - pts[i][1])
             - (pts[(i + 1) % k][1] - pts[i][1]) * (pts[(i + 2) % k][0] - pts[i][0]) for i in range(k)]
    return all(t > 1e-9 for t in turns) or all(t < -1e-9 for t in turns)


def check(n, edges, pos, adj):
    fs = faces(pos, adj)
    assert n - len(edges) + len(fs) == 2
    walks = [[pos[v] for v in f] for f in fs]
    outer = min(range(len(fs)), key=lambda i: area(walks[i]))
    assert all(convex(w) for i, w in enumerate(walks) if i != outer)
    return len(fs)


CUBE = [(u, v) for u, v in combinations(range(8), 2) if bin(u ^ v).count("1") == 1]
CPOS, CADJ = tutte(8, CUBE, [0, 1, 3, 2], 1.0)
for v in (4, 5, 7, 6):
    assert np.allclose(CPOS[v], np.array(CPOS[v ^ 4]) / 3)
assert check(8, CUBE, CPOS, CADJ) == 6

# The dodecahedron: the outer pentagon a_i = i, the ten-cycle b_i = 5 + i, c_i = 10 + i, the inner pentagon d_i = 15 + i.
DODE = []
for i in range(5):
    j = (i + 1) % 5
    DODE += [(i, j), (i, 5 + i), (5 + i, 10 + i), (10 + i, 5 + j), (10 + i, 15 + i), (15 + i, 15 + j)]
assert len(DODE) == 30 and all(sum(v in e for e in DODE) == 3 for v in range(20))
DPOS, DADJ = tutte(20, DODE, list(range(5)), 1.05)
assert check(20, DODE, DPOS, DADJ) == 12
assert max(math.hypot(*DPOS[v]) for v in range(15, 20)) < 1.05 / 7

ALT = ("Two drawings with straight edges. (a) A cube as a square with a smaller square inside it, one third of its "
       "size, the corners joined. (b) A dodecahedron with an outer pentagon: the other fifteen vertices crowd toward "
       "the middle, the innermost pentagon is tiny, and every face is a convex polygon.")


@figure("d3-kur-tutte-embedding", size=(4.0, 1.9), panels=2, alt=ALT)
def tutte_embedding(a, b):
    for c, pos, edges in ((a, CPOS, CUBE), (b, DPOS, DODE)):
        for u, v in edges:
            edge(c, pos[u], pos[v], width=style.VECTOR)
        for p in pos:
            c.point(p, r=1.8)
