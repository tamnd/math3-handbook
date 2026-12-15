"""D1, Chapter 12, fig:matching. A bipartite graph with a largest matching.

The graph of mgraph.py: five vertices on each side. The four edges of a largest matching are in the accent colour,
the other edges in ink. The vertices x5 and y5 are not covered and are drawn hollow. The method: the program checks
by trying all sets of edges that no matching has 5 edges.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402
from mgraph import EDGES, LAB, LPOS, MATCHING, POS, largest  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert largest() == len(MATCHING) == 4
FREE = {v for v in POS if all(v not in e for e in MATCHING)}
assert FREE == {"x5", "y5"}

ALT = ("Two columns of five dots, x1 to x5 on the left and y1 to y5 on the right, with ten edges between them. Four "
       "edges are coloured and share no end. The dots x5 and y5 are hollow: no coloured edge reaches them.")


@figure("d1-matching", size=(WIDE * 0.4, 2.3), alt=ALT)
def matching(c):
    graph_plot(c, POS, EDGES, labels=LAB, lpos=LPOS, accent=MATCHING, hollow=FREE)
