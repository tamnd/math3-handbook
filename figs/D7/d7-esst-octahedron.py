"""D7, Chapter 2, fig:esst-octahedron. The join of a graph without a 4-cycle and a matching, for n = 9.

The method: the part A has 5 vertices and two triangles with a common vertex, the part B has 4 vertices and 2 edges. The
program counts the 28 edges, tests all sets of 6 vertices of the join for an octahedron, and checks for all splits of an
octahedron into 4 + 2 and 3 + 3 vertices that the first side has a 4-cycle and the second a path with 3 vertices.
"""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

IN_A = [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)]
IN_B = [(5, 6), (7, 8)]
CROSS = [(a, b) for a in range(5) for b in range(5, 9)]
E = {frozenset(e) for e in IN_A + IN_B + CROSS}
assert len(E) == 28


def octahedron(s):
    miss = [p for p in combinations(s, 2) if frozenset(p) not in E]
    return all(not set(p) & set(q) for p, q in combinations(miss, 2))


assert not any(octahedron(s) for s in combinations(range(9), 6))
OPP = [(0, 3), (1, 4), (2, 5)]
OCT = [p for p in combinations(range(6), 2) if p not in OPP]
OSET = {frozenset(p) for p in OCT}
for s in combinations(range(6), 4):
    assert any(all(frozenset((p[i], p[(i + 1) % 4])) in OSET for i in range(4)) for p in permutations(s))
for s in combinations(range(6), 3):
    assert sum(frozenset(p) in OSET for p in combinations(s, 2)) >= 2

PA = {0: (2, 2.55), 1: (0.2, 2.2), 2: (0.9, 3.1), 3: (3.8, 2.2), 4: (3.1, 3.1)}
PB = {5: (0.2, 0), 6: (1.4, 0), 7: (2.6, 0), 8: (3.8, 0)}
P = PA | PB
Q4 = {0: (0, 2.2), 1: (1.5, 1.9), 3: (3, 2.4), 4: (1.5, 3.0), 2: (0.7, 0), 5: (2.3, 0)}
Q3 = {0: (0.2, 2.8), 1: (1.5, 2.2), 3: (2.8, 2.8), 2: (0.2, 0), 4: (1.5, 0.6), 5: (2.8, 0)}

ALT = ("Three panels, each with a dashed line between an upper part A and a lower part B. First, five vertices in A "
       "with two triangles that share a vertex, four vertices in B with two separate edges, and all pairs between the "
       "parts. Second, an octahedron with four vertices in A, where a 4-cycle is marked. Third, an octahedron with "
       "three vertices in each part, where a path with three vertices in B is marked.")


@figure("d7-esst-octahedron", size=(FULL, 2.2), panels=3, aspect="auto", alt=ALT)
def octa(a, b, c):
    for u, v in CROSS:
        a.segment(P[u], P[v], color="light", width=0.6)
    for u, v in IN_A + IN_B:
        a.segment(P[u], P[v], color="ink", width=1.2)
    for p in P.values():
        a.point(p, r=2.0)
    for d, q, low in ((b, Q4, (2, 5)), (c, Q3, (2, 4, 5))):
        for u, v in OCT:
            inside = (u in low) == (v in low)
            hot = inside and (u in low) == (d is c)
            d.segment(q[u], q[v], color="accent" if hot else "ink" if inside else "light",
                      width=1.5 if hot else 1.0 if inside else 0.7)
        for p in q.values():
            d.point(p, r=2.0)
    for d, x1, cap in ((a, 4.0, "28 edges, $n = 9$"), (b, 3.2, "$4 + 2$ vertices"), (c, 3.2, "$3 + 3$ vertices")):
        d.segment((-0.5, 1.25), (x1, 1.25), color="muted", dash="dashed", width=0.7)
        d.label((-0.5, 1.5), "A", pos="above", size="footnotesize", gap=0.5)
        d.label((-0.5, 1.0), "B", pos="below", size="footnotesize", gap=0.5)
        d.caption = cap
