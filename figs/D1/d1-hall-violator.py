"""D1, Chapter 12, fig:hall-violator. A set S with fewer neighbours than elements.

The graph of mgraph.py. The set S = {x2, x4, x5} is in a dashed frame on the left, and its neighbourhood
N(S) = {y1, y3} in a dashed frame on the right. The edges from S are in the accent colour, the other edges light
grey. The method: the program computes N(S) from the lists of neighbours and checks |N(S)| = 2 < 3 = |S|.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402
from mgraph import ADJ, EDGES, LAB, LPOS, POS, S  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

NS = sorted({y for x in S for y in ADJ[x]})
assert NS == ["y1", "y3"] and len(NS) < len(S)
FROM_S = [e for e in EDGES if e[0] in S]

ALT = ("Two columns of five dots joined by ten edges. On the left, the dots x2, x4 and x5 are marked with dashed "
       "boxes and labelled S. All their edges are coloured, and they all end at y1 or y3 on the right, which are "
       "marked with dashed boxes and labelled N(S). The other edges are light grey.")


def mark(c, v, left, right):
    x, y = POS[v]
    c.rounded_rect(x - left, y - 0.2, x + right, y + 0.2, 0.08, color="muted", dash="dashed", width=0.5)


@figure("d1-hall-violator", size=(WIDE * 0.4, 2.3), alt=ALT)
def hall_violator(c):
    graph_plot(c, POS, EDGES, labels=LAB, lpos=LPOS, accent=FROM_S, light=[e for e in EDGES if e not in FROM_S])
    for v in S:
        mark(c, v, 0.55, 0.15)
    for v in NS:
        mark(c, v, 0.15, 0.55)
    c.label((-0.7, POS["x4"][1]), "S", pos="left", color="muted")
    c.label((2.3, POS["y3"][1] + 0.27), "N(S)", pos="right", color="muted")
