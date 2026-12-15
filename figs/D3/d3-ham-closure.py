"""D3, Chapter 4, fig:ham-closure. A graph on 7 vertices and its closure, built in three rounds.

In each round the program adds every pair uv of nonadjacent vertices with deg u + deg v >= 7, with the degrees of the
graph at the start of the round. The method: the program runs the rounds, checks that they add 3, 4 and 3 edges and
end at K_7, and checks that the first graph fails the condition of Ore and the degree condition of Chvátal.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, key, ring  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N = 7
EDGES = [(0, 2), (0, 6), (1, 2), (1, 4), (1, 5), (2, 4), (3, 4), (3, 5), (3, 6), (4, 6), (5, 6)]


def degrees(es):
    adj = adjacency(N, es)
    return {v: len(adj[v]) for v in adj}


def rounds(es):
    es, out = {key(e) for e in es}, []
    while True:
        d = degrees(es)
        add = [(u, v) for u, v in combinations(range(N), 2) if (u, v) not in es and d[u] + d[v] >= N]
        if not add:
            return out, es
        out.append(add)
        es |= set(add)


ROUNDS, FINAL = rounds(EDGES)
assert [len(r) for r in ROUNDS] == [3, 4, 3] and len(FINAL) == N * (N - 1) // 2
D0 = degrees(EDGES)
assert any(D0[u] + D0[v] < N for u, v in combinations(range(N), 2) if key((u, v)) not in {key(e) for e in EDGES})
DS = sorted(D0.values())
assert any(DS[i - 1] <= i and DS[N - i - 1] < N - i for i in range(1, (N + 1) // 2))
POS = dict(enumerate(ring(N, 0.85)))

ALT = ("Four copies of seven dots on a circle. The first copy shows a graph with eleven edges. Each later copy adds "
       "the colored edges of one round, three, then four, then three, and the last copy is the complete graph.")


@figure("d3-ham-closure", size=(FULL, 1.45), panels=4, alt=ALT)
def closure(cs):
    have = [key(e) for e in EDGES]
    for k, c in enumerate(cs):
        new = ROUNDS[k - 1] if k else []
        for u, v in have:
            edge(c, POS[u], POS[v], color="ink" if not k else "muted", width=style.VECTOR)
        for u, v in new:
            edge(c, POS[u], POS[v], color="accent", width=style.CURVE * 1.5)
        have = have + list(new)
        d = degrees(have)
        for v, p in POS.items():
            c.point(p, str(d[v]), pos="auto", r=2.2)
