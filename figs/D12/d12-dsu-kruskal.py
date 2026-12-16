"""D12, Chapter 5, fig:dsu-kruskal. Kruskal's algorithm on an 8 by 8 grid graph with random weights.

The 112 edges of the grid get weights from random.Random(1062). The program sorts them and runs Kruskal's algorithm
with union by rank and path compression. The left panel is the forest of the first 40 tree edges: each tree with two
or more vertices gets a series colour, and the single vertices are grey. The seed is one for which that forest has 5
such trees, one for each series colour. The right panel is the whole tree. The program checks that it has 63 edges and
that its weight equals the weight of the tree that Prim's algorithm finds.
"""

import heapq
import random

from mhb.figlib import FULL, figure, style

N = 8
rnd = random.Random(1062)
EDGES = []
for i in range(N):
    for j in range(N):
        v = N * i + j
        if j < N - 1:
            EDGES.append((rnd.random(), v, v + 1))
        if i < N - 1:
            EDGES.append((rnd.random(), v, v + N))
assert len(EDGES) == 112


class DSU:
    def __init__(self, n):
        self.p, self.r = list(range(n)), [0] * n

    def find(self, x):
        root = x
        while self.p[root] != root:
            root = self.p[root]
        while self.p[x] != root:
            self.p[x], x = root, self.p[x]
        return root

    def union(self, x, y):
        a, b = self.find(x), self.find(y)
        if a == b:
            return False
        if self.r[a] < self.r[b]:
            a, b = b, a
        self.p[b] = a
        if self.r[a] == self.r[b]:
            self.r[a] += 1
        return True


d = DSU(N * N)
TREE = [(w, a, b) for w, a, b in sorted(EDGES) if d.union(a, b)]
assert len(TREE) == N * N - 1

adj = {v: [] for v in range(N * N)}
for w, a, b in EDGES:
    adj[a].append((w, b))
    adj[b].append((w, a))
seen, heap, prim = {0}, list(adj[0]), 0.0
heapq.heapify(heap)
while heap:
    w, v = heapq.heappop(heap)
    if v in seen:
        continue
    seen.add(v)
    prim += w
    for e in adj[v]:
        heapq.heappush(heap, e)
assert len(seen) == N * N and abs(prim - sum(w for w, _, _ in TREE)) < 1e-12

d = DSU(N * N)
for _, a, b in TREE[:40]:
    d.union(a, b)
GROUPS = {}
for v in range(N * N):
    GROUPS.setdefault(d.find(v), []).append(v)
TREES = sorted((g for g in GROUPS.values() if len(g) > 1), key=len, reverse=True)
assert [len(g) for g in TREES] == [21, 14, 6, 2, 2]
COLOR = {v: f"series{k + 1}" for k, g in enumerate(TREES) for v in g}
assert sum(1 for g in GROUPS.values() if len(g) == 1) == 19

ALT = ("Two panels, each an 8 by 8 grid of dots with the grid edges in light grey. On the left, the 40 lightest tree "
       "edges, which form five trees of 21, 14, 6, 2 and 2 vertices, each in its own colour; 19 dots are single and "
       "grey. On the right, the 63 edges of the minimum spanning tree in black, which join all 64 dots without a "
       "cycle.")


def xy(v):
    return (v % N, -(v // N))


def draw(c, edges, colored):
    for _, a, b in EDGES:
        c.segment(xy(a), xy(b), color="light", width=style.CTRL)
    for _, a, b in edges:
        c.segment(xy(a), xy(b), color=COLOR[a] if colored else "ink", width=1.6)
    for v in range(N * N):
        c.point(xy(v), color=COLOR.get(v, "muted") if colored else "ink", r=1.9)


@figure("d12-dsu-kruskal", size=(FULL, 2.5), panels=2, alt=ALT)
def kruskal(left, right):
    draw(left, TREE[:40], True)
    draw(right, TREE, False)
