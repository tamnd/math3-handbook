"""D13, Chapter 10, fig:mdm-k5. K_5 and K_{3,3}, each with a shortest cycle (thick) and the edges at one vertex
(dashed). Checked: the thick sets are cycles of lengths 3 and 4, and these are the shortest lengths; the dashed sets
are all the edges at one vertex; the ranks of the duals are 6 and 4, and the counts 2 * 10 = 20 < 21 = 7 * 3 and
2 * 9 = 18 < 20 = 5 * 4 of the proof of thm:mdm-planar hold."""

import math
from itertools import combinations

from mhb.figlib import figure

K5V = {i: (math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i))) for i in range(5)}
K5E = list(combinations(range(5), 2))
K33V = {"a1": (0.0, 1.3), "a2": (1.0, 1.3), "a3": (2.0, 1.3), "b1": (0.0, 0.0), "b2": (1.0, 0.0), "b3": (2.0, 0.0)}
K33E = [(a, b) for a in ("a1", "a2", "a3") for b in ("b1", "b2", "b3")]

TRI = {(0, 1), (1, 2), (0, 2)}
STAR5 = {e for e in K5E if 3 in e}
SQ = {("a1", "b1"), ("a2", "b1"), ("a2", "b2"), ("a1", "b2")}
STAR33 = {e for e in K33E if "a3" in e}


def rank(edges):
    parent = {}

    def find(v):
        while parent.get(v, v) != v:
            v = parent[v]
        return v
    r = 0
    for x, y in edges:
        a, b = find(x), find(y)
        if a != b:
            parent[a] = b
            r += 1
    return r


def is_cycle(edges):
    deg = {}
    for x, y in edges:
        deg[x] = deg.get(x, 0) + 1
        deg[y] = deg.get(y, 0) + 1
    return all(d == 2 for d in deg.values()) and rank(edges) == len(edges) - 1


def girth(es):
    for k in range(3, len(es) + 1):
        if any(is_cycle(s) for s in combinations(es, k)):
            return k


assert is_cycle(TRI) and is_cycle(SQ) and girth(K5E) == 3 and girth(K33E) == 4
assert len(STAR5) == 4 and len(STAR33) == 3 and not (TRI & STAR5) and not (SQ & STAR33)
assert len(K5E) - rank(K5E) == 6 and len(K33E) - rank(K33E) == 4
assert 2 * len(K5E) < 7 * 3 and 2 * len(K33E) < 5 * 4

ALT = ("Two graphs. Left: K5 with its five vertices on a circle. The triangle on three neighbouring vertices is "
       "thick, and the four edges at the lowest right vertex are dashed. Right: K3,3 with three vertices on top and "
       "three at the bottom. The cycle through the two left top and the two left bottom vertices is thick, and the "
       "three edges at the right top vertex are dashed.")


@figure("d13-mdm-k5", size=(4.0, 1.75), panels=2, aspect="equal", alt=ALT)
def k5(left, right):
    for c, V, es, thick, dash in ((left, K5V, K5E, TRI, STAR5), (right, K33V, K33E, SQ, STAR33)):
        for e in es:
            p, q = V[e[0]], V[e[1]]
            if e in thick:
                c.segment(p, q, color="accent", width=1.8)
            elif e in dash:
                c.segment(p, q, color="ink", width=1.1, dash="dashed")
            else:
                c.segment(p, q, color="light", width=0.7)
        for p in V.values():
            c.point(p, r=2.0)
    left.caption = r"$K_5$"
    right.caption = r"$K_{3,3}$"
