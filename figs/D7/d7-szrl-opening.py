"""D7, Chapter 4, fig:szrl-opening. The adjacency matrix of one graph with 60 vertices, in a random order of the
vertices and in the order of its three hidden groups.

The graph is Hidden(BLOCKS, 20, 1) of examples/D7/regularity: two vertices of the groups i and j are adjacent with the
probability BLOCKS[i][j]. The program checks the number of edges and the numbers of ones in the nine blocks, which are
the numbers of the table in the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import edges, frame, matrix, opening  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

G, GROUPS = opening()
V = list(range(60))
assert edges(G, V, V) == 1700 and [len(g) for g in GROUPS] == [20, 20, 20]
assert [[edges(G, a, b) for b in GROUPS] for a in GROUPS] == [[344, 207, 43], [207, 50, 326], [43, 326, 154]]

ALT = ("Two square pictures with 60 rows and 60 columns of black and white cells. In the left one the black cells "
       "look evenly spread, without a pattern. In the right one two lines across and two lines down cut the square "
       "into nine blocks: the first block on the diagonal and the two blocks where the second and the third part "
       "meet are nearly black, the middle block and two corner blocks are nearly white, and the other three are gray.")


@figure("d7-szrl-opening", size=(FULL, 2.8), panels=2, alt=ALT)
def draw(a, b):
    matrix(a, G, V, V)
    matrix(b, G, sum(GROUPS, []), sum(GROUPS, []))
    for c in (a, b):
        frame(c, 0, 60, 0, 60)
    for t in (20, 40):
        b.segment((t, 0), (t, 60), color="accent", width=style.CURVE)
        b.segment((0, t), (60, t), color="accent", width=style.CURVE)
