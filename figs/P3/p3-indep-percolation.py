"""P3, Chapter 3, fig:indep-percolation. Bond percolation on a 60 x 60 grid below, at and above p = 1/2.

Each bond between neighbouring sites of a 60 x 60 grid is open with probability p, independently (Python's random
with seed 7 for each panel). The open bonds are drawn, those of the largest open cluster in the accent. For
p = 0.4 the clusters are small; for p = 0.6 one cluster crosses the box and holds most of the sites; p = 1/2 is the
critical value of Kesten's theorem. Each cluster is drawn as one closed walk over its bonds, to keep the file small.
The program checks that the largest cluster at p = 0.6 joins the left side to the right side and the one at
p = 0.4 does not.
"""

import random
from collections import Counter, defaultdict

from mhb.figlib import FULL, figure

L = 60
PS = (0.4, 0.5, 0.6)


def find(par, i):
    while par[i] != i:
        par[i] = par[par[i]]
        i = par[i]
    return i


def sample(p):
    rng = random.Random(7)
    hor = [[rng.random() < p for x in range(L - 1)] for y in range(L)]    # (x, y)-(x+1, y)
    ver = [[rng.random() < p for x in range(L)] for y in range(L - 1)]    # (x, y)-(x, y+1)
    par = list(range(L * L))
    for y in range(L):
        for x in range(L - 1):
            if hor[y][x]:
                par[find(par, y * L + x)] = find(par, y * L + x + 1)
    for y in range(L - 1):
        for x in range(L):
            if ver[y][x]:
                par[find(par, y * L + x)] = find(par, (y + 1) * L + x)
    roots = [find(par, i) for i in range(L * L)]
    big = Counter(roots).most_common(1)[0][0]
    return hor, ver, roots, big


DATA = {p: sample(p) for p in PS}
for p, crosses in ((0.6, True), (0.4, False)):
    _, _, roots, big = DATA[p]
    left = {roots[y * L] for y in range(L)}
    right = {roots[y * L + L - 1] for y in range(L)}
    assert (big in left and big in right) == crosses

ALT = ("Three square panels of a 60 by 60 grid with its open bonds. At p = 0.4 the bonds form many small clusters. "
       "At p = 0.5 some clusters are large and branched. At p = 0.6 one cluster in the accent spans the whole box.")


def walks(edges):
    """Closed walks that cover the bonds of each cluster: one walk per cluster, so that the picture needs few paths.

    A spanning tree of each cluster gives a T-join of its odd sites; doubling those bonds makes every degree even,
    and Hierholzer's method gives an Euler circuit. Collinear steps in one direction are merged into one segment."""
    adj = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    seen, out = set(), []
    for root in sorted(adj):
        if root in seen:
            continue
        seen.add(root)
        order, parent = [root], {root: None}
        for u in order:
            for v, i in adj[u]:
                if v not in seen:
                    seen.add(v)
                    parent[v] = (u, i)
                    order.append(v)
        odd = {u: len(adj[u]) % 2 for u in order}
        multi = [e for e in edges if e[0] in parent]
        for u in reversed(order[1:]):
            if odd[u]:
                w, _ = parent[u]
                multi.append((u, w))
                odd[w] ^= 1
        nb = defaultdict(list)
        for i, (u, v) in enumerate(multi):
            nb[u].append((v, i))
            nb[v].append((u, i))
        used, stack, circ = set(), [root], []
        while stack:
            u = stack[-1]
            while nb[u] and nb[u][-1][1] in used:
                nb[u].pop()
            if nb[u]:
                v, i = nb[u].pop()
                used.add(i)
                stack.append(v)
            else:
                circ.append(stack.pop())
        assert len(used) == len(multi)
        pts = [circ[0]]
        for q in circ[1:]:
            if len(pts) >= 2:
                (ax, ay), (bx, by) = pts[-2], pts[-1]
                d1, d2 = (bx - ax, by - ay), (q[0] - bx, q[1] - by)
                if d1[0] * d2[1] == d1[1] * d2[0] and d1[0] * d2[0] + d1[1] * d2[1] > 0:
                    pts[-1] = q
                    continue
            pts.append(q)
        out.append(pts)
    return out


def panel(c, p):
    hor, ver, roots, big = DATA[p]
    groups = {False: [], True: []}
    for y in range(L):
        for x in range(L - 1):
            if hor[y][x]:
                groups[roots[y * L + x] == big].append(((x, y), (x + 1, y)))
    for y in range(L - 1):
        for x in range(L):
            if ver[y][x]:
                groups[roots[y * L + x] == big].append(((x, y), (x, y + 1)))
    for on in (False, True):
        for pts in walks(groups[on]):
            c.path(pts, color="accent" if on else "muted", width=0.6 if on else 0.35)
    c.polygon([(0, 0), (L - 1, 0), (L - 1, L - 1), (0, L - 1)], color="ink", width=0.5)
    c.caption = f"$p = {p}$"


@figure("p3-indep-percolation", size=(FULL, 1.9), panels=3, alt=ALT)
def percolation(a, b, c):
    for ax, p in zip((a, b, c), PS):
        panel(ax, p)
