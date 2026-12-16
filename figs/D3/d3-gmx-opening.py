"""D3, Chapter 10, fig:gmx-opening. The 16 spanning trees of K_4, each on the four corners of a small square.

The method: the program lists the sets of three edges of K_4 that touch all four vertices without a cycle, checks
that there are 16 of them, and sorts them into the four stars and the twelve paths. Of the paths, four use three
sides of the square, four use one diagonal and four use both diagonals. Each row of the figure holds one kind.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import components, adjacency, edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

SQ = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (1.0, 1.0), 3: (0.0, 1.0)}
EDGES = list(combinations(range(4), 2))
DIAG = {(0, 2), (1, 3)}
TREES = [t for t in combinations(EDGES, 3) if len(components(adjacency(4, t))) == 1]
assert len(TREES) == 16


def kind(t):
    deg = [sum(v in e for e in t) for v in range(4)]
    if max(deg) == 3:
        return 0
    return 1 + len(DIAG & set(t))


ROWS = [[t for t in TREES if kind(t) == k] for k in range(4)]
assert [len(r) for r in ROWS] == [4, 4, 4, 4]

ALT = ("Sixteen small squares in four rows of four. Each square has a dot at each corner and draws all six edges "
       "between the corners, three of them in color and three in light grey. The colored edges form a star in the "
       "first row, a path along three sides in the second, a path with one diagonal in the third and a path with "
       "both diagonals in the fourth.")


@figure("d3-gmx-opening", size=(3.5, 3.5), alt=ALT)
def opening(c):
    for i, row in enumerate(ROWS):
        for j, t in enumerate(row):
            ox, oy = 1.6 * j, -1.6 * i
            P = {v: (ox + x, oy + y) for v, (x, y) in SQ.items()}
            for e in EDGES:
                if e not in t:
                    edge(c, P[e[0]], P[e[1]], color="light", width=0.7)
            for e in t:
                edge(c, P[e[0]], P[e[1]], color=f"series{i + 1}", width=style.CURVE)
            for v in range(4):
                dot(c, P[v], r=1.9)
