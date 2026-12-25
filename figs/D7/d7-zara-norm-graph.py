"""D7, Chapter 3, fig:zara-norm-graph. The neighborhoods of three vertices of the norm graph for p = 3.

The method: the vertices are (x, y, a) with x, y in F_3 and a = 1, 2, and two different vertices are adjacent if
(x + x')^2 + (y + y')^2 = a a' modulo 3. The program builds the graph, checks 68 edges and the degrees 7 and 8, and finds
that (0, 0, 1), (1, 0, 1), (0, 1, 1) have (1, 1, 2) as their only common neighbor.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure
from zarakit import cell

V = [(x, y, a) for x, y, a in product(range(3), range(3), (1, 2))]
NB = {v: {w for w in V if w != v and ((v[0] + w[0]) ** 2 + (v[1] + w[1]) ** 2 - v[2] * w[2]) % 3 == 0} for v in V}
assert sum(len(s) for s in NB.values()) == 2 * 68 and {len(s) for s in NB.values()} == {7, 8}
assert max(len(NB[u] & NB[v] & NB[w]) for u, v, w in combinations(V, 3)) == 2
THREE = [(0, 0, 1), (1, 0, 1), (0, 1, 1)]
COMMON = NB[THREE[0]] & NB[THREE[1]] & NB[THREE[2]]
assert COMMON == {(1, 1, 2)}
SIZES = [len(NB[v]) for v in THREE]
assert SIZES == [8, 7, 7]

ALT = ("Three panels with the 18 vertices as two squares of nine places, a = 1 below and a = 2 above. A ring marks one "
       "vertex of the lower square in each panel: (0, 0), (1, 0) and (0, 1). Its 8, 7 and 7 neighbors are filled. In all "
       "panels the place (1, 1) of the upper square is filled, and a square is drawn around it.")


def at(v):
    return v[0], v[1] + (3.7 if v[2] == 2 else 0)


@figure("d7-zara-norm-graph", size=(FULL, 2.9), panels=3, aspect="equal", alt=ALT)
def norm_graph(a, b, c):
    names = ["(0, 1)", "(1, 1)", r"(\sqrt 2, 1)"]
    for d, v, name in zip((a, b, c), THREE, names):
        for s in (1, 2):
            d.polygon(cell(1, at((1, 1, s))[1], 3.0), color="light", width=0.7)
            d.label((-0.95, at((0, 1, s))[1]), f"a = {s}", pos="center", size="footnotesize", color="muted")
        for w in V:
            near = w in NB[v]
            d.point(at(w), r=2.6 if near else 1.7, hollow=not near, color="accent" if near else "muted")
        d.point(at(v), r=5.0, hollow=True, color="ink")
        d.point(at(v), r=1.7, color="ink")
        d.polygon(cell(*at((1, 1, 2)), 0.62), color="ink", width=1.0)
        d.caption = f"${name}$"
