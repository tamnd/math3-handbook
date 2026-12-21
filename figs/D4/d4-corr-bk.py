"""D4, Chapter 8, fig:corr-bk. Two edge-disjoint open crossings of a box in bond percolation.

The box is the 10 x 10 grid of points of P3 (ex:indep-percolation), with its 180 edges. Each edge is open with
probability 1/2, independently, drawn with random.Random(13). An open crossing is a path of open edges from the left
side to the right side. The method: the program finds the largest number of edge-disjoint open crossings by
augmenting paths (unit capacities on the edges, both directions), checks that it is 2, and splits the flow into two
paths, which the figure draws in two colors over the open edges. It also draws 1000 samples with random.Random(5)
and checks that 541 of them have an open crossing and 111 have two edge-disjoint ones, so that the estimate
0.111 of the probability of two disjoint crossings is at most the square 0.292681 of the estimate 0.541.
"""

import random
from collections import deque

from mhb.figlib import FULL, figure, style

L = 10
SEED = 13
EDGES = [((x, y), (x + 1, y)) for y in range(L) for x in range(L - 1)] + \
        [((x, y), (x, y + 1)) for x in range(L) for y in range(L - 1)]
assert len(EDGES) == 180


def sample(rng, p=0.5):
    return [e for e in EDGES if rng.random() < p]


def flow(open_edges, limit=3):
    """The largest number (at most limit) of edge-disjoint open left-right crossings, and the arcs with flow."""
    cap, adj = {}, {}

    def arc(u, v, c):
        cap[(u, v)] = cap.get((u, v), 0) + c
        cap.setdefault((v, u), 0)
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)

    for u, v in open_edges:
        arc(u, v, 1)
        arc(v, u, 1)
    for y in range(L):
        arc("s", (0, y), L)
        arc((L - 1, y), "t", L)
    base = dict(cap)
    k = 0
    while k < limit:
        prev, queue = {"s": None}, deque(["s"])
        while queue and "t" not in prev:
            u = queue.popleft()
            for v in adj[u]:
                if v not in prev and cap[(u, v)] > 0:
                    prev[v] = u
                    queue.append(v)
        if "t" not in prev:
            break
        v = "t"
        while prev[v] is not None:
            u = prev[v]
            cap[(u, v)] -= 1
            cap[(v, u)] += 1
            v = u
        k += 1
    net = {}
    for (u, v), c in base.items():
        f = c - cap[(u, v)]  # the net flow from u to v, since the arcs of an edge have equal capacities
        if f > 0:
            net[(u, v)] = f
    return k, net


def paths(net, k):
    """Split the flow into k paths from s to t: walk along arcs with flow, use each unit once, cut out loops."""
    net, out = dict(net), []
    for _ in range(k):
        walk = ["s"]
        while walk[-1] != "t":
            u = walk[-1]
            v = next(v for (x, v) in sorted(net, key=str) if x == u and net[(x, v)] > 0)
            net[(u, v)] -= 1
            if v in walk:
                walk = walk[:walk.index(v)]
            walk.append(v)
        out.append(walk[1:-1])
    return out


OPEN = sample(random.Random(SEED))
K, NET = flow(OPEN)
assert K == 2
CROSS = paths(NET, K)
assert not set(zip(CROSS[0], CROSS[0][1:])) & {e for q in [CROSS[1]] for e in zip(q, q[1:])}
for q in CROSS:
    assert q[0][0] == 0 and q[-1][0] == L - 1
    assert all(((a, b) in OPEN or (b, a) in OPEN) for a, b in zip(q, q[1:]))

rng = random.Random(5)
COUNTS = [0, 0, 0, 0]
for _ in range(1000):
    COUNTS[flow(sample(rng), limit=2)[0]] += 1
ONE, TWO = 1000 - COUNTS[0], COUNTS[2]
assert (ONE, TWO) == (541, 111) and TWO / 1000 <= (ONE / 1000) ** 2

ALT = ("A 10 by 10 grid of points with the open edges drawn in gray, about half of all edges. Two paths of open "
       "edges in two colors cross the box from the left side to the right side; they share no edge.")


@figure("d4-corr-bk", size=(FULL, 2.6), alt=ALT)
def bk(c):
    c.rounded_rect(-0.3, -0.3, L - 0.7, L - 0.7, 0.1, color="light", width=style.CTRL)
    for u, v in OPEN:
        c.segment(u, v, color="muted", width=style.CTRL)
    for q, col in zip(CROSS, ("series1", "series2")):
        c.path(q, color=col, width=style.CURVE)
    for x in range(L):
        for y in range(L):
            c.point((x, y), color="muted", r=0.9)
