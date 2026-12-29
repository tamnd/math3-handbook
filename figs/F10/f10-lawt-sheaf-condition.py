"""F10, Chapter 8, fig:lawt-sheaf-condition. The sheaf condition for the operator not not on graphs.

The graph X has the vertices a, b, c and the edges e: a -> b, f: b -> c and g: c -> a. The subgraph A has all three
vertices and only the edge e. The sheaf F is the complete graph on the vertices 0, 1, with one edge x -> y for each
pair (x, y). The map phi: A -> F sends a and c to 0, b to 1 and e to the edge 0 -> 1. The program computes the
closure of A for not not (the operator found by the search of Section 8.3) and checks that it is X. It checks that F
is a sheaf: the sieves that not not sends to the top are the maximal ones and {s, t} on E, and for the sieve {s, t}
a matching family is a pair of vertices, which has exactly one amalgamation, the edge between them. Last, it lists
the maps of graphs X -> F and checks that exactly one of them extends phi.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _lawt import EDGES, closure, compose, graph_neg, graph_operators
from _pshf import draw_graph

NOTNOT = compose(graph_neg(), graph_neg())
assert NOTNOT in graph_operators()

XV = ["a", "b", "c"]
XE = [(0, 1), (1, 2), (2, 0)]
ENAME = ["e", "f", "g"]
A = (frozenset({0, 1, 2}), frozenset({0}))
assert closure(XE, 3, *A, NOTNOT) == (frozenset({0, 1, 2}), frozenset({0, 1, 2}))

FV = [0, 1]
FE = [(x, y) for x in FV for y in FV]
COVER_E = {e for e in EDGES if NOTNOT[1][e] == "1"}
COVER_V = {v for v in (0, 1) if NOTNOT[0][v] == 1}
assert COVER_E == {"1", "st"} and COVER_V == {1}
assert sorted(FE) == sorted(set(FE)) and set(FE) == set(product(FV, FV))   # one edge for each matching family

PHI_V = {0: 0, 1: 1, 2: 0}
PHI_E = {0: FE.index((0, 1))}


def maps_to_f():
    out = []
    for fv in product(FV, repeat=3):
        for fe in product(range(len(FE)), repeat=len(XE)):
            if all(FE[fe[i]] == (fv[s], fv[t]) for i, (s, t) in enumerate(XE)):
                out.append((fv, fe))
    return out


EXT = [m for m in maps_to_f() if all(m[0][v] == PHI_V[v] for v in PHI_V) and all(m[1][i] == k
                                                                                  for i, k in PHI_E.items())]
assert len(EXT) == 1
PSI_V, PSI_E = EXT[0]

ALT = ("Left: a graph X with three vertices a, b, c in a triangle. The edge e from a to b is solid and forms the part "
       "A; the edges f from b to c and g from c to a are dashed. Right: the complete graph F on two vertices 0 and 1, "
       "with a loop at each vertex and an edge each way between them. A wide arrow psi goes from X to F. The "
       "vertices a and c have the colour of 0, and b the colour of 1.")

POSX = [(0.0, 0.0), (1.2, 0.0), (0.6, 1.0)]
POSF = [(3.4, 0.5), (4.6, 0.5)]
COL = ["series1", "series2"]


@figure("f10-lawt-sheaf-condition", size=(FULL * 0.9, 1.7), alt=ALT)
def sheaf_condition(c):
    c.view(-0.6, 5.3, -0.5, 1.4)
    draw_graph(c, POSX, XE, vcolor=[COL[PSI_V[v]] for v in range(3)],
               ecolor=["ink" if i in A[1] else "muted" for i in range(3)],
               dash=["solid" if i in A[1] else "dashed" for i in range(3)],
               labels=XV, lpos=["below left", "below right", "above"], elabels=ENAME)
    draw_graph(c, POSF, FE, vcolor=COL, bends=[0.0, 0.25, 0.25, 0.0], loops=[90, None, None, 90],
               labels=["0", "1"], lpos=["left", "right"])
    c.arrow((1.85, 0.5), (2.95, 0.5), label="\\psi", pos="above", at=0.5)
    c.label((0.6, -0.3), "X \\supseteq A", pos="below", size="footnotesize")
    c.label((4.0, -0.05), "F", pos="below", size="footnotesize")
