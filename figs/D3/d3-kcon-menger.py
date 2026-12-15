"""D3, Chapter 1, fig:kcon-menger. Three internally disjoint paths from s to t, and a set of three vertices that
separates s from t, in one graph.

The graph has the layers s; a1 to a4; x1, x2, x3; b1 to b4; t. The vertex s is joined to every a_i and t to every
b_j. The method: the program finds the least separating set by trying all sets (it has three vertices, x1, x2 and x3,
and no set of two vertices separates s from t), and checks that the three paths of the figure are internally
disjoint paths of the graph.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, key, local_kappa  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

S, T = "s", "t"
A, X, B = ["a1", "a2", "a3", "a4"], ["x1", "x2", "x3"], ["b1", "b2", "b3", "b4"]
EDGES = ([(S, a) for a in A] + [(b, T) for b in B] +
         [("a1", "x1"), ("a2", "x1"), ("a2", "x2"), ("a3", "x2"), ("a3", "x3"), ("a4", "x3")] +
         [("x1", "b1"), ("x1", "b2"), ("x2", "b2"), ("x2", "b3"), ("x3", "b3"), ("x3", "b4")])
ADJ = adjacency([S, T] + A + X + B, EDGES)
K, SEP = local_kappa(ADJ, S, T)
assert K == 3 and set(SEP) == set(X)
PATHS = [[S, "a1", "x1", "b1", T], [S, "a3", "x2", "b2", T], [S, "a4", "x3", "b4", T]]
E = {key(e) for e in EDGES}
assert all(key((p[i - 1], p[i])) in E for p in PATHS for i in range(1, len(p)))
INNER = [v for p in PATHS for v in p[1:-1]]
assert len(INNER) == len(set(INNER))
POS = {S: (0.0, 0.0), T: (4.0, 0.0)}
POS.update({a: (1.0, 0.9 - 0.6 * i) for i, a in enumerate(A)})
POS.update({x: (2.0, 0.6 - 0.6 * i) for i, x in enumerate(X)})
POS.update({b: (3.0, 0.9 - 0.6 * i) for i, b in enumerate(B)})
LAB = {v: (v if len(v) == 1 else f"{v[0]}_{v[1]}") for v in POS}

ALT = ("A graph drawn left to right: s, then a column of four dots a1 to a4, a column of three dots x1 to x3, a "
       "column of four dots b1 to b4, and t. Three paths from s to t are drawn thick in three colors, one through "
       "each of x1, x2 and x3. The dots x1, x2 and x3 are hollow and larger.")


@figure("d3-kcon-menger", size=(WIDE * 0.8, 1.6), alt=ALT)
def menger(c):
    on = {}
    for i, p in enumerate(PATHS):
        for j in range(1, len(p)):
            on[key((p[j - 1], p[j]))] = i
    for e in EDGES:
        if key(e) in on:
            edge(c, POS[e[0]], POS[e[1]], color=f"series{on[key(e)] + 1}", width=style.CURVE + 0.3)
        else:
            edge(c, POS[e[0]], POS[e[1]], color="muted", width=style.VECTOR)
    for v, p in POS.items():
        sep = v in X
        where = "left" if v == S else "right" if v == T else "above"
        c.point(p, LAB[v], pos=where, hollow=sep, r=3.0 if sep else 2.0, size="footnotesize")
