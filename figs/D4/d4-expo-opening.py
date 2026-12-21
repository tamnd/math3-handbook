"""D4, Chapter 7, fig:expo-opening. The law of the chromatic number of G(n, p) for p = n^(-0.9).

The method: for each n = 50, 100, 200, 400 the program draws 1000 graphs G(n, n^(-0.9)) from one Python
random.Random(7), in this order, with geometric skips between the edges. It finds the chromatic number of each
component exactly: 1 for an isolated vertex, 2 for a bipartite component with an edge, and otherwise the least
k >= 3 for which the k-core can be colored with k colors by backtracking. A graph can be colored with k colors if and
only if its k-core can. The program checks that every chromatic number is 2 or 3, and that the graphs with
chromatic number 3 number 629, 892, 992 and 1000 of the 1000 for the four values of n.
"""

import math
import random
from collections import Counter

from mhb.figlib import FULL, figure

NS, SAMPLES = (50, 100, 200, 400), 1000
rng = random.Random(7)


def gnp(n, p):
    adj = [set() for _ in range(n)]
    lq = math.log1p(-p)
    v, w = 1, -1
    while v < n:
        w += 1 + int(math.log(1.0 - rng.random()) / lq)
        while w >= v and v < n:
            w -= v
            v += 1
        if v < n:
            adj[v].add(w)
            adj[w].add(v)
    return adj


def colorable(adj, verts, k):
    core, deg = set(verts), {v: len(adj[v] & verts) for v in verts}
    stack = [v for v in verts if deg[v] < k]
    while stack:
        v = stack.pop()
        if v not in core:
            continue
        core.discard(v)
        for u in adj[v]:
            if u in core:
                deg[u] -= 1
                if deg[u] == k - 1:
                    stack.append(u)
    order, col = sorted(core, key=lambda v: -len(adj[v] & core)), {}

    def place(i):
        if i == len(order):
            return True
        v = order[i]
        used = {col[u] for u in adj[v] if u in col}
        for c in range(k):
            if c not in used:
                col[v] = c
                if place(i + 1):
                    return True
                del col[v]
        return False

    return place(0)


def chromatic(adj):
    best, seen = 1, set()
    for s in range(len(adj)):
        if s in seen or not adj[s]:
            continue
        side, stack, bipartite = {s: 0}, [s], True
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if u not in side:
                    side[u] = 1 - side[v]
                    stack.append(u)
                elif side[u] == side[v]:
                    bipartite = False
        seen |= set(side)
        k = 2
        if not bipartite:
            k = 3
            while not colorable(adj, set(side), k):
                k += 1
        best = max(best, k)
    return best


LAW = {n: Counter(chromatic(gnp(n, n ** -0.9)) for _ in range(SAMPLES)) for n in NS}
assert all(set(LAW[n]) <= {2, 3} for n in NS)
assert [LAW[n][3] for n in NS] == [629, 892, 992, 1000]

ALT = ("Stacked bars for n = 50, 100, 200 and 400: the fractions of 1000 graphs G(n, n^(-0.9)) with chromatic number "
       "2 and 3. No graph has another value. The fraction with chromatic number 3 is " +
       ", ".join("%.3f" % (LAW[n][3] / SAMPLES) for n in NS) + ".")


@figure("d4-expo-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 4.6, 0, 1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], xticklabels=[str(n) for n in NS],
           yticks=[0.5, 1])
    for i, n in enumerate(NS, start=1):
        two, three = LAW[n][2] / SAMPLES, LAW[n][3] / SAMPLES
        c.region([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, three), (i - 0.3, three)], color="series1",
                 edge="series1", width=0.5)
        if two > 0:
            c.region([(i - 0.3, three), (i + 0.3, three), (i + 0.3, 1), (i - 0.3, 1)], color="light", edge="muted",
                     width=0.5)
        c.label((i + 0.3, three / 2), "%.3f" % three, pos="right", size="footnotesize")
    c.label((4.6, 0.75), r"\chi = 3", pos="right", size="footnotesize")
    c.label((0.7, 1), r"\chi = 2", pos="above", size="footnotesize")
