"""D4, Chapter 4, fig:gnp-sparse. The components of G(1000, 0.5/1000).

The method: the program draws one graph of G(1000, p) with p = 0.5/1000 by the geometric skips of alg:gnp-sample, from
a generator with the seed 2026, and finds its components with a union-find structure. Panel (a) draws the eight
largest components, each from a vertex of least eccentricity, with the children of a vertex below it. An edge that
closes a cycle would be dashed, and this sample has none. Panel (b) shows, for k = 1, ..., 8, the fraction of the
vertices that lie in components with k vertices as bars, and the limit k^(k-1) c^(k-1) e^(-ck) / k! from the count of
trees as dots. The program checks that every component has at most one cycle, that the largest has fewer than 2 ln n /
alpha vertices with alpha = c - 1 - ln c, that the bars lie within 0.03 of the dots, and the numbers of the ALT text.
"""

import math
import random
from collections import deque

from mhb.figlib import FULL, figure, style

N, C, KMAX = 1000, 0.5, 8
P = C / N


def sample(rng):
    edges, lq = [], math.log(1 - P)
    v, w = 1, -1
    while v < N:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < N:
            w -= v
            v += 1
        if v < N:
            edges.append((w, v))
    return edges


EDGES = sample(random.Random(2026))
ADJ = {v: [] for v in range(N)}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)


def component(s, seen):
    comp, todo = [s], [s]
    seen.add(s)
    while todo:
        u = todo.pop()
        for w in ADJ[u]:
            if w not in seen:
                seen.add(w)
                comp.append(w)
                todo.append(w)
    return comp


SEEN, COMPS = set(), []
for v in range(N):
    if v not in SEEN:
        COMPS.append(component(v, SEEN))
COMPS.sort(key=len, reverse=True)
SIZES = [len(c) for c in COMPS]
CYCLIC = [c for c in COMPS if sum(len(ADJ[v]) for v in c) // 2 >= len(c)]
for c in COMPS:
    assert sum(len(ADJ[v]) for v in c) // 2 <= len(c)
ALPHA = C - 1 - math.log(C)
assert SIZES[0] < 2 * math.log(N) / ALPHA

FRAC = [sum(s for s in SIZES if s == k) / N for k in range(1, KMAX + 1)]
LIMIT = [k ** (k - 1) * C ** (k - 1) * math.exp(-C * k) / math.factorial(k) for k in range(1, KMAX + 1)]
assert all(abs(f - q) < 0.03 for f, q in zip(FRAC, LIMIT))


def bfs(comp):
    def depths(r):
        d, q = {r: 0}, deque([r])
        while q:
            u = q.popleft()
            for w in ADJ[u]:
                if w not in d:
                    d[w] = d[u] + 1
                    q.append(w)
        return d
    root = min(sorted(comp), key=lambda r: max(depths(r).values()))
    parent, order, q = {root: None}, [root], deque([root])
    while q:
        u = q.popleft()
        for w in sorted(ADJ[u]):
            if w not in parent:
                parent[w] = u
                order.append(w)
                q.append(w)
    return root, parent, order


def layout(comp, x0):
    root, parent, order = bfs(comp)
    kids = {v: [w for w in order if parent.get(w) == v] for v in comp}
    depth = {root: 0}
    for v in order[1:]:
        depth[v] = depth[parent[v]] + 1
    pos, nxt = {}, [x0]

    def place(v):
        if not kids[v]:
            pos[v] = nxt[0]
            nxt[0] += 1
        else:
            for w in kids[v]:
                place(w)
            pos[v] = sum(pos[w] for w in kids[v]) / len(kids[v])
    place(root)
    xy = {v: (pos[v], -depth[v]) for v in comp}
    tree = {(min(v, parent[v]), max(v, parent[v])) for v in comp if parent[v] is not None}
    return xy, tree, nxt[0]


DRAW, X = [], 0
for comp in COMPS[:8]:
    xy, tree, X = layout(comp, X)
    DRAW.append((comp, xy, tree))
    X += 0.8

assert SIZES[:8] == [11, 7, 6, 5, 5, 5, 5, 5], SIZES[:8]
assert len(EDGES) == 249 and not CYCLIC, (len(EDGES), len(CYCLIC))

ALT = ("(a) Eight small graphs drawn as trees hanging from a top vertex. They have 11, 7, 6, 5, 5, 5, 5 and 5 "
       "vertices, and all of them are trees. (b) A bar chart of the fraction of the "
       "vertices in components with k vertices, for k from 1 to 8, with dots for the limit from the count of trees. "
       "The bars fall from about 0.6 at k = 1, and each dot sits close to the top of its bar.")


@figure("d4-gnp-sparse", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1.6, 1), alt=ALT)
def sparse(a, b):
    for comp, xy, tree in DRAW:
        for u in comp:
            for w in ADJ[u]:
                if u < w:
                    solid = (u, w) in tree
                    a.segment(xy[u], xy[w], color="series1" if solid else "series2",
                              dash="solid" if solid else "dashed", width=style.VECTOR)
        for v in comp:
            a.point(xy[v], r=1.6, color="ink")
    a.caption = r"the eight largest components"
    b.axes(0.4, KMAX + 0.6, 0, 0.65, xlabel="k", ylabel="", xticks=list(range(1, KMAX + 1)), yticks=[0.2, 0.4, 0.6])
    for k, f in enumerate(FRAC, start=1):
        if f > 0:
            b.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, f), (k - 0.35, f)], color="series1", edge="series1")
    for k, q in enumerate(LIMIT, start=1):
        b.point((k, q), r=1.8, color="ink")
    b.caption = r"fraction of vertices in components of size $k$"
