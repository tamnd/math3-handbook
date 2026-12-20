"""D4, Chapter 2, fig:altr-dominating-greedy. Dominating sets of random graphs: the bound, the random method and the
greedy method.

The method: for each edge probability q in the list Q the program draws one graph G(400, q) from a seeded generator
and finds its minimum degree delta. It runs the random method of the text 20 times with p = ln(delta + 1)/(delta + 1)
and takes the mean size, and it runs the greedy method once. It checks that each set dominates the graph, that the
mean of the random method is at most the bound n (1 + ln(delta + 1))/(delta + 1) and that the greedy set is smaller
than the bound plus 1.
"""

import math
import random
from itertools import combinations

from mhb.figlib import WIDE, figure, style

N, RUNS = 400, 20
Q = [0.03, 0.05, 0.08, 0.12, 0.17, 0.24, 0.32]
rng = random.Random(2026)


def gnp(q):
    adj = [[] for _ in range(N)]
    for u, v in combinations(range(N), 2):
        if rng.random() < q:
            adj[u].append(v)
            adj[v].append(u)
    return adj


def dominates(adj, d):
    return all(v in d or any(u in d for u in adj[v]) for v in range(N))


def random_set(adj, p):
    x = {v for v in range(N) if rng.random() < p}
    y = {v for v in range(N) if v not in x and not any(u in x for u in adj[v])}
    return x | y


def greedy(adj):
    dom, d = [False] * N, set()
    while not all(dom):
        v = max(range(N), key=lambda w: (sum(not dom[u] for u in adj[w] + [w]), -w))
        d.add(v)
        for u in adj[v] + [v]:
            dom[u] = True
    return d


def bound(delta):
    return (1 + math.log(delta + 1)) / (delta + 1)


DATA = []
for q in Q:
    adj = gnp(q)
    delta = min(len(a) for a in adj)
    p = math.log(delta + 1) / (delta + 1)
    sets = [random_set(adj, p) for _ in range(RUNS)]
    g = greedy(adj)
    assert all(dominates(adj, s) for s in sets) and dominates(adj, g)
    mean = sum(len(s) for s in sets) / RUNS
    assert mean <= N * bound(delta) and len(g) < N * bound(delta) + 1
    DATA.append((delta, mean / N, len(g) / N))
assert DATA[0][0] >= 2 and all(a[0] < b[0] for a, b in zip(DATA, DATA[1:]))
DMAX = DATA[-1][0]

ALT = ("A plot of the size of a dominating set, as a part of n = 400, against the minimum degree delta. A solid curve, "
       "the bound, falls from 0.7 near delta = 2 to about 0.06 near delta = 98. Hollow dots, the random method, lie "
       "under the curve, and filled dots, the greedy method, lie well under it.")


@figure("d4-altr-dominating-greedy", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def greedy_fig(c):
    top = 0.7
    c.axes(0, DMAX + 5, 0, top, xlabel=r"\delta", ylabel="", yticks=[0.2, 0.4, 0.6])
    c.curve([(t, bound(t)) for t in [1.5 + i * (DMAX + 3.5) / 200 for i in range(201)] if bound(t) <= top])
    for delta, mean, gr in DATA:
        c.point((delta, mean), color="ink", hollow=True, r=2.2)
        c.point((delta, gr), color="ink", r=1.8)
