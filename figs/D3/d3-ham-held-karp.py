"""D3, Chapter 4, fig:ham-held-karp. The table of the Bellman-Held-Karp program for a graph on 5 vertices.

The graph is the 5-cycle 0 1 2 3 4 with the chords 1 3 and 2 4. Row S lists the sets of vertices that contain 0, by
size; column v is the last vertex. A dot in row S and column v says that some path starts at 0, visits exactly the
vertices of S, and ends at v. The method: the program fills the table by the rule of the text, checks each entry
against a search over all orders of S, and checks that the last row has dots at all of 1, 2, 3, 4. Two of them, 1 and 4,
are neighbours of 0, so a Hamiltonian cycle exists.
"""

import os
import sys
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, ring  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N = 5
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3), (2, 4)]
ADJ = adjacency(N, EDGES)
ROWS = [frozenset((0,) + t) for k in range(1, N) for t in combinations(range(1, N), k)]
REACH = {frozenset([0]): {0}}
for S in ROWS:
    REACH[S] = {v for v in S if v != 0 and any(u in REACH[S - {v}] and v in ADJ[u] for u in S - {v})}


def brute(S, v):
    rest = [w for w in S if w not in (0, v)]
    return any(all(b in ADJ[a] for a, b in zip((0,) + p, p + (v,))) for p in permutations(rest))


assert all((v in REACH[S]) == brute(S, v) for S in ROWS for v in S if v != 0)
FULLSET = frozenset(range(N))
assert REACH[FULLSET] == {1, 2, 3, 4} and REACH[FULLSET] & set(ADJ[0]) == {1, 4}
GPOS = {v: (p[0] - 2.4, p[1] + 0.2) for v, p in enumerate(ring(N, 0.75))}
H, W = 0.155, 0.36

ALT = ("Left: a graph on five dots 0 to 4, a pentagon with the chords 1 3 and 2 4. Right: a table with fifteen rows, "
       "one for each set that contains 0, from {0, 1} to {0, 1, 2, 3, 4}, and four columns for the last vertex 1 to "
       "4. Filled dots mark the reachable pairs and small rings the others. In the last row, the dots at 1 and 4 are "
       "colored, since 1 and 4 are neighbours of 0.")


@figure("d3-ham-held-karp", size=(FULL * 0.75, 2.75), alt=ALT)
def held_karp(c):
    for u, v in EDGES:
        edge(c, GPOS[u], GPOS[v], width=style.VECTOR)
    for v, p in GPOS.items():
        c.point(p, str(v), pos="auto", r=2.4)
    top = 1.2
    for j in range(1, N):
        c.label((W * j, top + 0.02), str(j), pos="above", size="footnotesize")
    for r, S in enumerate(ROWS):
        y = top - H * (r + 0.5)
        name = "\\{" + ",".join(str(v) for v in sorted(S)) + "\\}"
        c.label((W * 0.45, y), name, pos="left", size="footnotesize")
        for j in range(1, N):
            if j in S and j in REACH[S]:
                last = S == FULLSET and j in ADJ[0]
                c.point((W * j, y), None, color="accent" if last else "ink", r=2.6 if last else 1.9)
            elif j in S:
                c.point((W * j, y), None, color="muted", hollow=True, r=1.6)
    for r in range(len(ROWS) + 1):
        if r in (0, 4, 10, 14, 15):
            c.segment((-1.0, top - H * r), (W * (N - 0.4), top - H * r), color="light", width=style.GRID)
