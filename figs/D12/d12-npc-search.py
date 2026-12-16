"""D12, Chapter 11, fig:npc-search. Finding a clique with a decision procedure by deleting vertices.

The graph has the vertices 0, ..., 5, two triangles 012 and 345, and the edge 23. With k = 3 the program runs
alg:npc-search-clique, with a search of all triples as the decision procedure: the first call says yes, and then the
vertices are tried in the order 0, ..., 5. Deleting 0, 1 and 2 leaves the triangle 345, so they go. Deleting 3, 4 or 5
would leave no triangle, so they stay. The program checks the answers of the 7 calls and that the edges left form the
clique {3, 4, 5}.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

N, K = 6, 3
EDGES = {frozenset(e) for e in [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (3, 5)]}


def has_clique(edges):
    return any(all(frozenset(p) in edges for p in combinations(s, 2)) for s in combinations(range(N), K))


assert has_clique(EDGES)
STEPS, cur = [], set(EDGES)
for v in range(N):
    trial = {e for e in cur if v not in e}
    ok = has_clique(trial)
    if ok:
        cur = trial
    STEPS.append((v, ok, set(cur)))
assert [ok for _, ok, _ in STEPS] == [True, True, True, False, False, False]
assert cur == {frozenset(p) for p in combinations((3, 4, 5), 2)}
POS = {0: (0.0, 0.45), 1: (0.0, -0.45), 2: (0.45, 0.0), 3: (0.95, 0.0), 4: (1.4, 0.45), 5: (1.4, -0.45)}

ALT = ("Six small copies of a graph on the vertices 0 to 5, with the triangles 012 and 345 joined by the edge 23. "
       "Each copy shows the graph after one trial. Trials 0, 1 and 2 delete the edges of the tried vertex, since a "
       "triangle remains. Trials 3, 4 and 5 keep the vertex, since deleting it would leave no triangle. The last "
       "copy shows only the triangle 345, in the accent colour.")


@figure("d12-npc-search", size=(FULL, 2.6), panels=6, cols=3, alt=ALT)
def search(*cs):
    for c, (v, ok, edges) in zip(cs, STEPS):
        for e in EDGES:
            p, q = sorted(e)
            alive = e in edges
            c.segment(POS[p], POS[q], color=("accent" if v == N - 1 else "ink") if alive else "light",
                      width=style.CTRL, dash="solid" if alive else "dotted")
        for u, p in POS.items():
            hot = u == v
            c.circle(p, 0.12, color="accent" if hot else "ink", width=style.CTRL,
                     fill=tint("accent", 0.75) if hot else "white")
            c.label(p, str(u), pos="center", size="scriptsize")
        c.text((0.7, -0.62), f"try {v}: " + ("yes, delete" if ok else "no, keep"), pos="below", size="footnotesize")
