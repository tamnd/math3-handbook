"""D12, Chapter 6, fig:gra-opening. The twelve chapters of D12 as a directed graph, drawn in a topological order.

An arc from i to j means that Chapter j uses Chapter i. The vertices stand on a line in the order that Kahn's algorithm
with a queue gives, so every arc goes from left to right; short arcs are straight; the longer arcs bend away from the
line, the arcs out of 1 below and the others above. The arcs of a longest chain are in the accent colour. The program runs Kahn's algorithm, checks that every arc
goes forward, counts the topological orders by a table over subsets (7200), counts the arcs (24) and finds the longest
chain 1, 2, 4, 6, 8, 11, 12 by the method of alg:gra-dag-paths.
"""

import math
from collections import deque

from mhb.figlib import FULL, figure, style

# The chapters that each chapter uses (the "Prerequisites" of its index), as in fig:d12-chapter-graph.
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 4], 6: [1, 4], 7: [2, 4, 5, 6], 8: [1, 6], 9: [1, 6], 10: [1, 2],
        11: [1, 8], 12: [6, 8, 11]}
V = list(range(1, 13))
ARCS = sorted((u, v) for v, us in USES.items() for u in us)
OUT = {v: sorted(w for u, w in ARCS if u == v) for v in V}


def kahn():
    indeg = {v: sum(1 for _, w in ARCS if w == v) for v in V}
    q, order = deque(v for v in V if indeg[v] == 0), []
    while q:
        u = q.popleft()
        order.append(u)
        for v in OUT[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order


def count_orders():
    pred = {v: {u for u, w in ARCS if w == v} for v in V}
    ways = {frozenset(): 1}
    for _ in V:
        nxt = {}
        for s, k in ways.items():
            for v in V:
                if v not in s and pred[v] <= s:
                    t = s | {v}
                    nxt[t] = nxt.get(t, 0) + k
        ways = nxt
    return ways[frozenset(V)]


def longest_chain(order):
    best, par = {1: 0}, {}
    for u in order:
        for v in OUT[u]:
            if u in best and best[u] + 1 > best.get(v, -1):
                best[v], par[v] = best[u] + 1, u
    chain = [12]
    while chain[-1] != 1:
        chain.append(par[chain[-1]])
    return chain[::-1]


ORDER = kahn()
POS = {v: i for i, v in enumerate(ORDER)}
CHAIN = longest_chain(ORDER)
assert ORDER == [1, 2, 3, 4, 10, 5, 6, 7, 8, 9, 11, 12]
assert all(POS[u] < POS[v] for u, v in ARCS)
assert len(ARCS) == 24 and count_orders() == 7200
assert CHAIN == [1, 2, 4, 6, 8, 11, 12]
ACCENT = set(zip(CHAIN, CHAIN[1:]))

ALT = ("Twelve numbered circles on a horizontal line in the order 1, 2, 3, 4, 10, 5, 6, 7, 8, 9, 11, 12. Twenty-four "
       "arrows join them, all pointing to the right: arrows between neighbours are straight, and the arrows out of 1 "
       "bend below the line, and the other longer arrows bend above it. The six arrows of the chain 1, 2, 4, 6, 8, 11, 12 are in the accent colour.")

R, DX = 0.24, 1.0


def at(v):
    return (POS[v] * DX, 0.0)


def bent(p, q, h, n=40):
    """Points of the quadratic curve from p to q with the height h, cut off at the two circles."""
    (x0, y0), (x1, y1) = p, q
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 2 * h
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1
        if math.dist((x, y), p) > R + 0.03 and math.dist((x, y), q) > R + 0.03:
            pts.append((x, y))
    return pts


@figure("d12-gra-opening", size=(FULL, 2.8), alt=ALT)
def opening(c):
    for u, v in ARCS:
        span = POS[v] - POS[u]
        col, wid = ("accent", style.CURVE) if (u, v) in ACCENT else ("ink", style.CTRL)
        # straight between neighbours; the fan out of 1 below the line, the other arcs above it
        h = 0.0 if span == 1 else (-0.05 - 0.16 * span if u == 1 else 0.05 + 0.16 * span)
        c.path(bent(at(u), at(v), h), color=col, width=wid, arrow="->", smooth=True)
    for v in V:
        c.circle(at(v), R, color="ink", width=style.CTRL, fill="white")
        c.label(at(v), str(v), pos="center", size="footnotesize")
