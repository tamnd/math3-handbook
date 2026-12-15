"""D3, Chapter 5, fig:vcol-girth. The deletion method: remove one vertex from each short cycle.

A random graph on 14 vertices with edge probability 0.2, from a fixed seed: the first seed from 1 on for which the
graph has between two and four cycles of length at most 4, and for which removing one vertex per short cycle leaves a
graph with no cycle of length at most 4 and with at least one cycle. Panel (a) draws the edges of the short cycles
thick in the accent and the removed vertices hollow; panel (b) shows what is left. The method: the program lists all
cycles of length 3 and 4, picks the vertex in most of them until none is left, and checks the girth of the rest.
"""

import os
import random
import sys
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, ring  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N, P = 14, 0.2


def short_cycles(adj, vs):
    out = set()
    for k in (3, 4):
        for S in combinations(sorted(vs), k):
            for perm in permutations(S[1:]):
                cyc = (S[0],) + perm
                if all(cyc[(i + 1) % k] in adj[cyc[i]] for i in range(k)):
                    out.add(frozenset(tuple(sorted((cyc[i], cyc[(i + 1) % k]))) for i in range(k)))
    return out


def girth(adj, vs):
    best = None
    for s in vs:
        dist, par, q = {s: 0}, {s: None}, [s]
        for u in q:
            for w in adj[u]:
                if w not in vs:
                    continue
                if w not in dist:
                    dist[w], par[w] = dist[u] + 1, u
                    q.append(w)
                elif w != par[u]:
                    L = dist[u] + dist[w] + 1
                    best = L if best is None else min(best, L)
    return best


for SEED in range(1, 1000):
    rng = random.Random(SEED)
    EDGES = [(u, v) for u, v in combinations(range(N), 2) if rng.random() < P]
    ADJ = adjacency(N, EDGES)
    CYCLES = short_cycles(ADJ, range(N))
    if not 2 <= len(CYCLES) <= 4:
        continue
    left, GONE = set(CYCLES), []
    while left:
        v = max(range(N), key=lambda x: (sum(any(x in e for e in c) for c in left), -x))
        GONE.append(v)
        left = {c for c in left if not any(v in e for e in c)}
    REST = set(range(N)) - set(GONE)
    if len(GONE) <= len(CYCLES) and girth(ADJ, REST) is not None:
        break
assert not short_cycles(ADJ, REST) and girth(ADJ, REST) >= 5
SHORT = set().union(*CYCLES)
POS = dict(enumerate(ring(N, 1.0)))

ALT = ("Two drawings of the same fourteen vertices on a circle. (a) A random graph; the edges of its few cycles of "
       "length three or four are thick and colored, and one vertex on each such cycle is hollow. (b) The graph after "
       "the hollow vertices and their edges are removed: every cycle left has length five or more.")


@figure("d3-vcol-girth", size=(FULL, 2.2), panels=2, alt=ALT)
def girth_fig(a, b):
    for u, v in EDGES:
        if (u, v) in SHORT:
            a.segment(POS[u], POS[v], color="accent", width=style.CURVE + 0.3)
        else:
            a.segment(POS[u], POS[v], width=style.VECTOR)
    for v, p in POS.items():
        a.point(p, color="accent" if v in GONE else "ink", hollow=v in GONE, r=2.6)
    a.caption = "short cycles, one vertex each"
    for u, v in EDGES:
        if u in REST and v in REST:
            b.segment(POS[u], POS[v], width=style.VECTOR)
    for v, p in POS.items():
        if v in REST:
            b.point(p, r=2.6)
    b.caption = f"girth {girth(ADJ, REST)} after the deletion"
