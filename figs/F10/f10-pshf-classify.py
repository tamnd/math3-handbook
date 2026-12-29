"""F10, Chapter 1, fig:pshf-classify. A subgraph of a triangle and its classifying map to Ω.

The triangle has the vertices 0, 1, 2 and the edges a: 0 → 1, b: 1 → 2 and c: 2 → 0. The subgraph A has the vertices
0 and 1 and no edge. (a) shows A in the accent color, with the truth value of each element: a vertex of A gets ⊤,
the vertex 2 gets ⊥, and the edge a gets {s, t}, since both ends are in A but the edge is not. The edge b gets {s},
and c gets {t}. (b) shows the same map as a map of graphs to Ω: each edge of Ω carries the edges of the triangle
that go to it. The program computes χ_A from the rule χ_A(x) = {f : x·f ∈ A}, checks that it is a map of graphs, and
checks that A is the set of the elements with the value ⊤ or "all".
"""

from mhb.figlib import FULL, figure

from _pshf import Graph, draw_graph, sieves_on_e

T = Graph(3, [(0, 1), (1, 2), (2, 0)])
A_V, A_E = frozenset({0, 1}), frozenset()
assert T.is_subgraph(A_V, A_E)
vv, ev = T.classify(A_V, A_E)
assert ev == {0: frozenset("st"), 1: frozenset("s"), 2: frozenset("t")}
assert vv == {0: True, 1: True, 2: False}
# a map of graphs: the source of χ(e) is χ(source of e)
for i, (s, t) in enumerate(T.edges):
    assert ("s" in ev[i]) == vv[s] and ("t" in ev[i]) == vv[t]
    assert ev[i] in sieves_on_e()
assert {v for v in vv if vv[v]} == A_V and {i for i in ev if "1" in ev[i]} == set(A_E)

NAME = {frozenset("st"): r"\{s, t\}", frozenset("s"): r"\{s\}", frozenset("t"): r"\{t\}"}

ALT = ("Left: a triangle with vertices 0 and 1 marked and vertex 2 plain. Each element carries its truth value: top "
       "at 0 and 1, bottom at 2, s t on the edge a from 0 to 1, s on the edge b from 1 to 2, t on the edge c from 2 "
       "to 0. Right: the graph Omega with two vertices; the loop s t at top carries a, the arrow s from top to "
       "bottom carries b, the arrow t from bottom to top carries c. Two gray loops, all at top and the empty set at "
       "bottom, carry no edge.")


@figure("f10-pshf-classify", size=(FULL, 1.9), panels=2, alt=ALT, ratios=(1.0, 1.3))
def classify(a, b):
    pos = [(0.0, 0.0), (0.8, 1.2), (1.6, 0.0)]
    lab = [r"0 \mapsto \top", r"1 \mapsto \top", r"2 \mapsto \bot"]
    el = [f"a \\mapsto {NAME[ev[0]]}", f"b \\mapsto {NAME[ev[1]]}", f"c \\mapsto {NAME[ev[2]]}"]
    draw_graph(a, pos, T.edges, vcolor=["accent", "accent", "ink"], labels=lab, elabels=el,
               lpos=["below", "above", "below"])
    a.caption = r"the subgraph $A$ and the values of $\chi_A$"
    edges = [(0, 0), (0, 0), (0, 1), (1, 0), (1, 1)]
    tex = [r"\text{all}", r"\{s, t\}: a", r"\{s\}: b", r"\{t\}: c", r"\varnothing"]
    cols = ["muted", "accent", "accent", "accent", "muted"]
    draw_graph(b, [(0.0, 0.0), (2.0, 0.0)], edges, labels=[r"\top", r"\bot"], elabels=tex,
               bends=[0, 0, 0.25, 0.25, 0], loops=[94, 254, None, None, 0], ecolor=cols,
               vcolor=["accent", "accent"], lpos=["left", "below"], lr=0.14)
    b.caption = r"$\chi_A$ as a map to $\Omega$"
