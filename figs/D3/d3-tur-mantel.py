"""D3, Chapter 8, fig:tur-mantel. The neighbourhoods of the two ends of an edge uv in a graph with no triangle.

The vertices u and v sit on top, joined by a thick edge. Below them, a1, a2, a3 are the other neighbours of u, b1 to
b4 the other neighbours of v, and c is neither. The method: the program checks that
the graph has no triangle and that N(u) and N(v) are disjoint, so deg u + deg v = 4 + 5 = 9 is at most n = 10.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import dot, edge, has_clique, nbrs  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

A, B = ["a1", "a2", "a3"], ["b1", "b2", "b3", "b4"]
ROW = A + B + ["c"]
POS = {"u": (1.0, 1.0), "v": (2.6, 1.0)} | {w: (0.45 * i, 0.0) for i, w in enumerate(ROW)}
EDGES = [("u", "v")] + [("u", a) for a in A] + [("v", b) for b in B]
EXTRA = []
V = list(POS)
assert not has_clique(V, EDGES + EXTRA, 3)
NB = nbrs(EDGES + EXTRA)
assert not NB["u"] & NB["v"] and len(NB["u"]) + len(NB["v"]) == 9 <= len(V) == 10

ALT = ("Two dots u and v on top, joined by a thick edge. A row of eight dots below: u is joined to the first three, "
       "drawn in one color, and v to the next four, drawn in a second color; the last dot is joined to neither. "
       "Braces under the row mark the two groups.")


@figure("d3-tur-mantel", size=(3.6, 1.75), alt=ALT)
def mantel(c):
    for p, q in EDGES[1:]:
        edge(c, POS[p], POS[q], color="series1" if p == "u" else "series2")
    edge(c, POS["u"], POS["v"], width=style.CURVE * 1.6)
    dot(c, POS["u"], 1, "u", pos="above")
    dot(c, POS["v"], 2, "v", pos="above")
    for w in A:
        dot(c, POS[w], 1)
    for w in B:
        dot(c, POS[w], 2)
    dot(c, POS["c"], hollow=True)
    c.brace((POS["a3"][0] + 0.1, -0.12), (POS["a1"][0] - 0.1, -0.12), r"N(u) \setminus \{v\}")
    c.brace((POS["b4"][0] + 0.1, -0.12), (POS["b1"][0] - 0.1, -0.12), r"N(v) \setminus \{u\}")
