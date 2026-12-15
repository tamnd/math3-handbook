"""D1, Chapter 12, fig:konig-cover. A largest matching and a smallest vertex cover of the same size.

Left: the four edges of a largest matching of the graph of mgraph.py, in the accent colour. Right: the vertex cover
{x1, x3, y1, y3}, with its four vertices in the accent colour; each edge has an end in it. The method: the program
checks that the set covers all ten edges and that no set of three vertices does.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402
from mgraph import COVER, EDGES, LAB, LPOS, MATCHING, POS, covers  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert covers(COVER) and len(COVER) == len(MATCHING) == 4
assert not any(covers(c) for c in combinations(POS, 3))

ALT = ("Two copies of a graph with two columns of five dots. Left: four coloured edges that share no end. Right: the "
       "four dots x1, x3, y1 and y3 are coloured, and every edge of the graph has a coloured end.")


@figure("d1-konig-cover", size=(WIDE * 0.75, 2.3), panels=2, alt=ALT)
def konig_cover(a, b):
    graph_plot(a, POS, EDGES, labels=LAB, lpos=LPOS, accent=MATCHING)
    a.caption = "a largest matching"
    graph_plot(b, POS, EDGES, labels=LAB, lpos=LPOS, vcolor={v: "accent" for v in COVER}, r=2.6)
    b.caption = "a smallest vertex cover"
