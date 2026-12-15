"""D1, Chapter 10, fig:hamilton-dodecahedron. The graph of the dodecahedron and a Hamiltonian cycle in it.

Hamilton's game of 1857 asks for a round trip along the edges of a dodecahedron through all its 20 corners. The
graph is drawn flat: an outer 5-cycle, a middle 10-cycle and an inner 5-cycle, with 30 edges, each vertex of degree
3. The method: the program builds the graph, checks the counts, finds a Hamiltonian cycle by a backtracking search
from vertex 0, and draws its 20 edges in the accent colour.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

OUT, MID, INN = range(0, 5), range(5, 15), range(15, 20)
POS = ring(5, 1.0) + ring(10, 0.66) + ring(5, 0.36, start=90 + 36)
EDGES = [(i, (i + 1) % 5) for i in range(5)] + [(5 + j, 5 + (j + 1) % 10) for j in range(10)] + \
        [(15 + i, 15 + (i + 1) % 5) for i in range(5)] + [(i, 5 + 2 * i) for i in range(5)] + \
        [(5 + 2 * i + 1, 15 + i) for i in range(5)]
ADJ = {v: set() for v in range(20)}
for u, v in EDGES:
    ADJ[u].add(v)
    ADJ[v].add(u)
assert len(EDGES) == 30 and all(len(ADJ[v]) == 3 for v in ADJ)


def search(path, seen):
    if len(path) == 20:
        return path if 0 in ADJ[path[-1]] else None
    for w in sorted(ADJ[path[-1]]):
        if w not in seen:
            r = search(path + [w], seen | {w})
            if r:
                return r
    return None


CYCLE = search([0], {0})
assert CYCLE is not None
HAM = [(CYCLE[i], CYCLE[(i + 1) % 20]) for i in range(20)]

ALT = ("A flat drawing of the dodecahedron: a pentagon outside, a ring of ten dots in the middle and a small pentagon "
       "inside, with thirty edges and three edges at each dot. Twenty coloured edges form one cycle that passes "
       "through all twenty dots; the other ten edges are grey.")


@figure("d1-hamilton-dodecahedron", size=(WIDE * 0.5, 1.9), alt=ALT)
def dodecahedron(c):
    graph_plot(c, POS, EDGES, accent=HAM, light=[e for e in EDGES if e not in HAM and e[::-1] not in HAM])
