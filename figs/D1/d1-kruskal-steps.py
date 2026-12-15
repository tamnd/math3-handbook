"""D1, Chapter 11, fig:kruskal-steps. Kruskal's algorithm on the weighted graph of wgraph.py in four frames.

The frames show the state after the edges of weight up to 2, 4, 6 and 11 have been looked at. Taken edges are in the
accent colour, rejected edges dashed, and edges not yet looked at in light grey. The method: the program runs
Kruskal's algorithm with labels for the components and checks that it takes six edges of total weight 22.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402
from wgraph import EDGES, LAB, LPOS, POS, W, kruskal, weights  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

RUN = kruskal()
TAKEN = [e for e, t in RUN if t]
assert len(TAKEN) == 6 and sum(W[e] for e in TAKEN) == 22
assert [W[e] for e, t in RUN if not t][0] == 6

ALT = ("Four copies of a graph with seven dots a to g and eleven numbered edges. From left to right more edges are "
       "coloured: after the edges 1 and 2, the edges 1 and 2; after 4, also 3 and 4; after 6, also 5, while 6 is "
       "dashed; at the end, also 7, with 8 to 11 dashed. The coloured edges at the end form a tree of total weight "
       "22.")


@figure("d1-kruskal-steps", size=(FULL, 1.45), panels=4, alt=ALT)
def kruskal_steps(*cvs):
    for cv, upto in zip(cvs, (2, 4, 6, 11)):
        seen = [(e, t) for e, t in RUN if W[e] <= upto]
        graph_plot(cv, POS, EDGES, labels=LAB, lpos=LPOS, accent=[e for e, t in seen if t],
                   dashed=[e for e, t in seen if not t], light=[e for e in EDGES if W[e] > upto])
        weights(cv)
        cv.caption = f"weights up to {upto}" if upto < 11 else "all edges"
