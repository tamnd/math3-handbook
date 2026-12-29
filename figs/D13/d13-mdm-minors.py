"""D13, Chapter 10, fig:mdm-minors. K_4, the deletion K_4 minus the edge 14, and the contraction K_4 / 14.
Checked: the deletion has eight spanning trees and the circuits of the graph of Section 10.1; the contraction has
rank 2, the two parallel pairs {12, 24} and {13, 34}, six circuits and eight bases; no two drawn edges cross."""

from itertools import combinations

from mhb.figlib import figure

K4 = ["12", "13", "14", "23", "24", "34"]


def rank(edges, ends):
    parent = {}

    def find(v):
        while parent.get(v, v) != v:
            v = parent[v]
        return v
    r = 0
    for x in edges:
        a, b = find(ends[x][0]), find(ends[x][1])
        if a != b:
            parent[a] = b
            r += 1
    return r


def circuits(names, ends):
    out = []
    for k in range(1, len(names) + 1):
        for s in combinations(names, k):
            if rank(s, ends) == k - 1 and all(rank(t, ends) == k - 1 for t in combinations(s, k - 1)):
                out.append(set(s))
    return out


DEL = {x: (x[0], x[1]) for x in K4 if x != "14"}
CON = {x: tuple("w" if v in "14" else v for v in x) for x in K4 if x != "14"}
assert sum(rank(s, DEL) == 3 for s in combinations(DEL, 3)) == 8
assert sorted(map(sorted, circuits(list(DEL), DEL))) == sorted([["12", "13", "23"], ["23", "24", "34"], ["12", "13", "24", "34"]])
assert rank(list(CON), CON) == 2
cc = circuits(list(CON), CON)
assert len(cc) == 6 and {"12", "24"} in cc and {"13", "34"} in cc
assert sum(rank(s, CON) == 2 for s in combinations(CON, 2)) == 8

P = {"1": (0.0, 0.6), "2": (1.0, 1.2), "3": (1.0, 0.0), "4": (2.0, 0.6)}
Q = {"w": (0.0, 0.6), "2": (1.2, 1.2), "3": (1.2, 0.0)}


def bez(p, c, q, n=24):
    return [((1 - t) ** 2 * p[0] + 2 * (1 - t) * t * c[0] + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * (1 - t) * t * c[1] + t * t * q[1]) for t in (i / n for i in range(n + 1))]


ARC14 = bez(P["1"], (1.0, -1.4), P["4"])
ARC24 = bez(Q["w"], (0.35, 1.75), Q["2"])
ARC34 = bez(Q["w"], (0.35, -0.55), Q["3"])


def crosses(a, b, c, d):
    def o(p, q, r):
        v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return (v > 1e-9) - (v < -1e-9)
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


def pieces(pts):
    return list(zip(pts, pts[1:]))


LEFT = [[P[x[0]], P[x[1]]] for x in K4 if x != "14"] + [ARC14]
RIGHT = [[Q["w"], Q["2"]], [Q["w"], Q["3"]], [Q["2"], Q["3"]], ARC24, ARC34]
for group in (LEFT, RIGHT):
    for g, h in combinations(group, 2):
        assert not any(crosses(a, b, c, d) for a, b in pieces(g) for c, d in pieces(h))

ALT = ("Three graphs. Left: K4 with vertices 1 at the left, 2 at the top, 3 at the bottom and 4 at the right, and "
       "the edge 14 drawn thick as an arc below the others. Middle: the same graph without the edge 14. Right: the "
       "contraction, a triangle on the vertices w, 2 and 3 with two edges, 12 and 24, between w and 2, two edges, "
       "13 and 34, between w and 3, and one edge 23.")


@figure("d13-mdm-minors", size=(4.5, 1.75), panels=3, aspect="equal", alt=ALT)
def minors(left, mid, right):
    for c, full in ((left, True), (mid, False)):
        for x in K4:
            if x != "14":
                c.segment(P[x[0]], P[x[1]], color="ink", width=0.9)
        if full:
            c.path(ARC14, color="accent", width=1.8)
            c.label((1.0, -0.4), "14", pos="below", gap=2.0)
        pos = {"1": "left", "2": "above", "3": "below right", "4": "right"}
        for v, p in P.items():
            c.point(p, label=v, pos=pos[v], r=2.0)
    left.caption = r"$K_4$"
    mid.caption = r"$K_4 \setminus 14$"
    right.segment(Q["w"], Q["2"], color="ink", width=0.9)
    right.segment(Q["w"], Q["3"], color="ink", width=0.9)
    right.segment(Q["2"], Q["3"], color="ink", width=0.9)
    right.path(ARC24, color="ink", width=0.9)
    right.path(ARC34, color="ink", width=0.9)
    right.label((0.62, 0.9), "12", pos="below right", gap=1.5)
    right.label((0.62, 0.3), "13", pos="above right", gap=1.5)
    right.label((1.2, 0.6), "23", pos="right", gap=2.0)
    right.label(ARC24[12], "24", pos="above left", gap=1.5)
    right.label(ARC34[12], "34", pos="below left", gap=1.5)
    for v, p in Q.items():
        right.point(p, label=v, pos={"w": "left", "2": "above", "3": "below"}[v], r=2.0)
    right.caption = r"$K_4 / 14$"
