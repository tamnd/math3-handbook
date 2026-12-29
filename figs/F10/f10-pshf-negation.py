"""F10, Chapter 1, fig:pshf-negation. A subgraph of a triangle, its negation and its double negation.

The triangle has the vertices 0, 1, 2 and the edges 0 → 1, 1 → 2 and 2 → 0. A has the vertices 0 and 1 and no edge.
¬A is the largest subgraph that meets A in nothing: the vertex 2, and no edge, since each edge has an end in A.
¬¬A is the largest subgraph that meets ¬A in nothing: the vertices 0 and 1 with the edge 0 → 1 between them. So the
double negation adds the edge. The program computes ¬ by the rule of the chapter, checks it against the definition
as the largest disjoint subgraph, and counts the subgraphs B with ¬¬B = B: eight, one for each set of vertices.
"""

from mhb.figlib import FULL, figure

from _pshf import Graph, draw_graph

T = Graph(3, [(0, 1), (1, 2), (2, 0)])
SUBS = T.subgraphs()
A = (frozenset({0, 1}), frozenset())


def largest_disjoint(B):
    cands = [C for C in SUBS if not (C[0] & B[0]) and not (C[1] & B[1])]
    best = max(cands, key=lambda C: len(C[0]) + len(C[1]))
    assert all(C[0] <= best[0] and C[1] <= best[1] for C in cands)
    return best


for B in SUBS:
    assert T.neg(*B) == largest_disjoint(B)
NA = T.neg(*A)
NNA = T.neg(*NA)
assert NA == (frozenset({2}), frozenset())
assert NNA == (frozenset({0, 1}), frozenset({0}))
regular = [B for B in SUBS if T.neg(*T.neg(*B)) == B]
assert len(SUBS) == 18 and len(regular) == 8

ALT = ("Three triangles side by side. In each the marked vertices and edges form a subgraph. Left, A: vertices 0 "
       "and 1. Middle, not A: vertex 2. Right, not not A: vertices 0 and 1 and the edge from 0 to 1.")


def panel(c, B, caption):
    pos = [(0.0, 0.0), (1.2, 0.0), (0.6, 0.95)]
    draw_graph(c, pos, T.edges, labels=["0", "1", "2"], lpos=["below", "below", "above"],
               vcolor=["accent" if v in B[0] else "muted" for v in range(3)],
               ecolor=["accent" if e in B[1] else "muted" for e in range(3)],
               dash=["solid" if e in B[1] else "dashed" for e in range(3)])
    c.caption = caption


@figure("f10-pshf-negation", size=(FULL, 1.6), panels=3, alt=ALT)
def negation(a, b, c):
    panel(a, A, "$A$")
    panel(b, NA, r"$\neg A$")
    panel(c, NNA, r"$\neg\neg A$")
