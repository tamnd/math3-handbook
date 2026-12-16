"""D3, Chapter 10, fig:gmx-cauchy-binet. The ten sets of three edges of K_4 minus the edge 34, the terms of the
Cauchy-Binet sum in the proof of the matrix-tree theorem.

The method: the program lists the ten sets, finds for each the square of the 3 x 3 minor of the reduced incidence
matrix (vertex 4 removed), and checks that it is 1 for the eight spanning trees and 0 for the two other sets. Those
two sets hold a triangle and miss a vertex. The sum is 8, which is also the determinant of the reduced Laplacian.
"""

import os
import sys
from itertools import combinations

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

EDGES = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]
SETS = list(combinations(EDGES, 3))
assert len(SETS) == 10
N = np.zeros((4, 5))
for j, (u, v) in enumerate(EDGES):
    N[u - 1, j], N[v - 1, j] = 1, -1
R = N[:3]


def term(s):
    cols = [EDGES.index(e) for e in s]
    return round(np.linalg.det(R[:, cols]) ** 2)


def is_tree(s):
    return len(components(adjacency([1, 2, 3, 4], s))) == 1


TREES = [s for s in SETS if is_tree(s)]
OTHER = [s for s in SETS if not is_tree(s)]
assert len(TREES) == 8 and all(term(s) == 1 for s in TREES)
assert all(term(s) == 0 for s in OTHER)
for s in OTHER:
    used = {v for e in s for v in e}
    assert len(used) == 3 and sorted(sum(v in e for e in s) for v in used) == [2, 2, 2]
L = R @ R.T
assert round(np.linalg.det(L)) == sum(term(s) for s in SETS) == 8

SQ = {1: (0.0, 0.0), 2: (1.0, 0.0), 3: (1.0, 1.0), 4: (0.0, 1.0)}
ORDER = TREES + OTHER

ALT = ("Ten small squares in two rows of five. Each has dots at its corners, labelled 1 and 2 at the bottom, 3 and 4 "
       "at the top, and draws three of the five edges of K4 minus the top side. Eight squares draw a spanning tree in "
       "color. The last two draw a grey triangle that misses one corner.")


@figure("d3-gmx-cauchy-binet", size=(4.25, 1.9), alt=ALT)
def cauchy_binet(c):
    for k, s in enumerate(ORDER):
        ox, oy = 1.7 * (k % 5), -1.8 * (k // 5)
        P = {v: (ox + x, oy + y) for v, (x, y) in SQ.items()}
        tree = s in TREES
        for e in EDGES:
            if e not in s:
                edge(c, P[e[0]], P[e[1]], color="light", width=0.7)
        for e in s:
            edge(c, P[e[0]], P[e[1]], color="series1" if tree else "muted", width=style.CURVE)
        for v in SQ:
            dot(c, P[v], r=1.9, label=str(v) if k == 0 else None,
                pos={1: "below left", 2: "below right", 3: "above right", 4: "above left"}[v], size="footnotesize")
