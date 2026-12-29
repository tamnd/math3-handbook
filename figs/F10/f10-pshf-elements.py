"""F10, Chapter 1, fig:pshf-elements. A graph over a graph with two loops is a graph with two kinds of edges.

(a) The graph B has one vertex * and two loops, p (solid) and q (dashed). (b) Its category of elements el(B) has the
object (V, *) and the objects (E, p) and (E, q), with the arrows s and t from (V, *) to each of the two. A presheaf on
el(B) gives a set of vertices and two sets of edges, each with a source and a target. (c) A graph X with a map to B:
the map sends each edge to p or to q, so X is a graph whose edges have two kinds. The program builds el(B) from B,
checks that it has 3 objects and 4 arrows besides the identities, and checks that the map X → B is a map of graphs.
"""

from mhb.figlib import FULL, figure

from _pshf import draw_graph

B_EDGES = {"p": ("*", "*"), "q": ("*", "*")}
objs = [("V", "*")] + [("E", e) for e in B_EDGES]
arrows = [(a, ("V", B_EDGES[e][0] if a == "s" else B_EDGES[e][1]), ("E", e)) for e in B_EDGES for a in "st"]
assert len(objs) == 3 and len(arrows) == 4

X_EDGES = [(0, 1), (1, 2), (2, 0), (0, 2), (1, 1)]
X_KIND = ["p", "p", "q", "p", "q"]
# a map of graphs X → B sends every vertex to * and keeps sources and targets: always true, since B has one vertex
assert all(B_EDGES[k] == ("*", "*") for k in X_KIND)
assert X_KIND.count("p") == 3 and X_KIND.count("q") == 2

ALT = ("Three panels. Left: one dot with two loops, p solid and q dashed. Middle: a dot (V, star) with two arrows s "
       "and t to a dot (E, p) and two arrows s and t to a dot (E, q). Right: a graph with three vertices and five "
       "edges, three solid and two dashed, one of them a dashed loop.")


@figure("f10-pshf-elements", size=(FULL, 1.8), panels=3, alt=ALT, share=False)
def elements(a, b, c):
    draw_graph(a, [(0.0, 0.0)], [(0, 0), (0, 0)], labels=["*"], elabels=["p", "q"], loops=[165, 15],
               dash=["solid", "dashed"], lpos=["below"], lr=0.22)
    a.view(-1.1, 1.1, -0.8, 0.9)
    a.caption = "the graph $B$"
    pos = [(0.0, 0.0), (1.3, 0.85), (1.3, -0.85)]
    draw_graph(b, pos, [(0, 1), (0, 1), (0, 2), (0, 2)], labels=[r"(V, *)", r"(E, p)", r"(E, q)"],
               elabels=["s", "t", "s", "t"], bends=[0.18, -0.18, 0.18, -0.18], lpos=["left", "right", "right"])
    b.caption = r"$\operatorname{el}(B)$"
    xp = [(0.0, 0.0), (1.2, 0.0), (0.6, 0.95)]
    draw_graph(c, xp, X_EDGES, labels=["0", "1", "2"], lpos=["below", "below", "above"],
               bends=[0.0, 0.0, 0.15, 0.15, 0.0], loops=[None, None, None, None, 10],
               dash=["solid" if k == "p" else "dashed" for k in X_KIND],
               ecolor=["accent" if k == "p" else "ink" for k in X_KIND])
    c.caption = "a graph over $B$"
