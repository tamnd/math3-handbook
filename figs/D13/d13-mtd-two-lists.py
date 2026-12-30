"""D13, Chapter 8, fig:mtd-two-lists. The five vectors a = (1,0,0), b = (0,1,0), c = (1,1,0), d = (0,0,1),
e = (1,1,1) of Q^3 and the graph with the edges a = 12, b = 13, c = 23, d = 24, e = 34. Checked: for each of the
32 sets of names, the vectors are linearly independent over Q exactly when the edges form a forest; the dependent
sets of three are abc and cde; there are 24 independent sets."""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import figure

VEC = {"a": (1, 0, 0), "b": (0, 1, 0), "c": (1, 1, 0), "d": (0, 0, 1), "e": (1, 1, 1)}
EDGE = {"a": (1, 2), "b": (1, 3), "c": (2, 3), "d": (2, 4), "e": (3, 4)}


def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    for col in range(3):
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                t = m[i][col] / m[rk][col]
                m[i] = [x - t * y for x, y in zip(m[i], m[rk])]
        rk += 1
    return rk


def forest(edges):
    parent = {v: v for v in range(1, 5)}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return True


INDEP = [S for k in range(6) for S in combinations("abcde", k) if rank([VEC[x] for x in S]) == len(S)]
for k in range(6):
    for S in combinations("abcde", k):
        assert (rank([VEC[x] for x in S]) == k) == forest([EDGE[x] for x in S])
assert len(INDEP) == 24
assert [S for S in combinations("abcde", 3) if S not in INDEP] == [("a", "b", "c"), ("c", "d", "e")]


def proj(v):
    x, y, z = v
    return (1.5 * (y - 0.5 * x), 1.5 * (z - 0.4 * x))


VPOS = {1: (0, 0.75), 2: (1.5, 1.5), 3: (1.5, 0), 4: (3, 0.75)}
EPOS = {"a": "above left", "b": "below left", "c": "left", "d": "above right", "e": "below right"}

ALT = ("Two panels. Left: five arrows from a common origin, drawn in perspective. The arrow a "
       "points down and to the left, b to the right, c down and to the right, d straight up, and e up and to the "
       "right. Thin dotted lines complete the parallelogram of a and b at c, and join c to e, parallel to d. Right: "
       "a graph with four vertices, 1 at the left, 2 at the top, 3 at the bottom and 4 at the right. The edges are "
       "a from 1 to 2, b from 1 to 3, c from 2 to 3 (vertical, in the middle), d from 2 to 4 and e from 3 to 4.")


@figure("d13-mtd-two-lists", size=(4.6, 2.0), panels=2, aspect="equal", alt=ALT)
def two_lists(left, right):
    o = (0, 0)
    left.segment(proj(VEC["a"]), proj(VEC["c"]), color="muted", width=0.5, dash="dotted")
    left.segment(proj(VEC["b"]), proj(VEC["c"]), color="muted", width=0.5, dash="dotted")
    left.segment(proj(VEC["c"]), proj(VEC["e"]), color="muted", width=0.5, dash="dotted")
    pos = {"a": "below left", "b": "right", "c": "below right", "d": "above", "e": "above right"}
    for x, v in VEC.items():
        left.arrow(o, proj(v), color="accent", width=1.0)
        left.label(proj(v), x, pos=pos[x], gap=3.0)
    for x, (u, v) in EDGE.items():
        p, q = VPOS[u], VPOS[v]
        right.segment(p, q, color="accent", width=1.2)
        right.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), x, pos=EPOS[x], gap=2.5)
    vpos = {1: "left", 2: "above", 3: "below", 4: "right"}
    for v, p in VPOS.items():
        right.point(p, label=str(v), pos=vpos[v], r=2.0)
    left.caption = "five vectors"
    right.caption = "five edges"
