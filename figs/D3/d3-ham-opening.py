"""D3, Chapter 4, fig:ham-opening. Two polyhedra: the dodecahedron has a Hamiltonian cycle, the Herschel graph has none.

Left: the dodecahedron as in D1, with a Hamiltonian cycle that a backtracking search finds. Right: the Herschel
graph, 11 vertices and 18 edges, bipartite with sides of 5 and 6 vertices. The method: the program checks the
counts and the bipartition, finds the cycle on the left, and checks by a full search that the right graph has no
Hamiltonian cycle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, graph_plot, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

DPOS = ring(5, 1.0) + ring(10, 0.66) + ring(5, 0.36, start=90 + 36)
DEDGES = [(i, (i + 1) % 5) for i in range(5)] + [(5 + j, 5 + (j + 1) % 10) for j in range(10)] + \
         [(15 + i, 15 + (i + 1) % 5) for i in range(5)] + [(i, 5 + 2 * i) for i in range(5)] + \
         [(5 + 2 * i + 1, 15 + i) for i in range(5)]

HEDGES = [(0, 1), (0, 3), (0, 4), (1, 2), (1, 5), (1, 6), (2, 3), (2, 7), (3, 8), (3, 9), (4, 5), (4, 9), (5, 10),
          (6, 7), (6, 10), (7, 8), (8, 10), (9, 10)]
HPOS = {7: (0, 1.0), 6: (-1.0, 0), 8: (1.0, 0), 10: (0, -1.0), 2: (0, 0.55), 1: (-0.45, 0.2), 3: (0.45, 0.2),
        0: (0, 0.05), 4: (0, -0.3), 5: (-0.4, -0.45), 9: (0.4, -0.45)}


def cycles(adj, n, path, seen, out, stop=1):
    if len(out) >= stop:
        return out
    if len(path) == n:
        if path[0] in adj[path[-1]]:
            out.append(list(path))
        return out
    for w in adj[path[-1]]:
        if w not in seen:
            seen.add(w)
            path.append(w)
            cycles(adj, n, path, seen, out, stop)
            path.pop()
            seen.discard(w)
    return out


DADJ, HADJ = adjacency(20, DEDGES), adjacency(11, HEDGES)
assert len(DEDGES) == 30 and all(len(DADJ[v]) == 3 for v in DADJ)
C = cycles(DADJ, 20, [0], {0}, [])[0]
HAM = [key((C[i], C[(i + 1) % 20])) for i in range(20)]
SIDE = {0, 2, 5, 6, 8, 9}
assert len(HEDGES) == 18 and all((u in SIDE) != (v in SIDE) for u, v in HEDGES)
assert sorted(len(HADJ[v]) for v in HADJ) == [3] * 8 + [4] * 3
assert cycles(HADJ, 11, [0], {0}, []) == []

ALT = ("Left: the flat drawing of the dodecahedron, with a colored cycle through all twenty dots. Right: the Herschel "
       "graph, eleven dots in a diamond, five filled and six hollow. Each edge joins a filled dot to a hollow dot.")


@figure("d3-ham-opening", size=(WIDE * 0.95, 1.8), panels=2, alt=ALT)
def opening(c, d):
    graph_plot(c, DPOS, DEDGES, accent=HAM, light=[e for e in DEDGES if key(e) not in HAM])
    for u, v in HEDGES:
        d.segment(HPOS[u], HPOS[v], width=0.8)
    for v, p in HPOS.items():
        d.point(p, None, color="accent", hollow=v in SIDE, r=2.4)
