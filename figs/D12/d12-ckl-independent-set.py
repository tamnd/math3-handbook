"""D12, Chapter 12, fig:ckl-independent-set. The graph of the running example for the reduction to independent set.

The formula is C1 = (x1 or not x2 or x3), C2 = (not x1 or x2 or x3), C3 = (not x1 or not x2 or not x3). The program
builds the graph as ToIndependentSet in examples/D12/sat/reduce.go does: a triangle for each clause and an edge
between opposite literals. It checks that the graph has 15 edges, that {0, 4, 8} is independent, and that a search of
all sets of three vertices finds exactly the independent sets that come from the satisfying assignments.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, style, tint

F = [[(1, 1), (2, -1), (3, 1)], [(1, -1), (2, 1), (3, 1)], [(1, -1), (2, -1), (3, -1)]]
LIT = [lit for clause in F for lit in clause]
E = set()
for u, v in combinations(range(9), 2):
    if u // 3 == v // 3 or (LIT[u][0] == LIT[v][0] and LIT[u][1] != LIT[v][1]):
        E.add((u, v))
assert len(E) == 15
CHOSEN = {0, 4, 8}
assert not any((u, v) in E for u, v in combinations(sorted(CHOSEN), 2))
indep = [s for s in combinations(range(9), 3) if not any(p in E for p in combinations(s, 2))]
sats = [x for x in product([0, 1], repeat=3) if all(any((x[i - 1] == 1) == (s > 0) for i, s in cl) for cl in F)]
from_sats = {s for x in sats for s in product(*[[3 * j + t for t, (i, sg) in enumerate(cl) if (x[i - 1] == 1) == (sg > 0)]
                                                  for j, cl in enumerate(F)])}
assert set(indep) == from_sats

CX = [0.6, 2.6, 4.6]
POS = {}
for j, cx in enumerate(CX):
    POS[3 * j], POS[3 * j + 1], POS[3 * j + 2] = (cx - 0.5, 0.0), (cx, 0.75), (cx + 0.5, 0.0)
BEND = {(0, 3): -0.4, (0, 6): -1.05, (2, 8): -0.75, (5, 8): -0.4, (1, 4): 0.4, (4, 7): 0.4}
assert set(BEND) == {e for e in E if e[0] // 3 != e[1] // 3}


def tex(lit):
    i, s = lit
    return ("" if s > 0 else r"\neg ") + f"x_{i}"


ALT = ("Three triangles side by side, for the clauses C1, C2 and C3; their vertices are the literals x1, not x2, x3; "
       "not x1, x2, x3; and not x1, not x2, not x3. Curved edges join opposite literals: x1 in C1 with not x1 in C2 "
       "and in C3, not x2 in C1 with x2 in C2, x2 in C2 with not x2 in C3, x3 in C1 and in C2 with not x3 in C3. "
       "The vertices x1 in C1, x2 in C2 and not x3 in C3 are filled in the accent colour: an independent set.")


@figure("d12-ckl-independent-set", size=(FULL * 0.85, 2.3), alt=ALT)
def independent_set(c):
    for (u, v) in sorted(E):
        p, q = POS[u], POS[v]
        if (u, v) in BEND:
            mid = ((p[0] + q[0]) / 2, min(p[1], q[1]) + BEND[(u, v)] if BEND[(u, v)] < 0 else max(p[1], q[1]) + BEND[(u, v)])
            c.path([p, mid, q], color="muted", width=style.CTRL, smooth=True, dash="dashed")
        else:
            c.segment(p, q, color="ink", width=style.CTRL)
    for v, p in POS.items():
        hot = v in CHOSEN
        c.circle(p, 0.2, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.7) if hot else "white")
        c.label(p, tex(LIT[v]), pos="center", size="scriptsize")
    for j, cx in enumerate(CX):
        c.label((cx, 0.3), f"C_{j + 1}", pos="center", size="scriptsize", color="muted")
