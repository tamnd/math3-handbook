"""D3, Chapter 9, fig:dig-topological. A directed acyclic graph on eight vertices in four layers.

The layers from left to right are {0, 1}, {2, 3}, {4, 5, 6} and {7}. The method: the program checks that every arc
goes to a later layer, that the numbers 1 to 8 (layer by layer, top to bottom) form a topological order, and that the
graph has no directed cycle, by Kahn's algorithm.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot  # noqa: E402

from mhb.figlib import figure  # noqa: E402

LAYERS = [[0, 1], [2, 3], [4, 5, 6], [7]]
ARCS = [(0, 2), (0, 3), (1, 3), (2, 4), (2, 5), (3, 5), (3, 6), (4, 7), (5, 7), (6, 7)]
LAYER = {v: i for i, L in enumerate(LAYERS) for v in L}
assert all(LAYER[u] < LAYER[v] for u, v in ARCS)
NUM = {v: k + 1 for k, v in enumerate(v for L in LAYERS for v in L)}
assert all(NUM[u] < NUM[v] for u, v in ARCS)


def kahn(n, arcs):
    indeg = [0] * n
    for _, v in arcs:
        indeg[v] += 1
    todo, order = [v for v in range(n) if indeg[v] == 0], []
    while todo:
        u = todo.pop()
        order.append(u)
        for x, v in arcs:
            if x == u:
                indeg[v] -= 1
                if indeg[v] == 0:
                    todo.append(v)
    return order


assert len(kahn(8, ARCS)) == 8
POS = {}
for i, L in enumerate(LAYERS):
    for j, v in enumerate(L):
        POS[v] = (1.1 * i, 0.55 * ((len(L) - 1) / 2 - j))

ALT = ("Eight dots in four columns of two, two, three and one dots, with arrows that all point to the right, from a "
       "column to a later one. The numbers 1 to 8 stand below the dots, column by column from top to bottom.")


@figure("d3-dig-topological", size=(3.6, 1.6), alt=ALT)
def topological(c):
    for u, v in ARCS:
        arc(c, POS[u], POS[v], gap=0.1)
    for v in POS:
        dot(c, POS[v], label=str(NUM[v]), pos="below")
