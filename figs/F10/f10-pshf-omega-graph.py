"""F10, Chapter 1, fig:pshf-omega-graph. The object of truth values Ω of the category of graphs.

The vertices of Ω are the two sieves on V: the maximal sieve ⊤ = {1_V} and the empty sieve ⊥. The edges are the five
sieves on E. The source of an edge S is s*S = {g : sg ∈ S}, which is ⊤ when s ∈ S and ⊥ otherwise, and the target
is t*S in the same way. So the sieve of all arrows and {s, t} are loops at ⊤, the empty sieve is a loop at ⊥, {s}
goes from ⊤ to ⊥, and {t} goes from ⊥ to ⊤. The program computes the ends of each edge from this rule and counts
the global elements of Ω, the loops at ⊤ or ⊥ that can serve as the value of the one edge of a loop graph: three.
"""

from mhb.figlib import WIDE, figure

from _pshf import draw_graph, sieves_on_e

TOP, BOT = 0, 1
EDGES = sieves_on_e()
assert len(EDGES) == 5


def ends(S):
    return (TOP if "s" in S else BOT, TOP if "t" in S else BOT)


ENDS = {S: ends(S) for S in EDGES}
assert ENDS[frozenset("1st")] == (TOP, TOP) and ENDS[frozenset("st")] == (TOP, TOP)
assert ENDS[frozenset("s")] == (TOP, BOT) and ENDS[frozenset("t")] == (BOT, TOP)
assert ENDS[frozenset()] == (BOT, BOT)
# A global element of Ω is a map from the graph with one vertex and one loop: a vertex with a loop at it.
glob = [(v, S) for v in (TOP, BOT) for S in EDGES if ENDS[S] == (v, v)]
assert len(glob) == 3

ORDER = [frozenset("1st"), frozenset("st"), frozenset("s"), frozenset("t"), frozenset()]
TEX = [r"\text{all}", r"\{s, t\}", r"\{s\}", r"\{t\}", r"\varnothing"]

ALT = ("Two dots, top on the left and bottom on the right. Two loops at top, labelled all and s t; an arrow from "
       "top to bottom labelled s; an arrow from bottom to top labelled t; one loop at bottom labelled empty set.")


@figure("f10-pshf-omega-graph", size=(WIDE, 1.6), alt=ALT)
def omega_graph(c):
    edges = [ENDS[S] for S in ORDER]
    loops = [110, 250, None, None, 0]
    bends = [0.0, 0.0, 0.22, 0.22, 0.0]
    cols = ["accent", "accent", "ink", "ink", "ink"]
    draw_graph(c, [(0.0, 0.0), (2.6, 0.0)], edges, labels=[r"\top", r"\bot"], elabels=TEX, bends=bends,
               loops=loops, ecolor=cols, vcolor=["accent", "ink"], lpos=["left", "below"], lr=0.14)
