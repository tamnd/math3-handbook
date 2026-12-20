"""D3, Chapter 5, fig:vcol-critical. Three 4-critical graphs: K4 and the odd wheels W5 and W7.

Each graph is drawn with a proper 4-coloring. The method: the program checks, by trying all colorings, that each
graph has chromatic number 4 and that removing any one edge leaves a graph with a proper 3-coloring.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d3kit import ring  # noqa: E402
from d1color import proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402


def colorable(n, edges, k):
    return any(proper(edges, dict(enumerate(c))) for c in itertools.product(range(k), repeat=n))


def wheel(n):
    return [(i, (i + 1) % n) for i in range(n)] + [(i, n) for i in range(n)]


GRAPHS = []
K4 = list(itertools.combinations(range(4), 2))
GRAPHS.append((dict(enumerate(ring(3, 1.0) + [(0.0, 0.0)])), K4, {0: 1, 1: 2, 2: 3, 3: 4}, "K_4"))
for n in (5, 7):
    pos = dict(enumerate(ring(n, 1.0)))
    pos[n] = (0.0, 0.0)
    col = {i: 1 + i % 2 for i in range(n - 1)}
    col[n - 1], col[n] = 3, 4
    GRAPHS.append((pos, wheel(n), col, f"W_{n}"))
for pos, edges, col, _ in GRAPHS:
    n = len(pos)
    assert proper(edges, col) and not colorable(n, edges, 3)
    assert all(colorable(n, [f for f in edges if f != e], 3) for e in edges)

ALT = ("Three graphs, each with its disks colored 1 to 4. (a) K4: a triangle with a centre disk joined to all three. "
       "(b) A wheel with a rim of five disks and a hub. (c) A wheel with a rim of seven disks and a hub. In each, the "
       "hub has color 4 and the rim uses 1, 2 and 3.")


@figure("d3-vcol-critical", size=(FULL, 1.7), panels=3, alt=ALT)
def critical(*panels):
    for c, (pos, edges, col, name) in zip(panels, GRAPHS):
        for u, v in edges:
            c.segment(pos[u], pos[v], width=style.VECTOR)
        for v, p in pos.items():
            vertex(c, p, col[v], r=0.17)
        c.caption = f"${name}$"
