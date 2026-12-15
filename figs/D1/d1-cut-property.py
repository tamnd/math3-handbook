"""D1, Chapter 11, fig:cut-property. A cut of a weighted graph and its lightest edge.

The set S = {c, f} is inside a dashed frame. The four edges of the cut, those with one end in S, are drawn in ink;
the lightest of them, ac of weight 7, is in the accent colour. The other edges are light grey: six of them are lighter
than 7, but they do not cross the cut. The method: the program finds the cut edges and their lightest one, and checks
that Kruskal's algorithm on the shared graph of wgraph.py takes ac.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402
from wgraph import EDGES, LAB, LPOS, POS, W, kruskal, weights  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

S = {"c", "f"}
CUT = [e for e in EDGES if (e[0] in S) != (e[1] in S)]
E = min(CUT, key=W.get)
assert E == ("a", "c") and len(CUT) == 4
assert (E, True) in kruskal()
assert sum(1 for e in EDGES if W[e] < W[E] and e not in CUT) == 6

ALT = ("Seven dots a to g with eleven edges, each with a number from 1 to 11. A dashed frame surrounds c and f at the "
       "top right. The four edges that leave the frame are dark; the edge from a to c, with the number 7, is "
       "coloured. The other edges, some with smaller numbers, are light grey.")


@figure("d1-cut-property", size=(WIDE * 0.5, 1.6), alt=ALT)
def cut_property(c):
    graph_plot(c, POS, EDGES, labels=LAB, lpos=LPOS, accent=[E], light=[e for e in EDGES if e not in CUT])
    weights(c)
    c.rounded_rect(1.15, 0.8, 3.1, 1.95, 0.15, color="muted", dash="dashed", width=0.5)
    c.label((3.15, 1.9), "S", pos="right", color="muted")
