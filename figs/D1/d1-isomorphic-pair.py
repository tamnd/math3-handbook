"""D1, Chapter 9, fig:isomorphic-pair. Two drawings of one graph: K_{3,3} in two rows, and a hexagon with its three
long diagonals.

The labels show the isomorphism: the vertex with label i on the left goes to the vertex with label i on the right.
The method: the program takes the edges of the right drawing (six sides and three long diagonals of the hexagon
1, ..., 6), checks that they are exactly the pairs of an odd and an even label, which are the edges on the left, and
draws both.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LEFT = [(i, j) for i in (1, 3, 5) for j in (2, 4, 6)]
HEX = [(i, i % 6 + 1) for i in range(1, 7)] + [(1, 4), (2, 5), (3, 6)]
assert {key(e) for e in HEX} == {key(e) for e in LEFT} and len(HEX) == 9
LPOS = {1: (0.0, 1.0), 3: (0.8, 1.0), 5: (1.6, 1.0), 2: (0.0, 0.0), 4: (0.8, 0.0), 6: (1.6, 0.0)}
RPOS = dict(zip(range(1, 7), ring(6, 0.8, start=120)))
LAB = {v: str(v) for v in range(1, 7)}
SIDE = {v: ("above" if v % 2 else "below") for v in range(1, 7)}

ALT = ("Two panels. Left: dots 1, 3, 5 in an upper row and 2, 4, 6 in a lower row, each upper dot joined to each lower "
       "dot. Right: dots 1 to 6 around a hexagon, joined along the six sides and along the three long diagonals 1-4, "
       "2-5 and 3-6. The two drawings have the same edges.")


@figure("d1-isomorphic-pair", size=(WIDE, 1.8), panels=2, alt=ALT)
def pair(a, b):
    graph_plot(a, LPOS, LEFT, labels=LAB, lpos=SIDE)
    a.caption = r"$K_{3,3}$ in two rows"
    graph_plot(b, RPOS, HEX, labels=LAB)
    b.caption = "the same graph as a hexagon"
