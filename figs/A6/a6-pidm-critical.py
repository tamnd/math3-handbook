"""A6, Chapter 4, fig:pidm-critical. The critical group of K_4.

The program builds the Laplacian of K_4, deletes the row and column of the vertex q = 4, and finds the Smith normal
form of the reduced Laplacian from the gcds of its minors: Delta_1 = 1, Delta_2 = 4, Delta_3 = det = 16, so the
form is diag(1, 4, 4) and the critical group is Z/4 + Z/4. It also counts the spanning trees of K_4 by brute force
over the sets of 3 edges, and finds 16 = 4^(4 - 2), the order of the group.
"""

from itertools import combinations
from math import cos, gcd, pi, sin

from mhb.figlib import FULL, figure

V = [1, 2, 3, 4]
E = list(combinations(V, 2))
L = [[3 if i == j else -1 for j in V] for i in V]
L4 = [row[:3] for row in L[:3]]
assert all(sum(row) == 0 for row in L)


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def delta(m, k):
    g = 0
    for rs in combinations(range(len(m)), k):
        for cs in combinations(range(len(m)), k):
            g = gcd(g, det([[m[r][c] for c in cs] for r in rs]))
    return g


D = [delta(L4, k) for k in (1, 2, 3)]
assert D == [1, 4, 16]
SNF = [D[0], D[1] // D[0], D[2] // D[1]]
assert SNF == [1, 4, 4]


def is_tree(es):
    parent = {v: v for v in V}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for a, b in es:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
    return True


assert sum(is_tree(es) for es in combinations(E, 3)) == 16 == SNF[1] * SNF[2]

ALT = ("Three panels. Left: the complete graph on the vertices 1, 2, 3, 4, drawn as a square with both diagonals; the "
       "vertex 4 is coloured and labelled q. Middle: the 3 by 3 matrix with 3 on the diagonal and -1 elsewhere, and "
       "under it diag(1, 4, 4). Right: a grid of 4 by 4 cells, one for each element of Z/4 plus Z/4.")

POS = {1: (0, 1), 2: (1, 1), 3: (1, 0), 4: (0, 0)}
S = 0.55


@figure("a6-pidm-critical", size=(FULL, 1.8), panels=3, ratios=(1.0, 1.1, 1.1), alt=ALT)
def critical(left, mid, right):
    for a, b in E:
        left.segment(POS[a], POS[b], color="muted", width=0.8)
    for v, p in POS.items():
        q = v == 4
        lab = "4 = q" if q else str(v)
        left.point(p, lab, pos="below left" if v == 4 else ("above" if p[1] else "below right"),
                   color="series2" if q else "ink", r=2.2)
    for i in range(3):
        for j in range(3):
            x, y = j * S, -(i + 1) * S
            if i == j:
                mid.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="series1")
            mid.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            mid.label((x + S / 2, y + S / 2), str(L4[i][j]), pos="center", size="footnotesize", gap=0)
    mid.label((1.5 * S, 0.05), "L_4", pos="above", size="footnotesize")
    mid.label((1.5 * S, -3 * S - 0.3), r"\operatorname{diag}(1, 4, 4)", pos="center", size="footnotesize", gap=0)
    T = 0.4
    for a in range(4):
        for b in range(4):
            x, y = b * T, -(a + 1) * T
            right.path([(x, y), (x + T, y), (x + T, y + T), (x, y + T)], closed=True, color="muted", width=0.4)
            right.point((x + T / 2, y + T / 2), r=1.4, color="series1")
    right.label((2 * T, 0.05), r"\mathbb{Z}/4 \oplus \mathbb{Z}/4", pos="above", size="footnotesize")
