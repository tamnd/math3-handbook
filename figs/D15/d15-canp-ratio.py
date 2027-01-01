"""D15, Chapter 11, fig:canp-ratio. The graph H_2 and the ratio q = m_{n-1}/m_n for three families of graphs.

The program builds H_k as in prop:canp-exponential-ratio (the vertex u, k hexagons with the marked vertices a_i and
b_i at the distance 3, the edges u a_1, b_i a_{i+1} and b_k v, and the vertex v). It counts the perfect and the
near-perfect matchings by a recursion over the vertices in order, in which each vertex is matched to a later
neighbour or left as one of at most two holes. It checks, for k = 1, ..., 8, that H_k has 6k + 2 vertices and
7k + 1 edges, one perfect matching and 2^k near-perfect matchings with the holes u and v, and that the numbers of
all near-perfect matchings are 10, 35, 92, 213, 462, 967, 1984, 4025, as the Go package finds. It checks q = n for
K_{n,n} and q = n^2/2 for C_{2n} for n = 2, ..., 7 with the same recursion. It checks that H_2 has the perfect
matching drawn on the left. The right panel plots log_10 q against n, with n = 3k + 1 for H_k.
"""

import math
from fractions import Fraction
from functools import lru_cache

from mhb.figlib import FULL, figure, style


def hexagons(k):
    n = 6 * k + 2
    es = [(0, 1)]
    for i in range(k):
        base = 1 + 6 * i
        ring = [base + j for j in range(6)]
        es += [(ring[j], ring[(j + 1) % 6]) for j in range(6)]
        b = base + 3
        es.append((b, base + 6 if i < k - 1 else n - 1))
    return n, es


def counts(n, es):
    """The numbers of perfect matchings and of near-perfect matchings, and of those with the holes 0 and n - 1."""
    adj = [set() for _ in range(n)]
    for u, v in es:
        adj[u].add(v)
        adj[v].add(u)

    @lru_cache(maxsize=None)
    def go(i, used, holes, ends):
        if i == n:
            return {(holes, ends): 1}
        if used >> i & 1:
            return go(i + 1, used, holes, ends)
        out = {}

        def add(d):
            for key, val in d.items():
                out[key] = out.get(key, 0) + val

        for w in adj[i]:
            if w > i and not used >> w & 1:
                add(go(i + 1, used | 1 << i | 1 << w, holes, ends))
        if holes < 2:
            add(go(i + 1, used | 1 << i, holes + 1, ends + (i in (0, n - 1))))
        return out

    res = go(0, 0, 0, 0)
    perfect = res.get((0, 0), 0)
    near = sum(v for (h, _), v in res.items() if h == 2)
    uv = res.get((2, 2), 0)
    return perfect, near, uv


NEAR_H = [10, 35, 92, 213, 462, 967, 1984, 4025]
Q_H = []
for k in range(1, 9):
    n, es = hexagons(k)
    assert n == 6 * k + 2 and len(es) == 7 * k + 1 and len(set(es)) == len(es)
    p, near, uv = counts(n, es)
    assert p == 1 and uv == 2 ** k and near == NEAR_H[k - 1]
    Q_H.append((3 * k + 1, near))


def knn(n):
    return 2 * n, [(i, n + j) for i in range(n) for j in range(n)]


def cycle(n):
    return 2 * n, [(i, (i + 1) % (2 * n)) for i in range(2 * n)]


for n in range(2, 8):
    p, near, _ = counts(*knn(n))
    assert Fraction(near, p) == n
    p, near, _ = counts(*cycle(n))
    assert p == 2 and near == n * n and Fraction(near, p) == Fraction(n * n, 2)

# The unique perfect matching of H_2: u a_1, the two pairs of each hexagon beside b_i, b_1 a_2 and b_2 v.
N2, E2 = hexagons(2)
PM = {(0, 1), (2, 3), (5, 6), (4, 7), (8, 9), (11, 12), (10, 13)}
assert len(PM) == 7 and all(x in E2 for x in PM)
assert sorted(v for x in PM for v in x) == list(range(N2))


def hpos(v):
    if v == 0:
        return (0.0, 0.0)
    if v == N2 - 1:
        return (4.4, 0.0)
    i, j = divmod(v - 1, 6)
    cx = 1.2 + 2.0 * i
    a = math.pi - math.pi / 3 * j
    return (cx + 0.6 * math.cos(a), 0.6 * math.sin(a))


def lg(x):
    return math.log10(x)


XS = 6.2
SX, SY = 0.16, 0.55


def pp(n, q):
    return (XS + SX * n, SY * lg(q))


ALT = ("Left: the graph H_2. A vertex u at the left, two hexagons in a row, and a vertex v at the right. The edge "
       "from u goes to the leftmost vertex of the first hexagon, one edge joins the rightmost vertex of the first "
       "hexagon to the leftmost vertex of the second, and one edge joins the rightmost vertex of the second hexagon "
       "to v. Seven edges are thick and coloured: these three edges, and in each hexagon the top side and the "
       "bottom side. Right: axes with n from 0 to 25 across and q upward on a logarithmic scale, with the marks 1, "
       "10, 100, 1000 and 10000. A dashed line shows n squared. Three families of points lie under it or cross "
       "it: the points of K_{n,n}, with q = n, lowest; the points of the cycles C_{2n}, with q = n squared over 2, "
       "just below the dashed line; and the points of H_k at n = 4, 7, ..., 25, with q from 10 to 4025, which "
       "cross the dashed line between n = 10 and n = 13 and end far above it.")


@figure("d15-canp-ratio", size=(0.95 * FULL, 2.6), alt=ALT)
def draw(c):
    for u, v in E2:
        inm = (min(u, v), max(u, v)) in PM or (u, v) in PM
        c.segment(hpos(u), hpos(v), color="series3" if inm else "muted",
                  width=style.CURVE * 1.6 if inm else style.CTRL)
    for v in range(N2):
        c.point(hpos(v), r=1.8)
    c.label(hpos(0), "u", pos="left", size="footnotesize", gap=4.0)
    c.label(hpos(N2 - 1), "v", pos="right", size="footnotesize", gap=4.0)
    # Right panel: log_10 q against n.
    c.path([(XS, 0.0), (XS + SX * 26.5, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(XS, 0.0), (XS, SY * 4.3)], color="ink", width=style.AXIS, arrow="->")
    for n in (0, 5, 10, 15, 20, 25):
        c.tick((XS + SX * n, 0.0), (0, 1))
        c.label((XS + SX * n, 0.0), str(n), pos="below", size="scriptsize", gap=2.6)
    for y in (1, 2, 3, 4):
        c.tick((XS, SY * y), (1, 0))
        c.label((XS, SY * y), f"10^{y}", pos="left", size="scriptsize", gap=2.6)
    c.label((XS, 0.0), "1", pos="left", size="scriptsize", gap=2.6)
    c.label((XS + SX * 26.5, 0.0), "n", pos="right", size="footnotesize", gap=2.5)
    c.label((XS, SY * 4.3), "q", pos="above", size="footnotesize", gap=2.0)
    c.curve([pp(n / 4, (n / 4) ** 2) for n in range(8, 105)], color="ink", width=style.CTRL, dash="dashed")
    c.label(pp(26, 676), "n^2", pos="right", size="scriptsize", gap=3.0)
    for n in range(2, 26):
        c.point(pp(n, n), r=1.4, color="series1")
        c.point(pp(n, n * n / 2), r=1.4, color="series2")
    for n, q in Q_H:
        c.point(pp(n, q), r=1.9, color="series3")
    c.label(pp(25, 25), r"K_{n,n}", pos="right", size="scriptsize", gap=4.0, color="series1")
    c.label(pp(25, 312.5), r"C_{2n}", pos="below right", size="scriptsize", gap=4.0, color="series2")
    c.label(pp(25, 4025), r"H_k", pos="right", size="scriptsize", gap=4.0, color="series3")
