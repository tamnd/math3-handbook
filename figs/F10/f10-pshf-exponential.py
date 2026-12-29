"""F10, Chapter 1, fig:pshf-exponential. The exponential A^A for the graph A with one edge e: 0 → 1.

A vertex of A^A is a map of graphs y(V) × A → A. The graph y(V) × A has the two vertices of A and no edge, so the
vertices are the four functions {0, 1} → {0, 1}: the identity, the constants 0 and 1, and the swap. An edge of A^A is
a map of graphs y(E) × A → A. The graph y(E) × A = A × A has four vertices (i, j) and the one edge (e, e) from (0, 0)
to (1, 1). So an edge is a function f on {0, 1}^2 with f(0, 0) = 0 and f(1, 1) = 1, and there are four. Its source
is the function j ↦ f(0, j), and its target is j ↦ f(1, j). The program computes these from the definition and
checks that there are four edges, that exactly one of them is a loop, and that A has exactly one map of graphs to
itself, as the global elements of A^A predict.
"""

from itertools import product

from mhb.figlib import WIDE, figure

from _pshf import draw_graph

FUNS = {(0, 1): "1", (0, 0): "0", (1, 1): "1'", (1, 0): "w"}       # identity, constant 0, constant 1, swap
VERTS = list(product((0, 1), repeat=2))                           # a function j ↦ (g(0), g(1))
EDGES = []
for f01, f10 in product((0, 1), repeat=2):
    f = {(0, 0): 0, (1, 1): 1, (0, 1): f01, (1, 0): f10}
    src = (f[(0, 0)], f[(0, 1)])
    tgt = (f[(1, 0)], f[(1, 1)])
    EDGES.append((src, tgt))
assert len(VERTS) == 4 and len(EDGES) == 4
assert sorted(EDGES) == sorted([((0, 0), (0, 1)), ((0, 0), (1, 1)), ((0, 1), (0, 1)), ((0, 1), (1, 1))])
loops = [e for e in EDGES if e[0] == e[1]]
assert loops == [((0, 1), (0, 1))]
# maps of graphs A → A: vertex maps h with (h(0), h(1)) the ends of the image of e
self_maps = [h for h in product((0, 1), repeat=2) if h == (0, 1)]
assert len(self_maps) == len(loops) == 1
assert all(v not in {x for e in EDGES for x in e} for v in [(1, 0)])   # the swap is on no edge

POS = {(0, 0): (0.0, 0.0), (0, 1): (1.4, 0.0), (1, 1): (2.8, 0.0), (1, 0): (1.4, -0.4)}
TEX = {(0, 0): r"c_0", (0, 1): r"\mathrm{id}", (1, 1): r"c_1", (1, 0): r"w"}

ALT = ("Four dots: c0, id and c1 in a row and w below id. Arrows: c0 to id, id to c1, a curved arrow from c0 to c1 "
       "over the top, and a loop at id. The dot w has no edge.")


@figure("f10-pshf-exponential", size=(WIDE, 1.3), alt=ALT)
def exponential(c):
    order = [(0, 0), (0, 1), (1, 1), (1, 0)]
    idx = {v: i for i, v in enumerate(order)}
    edges = [(idx[s], idx[t]) for s, t in EDGES]
    bends = [0.32 if (s, t) == ((0, 0), (1, 1)) else 0.0 for s, t in EDGES]
    lp = ["below", "below", "below", "right"]
    draw_graph(c, [POS[v] for v in order], edges, labels=[TEX[v] for v in order], bends=bends,
               loops=[90 if s == t else None for s, t in EDGES], lpos=lp,
               vcolor=["accent", "accent", "accent", "muted"], ecolor=["accent"] * 4)
