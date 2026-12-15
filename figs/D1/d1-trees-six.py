"""D1, Chapter 11, fig:trees-six. The six trees with six vertices, up to isomorphism.

The trees are, in order: the path, the path of five vertices with a leaf at its second vertex, the same with a leaf at
its middle vertex, the double star, the spider with legs of lengths 2, 1, 1, 1, and the star. Under each tree stands
its number of leaves. The method: the program lists all 6^4 = 1296 labelled trees on six vertices by Prüfer codes,
sorts them into isomorphism classes by trying all 720 relabellings, and checks that there are six classes and that
the six drawn trees fall into six different classes.
"""

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402


def decode(code, n):
    deg = [1] * n
    for v in code:
        deg[v] += 1
    edges = []
    for v in code:
        leaf = min(u for u in range(n) if deg[u] == 1)
        edges.append((leaf, v))
        deg[leaf] -= 1
        deg[v] -= 1
    u, w = [x for x in range(n) if deg[x] == 1]
    edges.append((u, w))
    return edges


PERMS = list(itertools.permutations(range(6)))


def canon(edges):
    return min(tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in edges)) for p in PERMS)


CLASSES = {canon(decode(c, 6)) for c in itertools.product(range(6), repeat=4)}
assert len(CLASSES) == 6

S = 0.36
TREES = [
    ([(i * S, 0.0) for i in range(6)], [(i, i + 1) for i in range(5)]),
    ([(i * S, 0.0) for i in range(5)] + [(S, 0.5)], [(i, i + 1) for i in range(4)] + [(1, 5)]),
    ([(i * S, 0.0) for i in range(5)] + [(2 * S, 0.5)], [(i, i + 1) for i in range(4)] + [(2, 5)]),
    ([(0.55, 0.25), (1.05, 0.25), (0.15, 0.55), (0.15, -0.05), (1.45, 0.55), (1.45, -0.05)],
     [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)]),
    ([(0.6, 0.25), (1.05, 0.25), (1.5, 0.25), (0.6, 0.7), (0.15, 0.25), (0.6, -0.2)],
     [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5)]),
    ([(0.7, 0.25)] + [(0.7 + 0.45 * math.cos(a), 0.25 + 0.45 * math.sin(a)) for a in
                      [math.pi / 10 + k * 2 * math.pi / 5 for k in range(5)]], [(0, k) for k in range(1, 6)]),
]
assert len({canon(e) for _, e in TREES}) == 6 and all(canon(e) in CLASSES for _, e in TREES)
LEAVES = [sum(1 for v in range(6) if sum(v in e for e in edges) == 1) for _, edges in TREES]
assert LEAVES == [2, 3, 3, 4, 4, 5]

ALT = ("Six small trees, each with six dots, in two rows of three. Top row: a path of six dots; a path of five dots "
       "with one more dot above the second; a path of five dots with one more dot above the middle. Bottom row: two "
       "joined centres with two leaves each; a centre with three leaves and one path of two edges; a star with five "
       "leaves. Under each tree: its number of leaves, 2, 3, 3, 4, 4 and 5.")


@figure("d1-trees-six", size=(WIDE, 1.9), alt=ALT)
def trees_six(c):
    for k, (pos, edges) in enumerate(TREES):
        dx, dy = 2.4 * (k % 3), -1.4 * (k // 3)
        at = [(x + dx, y + dy) for x, y in pos]
        graph_plot(c, at, edges)
        c.label((dx + 0.75, dy - 0.45), f"{LEAVES[k]}\\ \\text{{leaves}}", pos="center", color="muted",
                size="footnotesize")
