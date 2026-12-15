"""A3, Chapter 11, fig:pres-schreier-graph. The Schreier graph of a subgroup of index 3 in F_2.

F_2 acts on the points 1, 2, 3 on the right, with a = (1 2) and b = (2 3), and H is the stabilizer of 1. The Schreier
graph has an edge i -> i.x for each point i and each letter x in {a, b}: six edges. The spanning tree uses a: 1 -> 2
and b: 2 -> 3, with the tree words 1, a, ab. The program computes the element t_i x t_j^-1 for each of the four edges
off the tree, checks that it fixes the point 1, and checks that there are n(k - 1) + 1 = 4 of them.
"""

import math

from mhb.figlib import figure

ACT = {"a": {1: 2, 2: 1, 3: 3}, "b": {1: 1, 2: 3, 3: 2}}
INV = {"a": "A", "b": "B", "A": "a", "B": "b"}
TREE = {("a", 1), ("b", 2)}
TW = {1: "", 2: "a", 3: "ab"}


def act(i, w):
    for x in w:
        if x in ACT:
            i = ACT[x][i]
        else:
            i = next(j for j in ACT[x.lower()] if ACT[x.lower()][j] == i)
    return i


for i, w in TW.items():
    assert act(1, w) == i


def inverse(w):
    return "".join(INV[x] for x in reversed(w))


def reduce(w):
    s = []
    for x in w:
        if s and s[-1] == INV[x]:
            s.pop()
        else:
            s.append(x)
    return "".join(s)


GENS = {}
for x in "ab":
    for i in (1, 2, 3):
        if (x, i) in TREE:
            continue
        j = ACT[x][i]
        g = reduce(TW[i] + x + inverse(TW[j]))
        assert act(1, g) == 1
        GENS[(x, i)] = g
assert sorted(GENS.values()) == sorted(["aa", "b", "abaBA", "abbA"])
assert len(GENS) == 3 * (2 - 1) + 1

ALT = ("Three vertices in a row, labelled H, Ha and Hab. Solid tree edges: a from H to Ha and b from Ha to Hab. Dashed "
       "edges off the tree: a from Ha back to H, b from Hab back to Ha, a loop b at H and a loop a at Hab. Each dashed "
       "edge carries its free generator of H: a squared, a b squared a inverse, b, and a b a b inverse a inverse.")

X = {1: 0.0, 2: 2.0, 3: 4.0}


def arc(p, q, bend):
    pts = []
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + bend
    for k in range(21):
        t = k / 20
        x = (1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mx + t * t * q[0]
        y = (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * my + t * t * q[1]
        pts.append((x, y))
    return pts


def trim(pts, d=0.14):
    def cut(seq):
        p0 = seq[0]
        for k, p in enumerate(seq):
            if math.hypot(p[0] - p0[0], p[1] - p0[1]) >= d:
                return seq[k:]
        return seq
    out = cut(pts)
    return list(reversed(cut(list(reversed(out)))))


def tex(w):
    out, k = "", 0
    while k < len(w):
        x = w[k]
        n = 1
        while k + n < len(w) and w[k + n] == x:
            n += 1
        b = x.lower()
        e = n if x.islower() else -n
        out += b if e == 1 else (b + "^{%d}" % e)
        k += n
    return out


@figure("a3-pres-schreier-graph", size=(3.6, 2.2), alt=ALT)
def schreier(c):
    p = {i: (X[i], 0.0) for i in X}
    c.path(trim(arc(p[1], p[2], 0.55)), color="series1", width=1.3, arrow="->", smooth=True)
    c.path(trim(arc(p[2], p[1], -0.55)), color="series1", width=0.8, dash="dashed", arrow="->", smooth=True)
    c.path(trim(arc(p[2], p[3], 0.55)), color="series2", width=1.3, arrow="->", smooth=True)
    c.path(trim(arc(p[3], p[2], -0.55)), color="series2", width=0.8, dash="dashed", arrow="->", smooth=True)
    c.circle((X[1] - 0.32, 0), 0.3, color="series2", width=0.8, dash="dashed")
    c.circle((X[3] + 0.32, 0), 0.3, color="series1", width=0.8, dash="dashed")
    for i, name in ((1, "H"), (2, "Ha"), (3, "Hab")):
        c.point(p[i], r=2.0)
        c.label((X[i], 0.0), name, pos=90, size="footnotesize", gap=13)
    c.label((1, 0.3), "a", pos="above", size="footnotesize", color="series1")
    c.label((3, 0.3), "b", pos="above", size="footnotesize", color="series2")
    c.label((1, -0.3), tex(GENS[("a", 2)]), pos="below", size="footnotesize", color="series1")
    c.label((3, -0.3), tex(GENS[("b", 3)]), pos="below", size="footnotesize", color="series2")
    c.label((X[1] - 0.62, 0), tex(GENS[("b", 1)]), pos="left", size="footnotesize", color="series2")
    c.label((X[3] + 0.62, 0), tex(GENS[("a", 3)]), pos="right", size="footnotesize", color="series1")
