"""D1, Chapter 9, fig:subgraph-induced. A graph G, a subgraph H of G, and the subgraph of G induced by the same set.

G has the vertices 1 to 5. H and the induced subgraph G[S] both have the vertex set S = {1, 2, 3, 4}; the vertex 5
and its edges are drawn light. H keeps only three of the edges of G between vertices of S, while G[S] keeps all five.
The method: the program forms G[S] as the edges of G with both ends in S, checks that H is a subset of it, and
draws the edges of G[S] that H leaves out dashed.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

POS = {1: (0.0, 0.0), 2: (1.0, 0.0), 3: (1.0, 1.0), 4: (0.0, 1.0), 5: (0.5, 1.65)}
G = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3), (3, 5), (4, 5)]
S = {1, 2, 3, 4}
GS = [e for e in G if set(e) <= S]
H = [(1, 2), (2, 3), (3, 4)]
assert {key(e) for e in H} < {key(e) for e in GS} and len(GS) == 5
OUT = [e for e in G if not set(e) <= S]
LP = {1: "below left", 2: "below right", 3: "right", 4: "left", 5: "above"}
LAB = {v: str(v) for v in POS}

ALT = ("Three drawings of five dots 1 to 5, with 1, 2, 3, 4 at the corners of a square and 5 above it as the top of "
       "a house. Left, G: the four sides of the square, the diagonal 1-3, and the edges 3-5 and 4-5. Middle, H: only "
       "the edges 1-2, 2-3 and 3-4; the edges 1-3 and 1-4 are dashed; vertex 5 and its edges are light. Right, G[S]: "
       "the four sides and the diagonal, with vertex 5 light.")


@figure("d1-subgraph-induced", size=(FULL, 1.9), panels=3, alt=ALT)
def subgraphs(a, b, c):
    graph_plot(a, POS, G, labels=LAB, lpos=LP)
    a.caption = r"$G$"
    graph_plot(b, POS, H + OUT + [e for e in GS if e not in H], labels=LAB, lpos=LP, light=OUT,
         dashed=[e for e in GS if e not in H], vcolor={5: "light"}, accent=H)
    b.caption = r"a subgraph $H$"
    graph_plot(c, POS, G, labels=LAB, lpos=LP, light=OUT, vcolor={5: "light"}, accent=GS)
    c.caption = r"$G[S]$, $S = \{1, 2, 3, 4\}$"
