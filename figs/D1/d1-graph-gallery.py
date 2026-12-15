"""D1, Chapter 9, fig:graph-gallery. Six graphs with names: K_5, C_6, P_4, K_{3,3}, Q_3 and the Petersen graph.

The method: the program builds each edge list by its rule (all pairs, consecutive pairs, pairs across the two sides,
bit words that differ in one place, the outer cycle with the inner pentagram and the spokes) and checks the numbers
of vertices and edges against the formulas of the text before it draws them.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import complete, cycle, graph_plot, petersen, ring  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

K5 = complete(5)
C6 = cycle(6)
P4 = [(0, 1), (1, 2), (2, 3)]
K33 = [(i, j) for i in range(3) for j in range(3, 6)]
Q3 = [(u, v) for u, v in combinations(range(8), 2) if bin(u ^ v).count("1") == 1]
PET_POS, PET = petersen(1.0, 0.45)
assert (len(K5), len(C6), len(P4), len(K33), len(Q3), len(PET)) == (10, 6, 3, 9, 12, 15)
assert all(sum(v in e for e in PET) == 3 for v in range(10))

# Q_3 as a cube seen from the front: bit 0 is right, bit 1 is up, bit 2 is back (up and to the right)
Q3_POS = [((u & 1) * 1.0 + (u >> 2 & 1) * 0.45, (u >> 1 & 1) * 1.0 + (u >> 2 & 1) * 0.35) for u in range(8)]

ALT = ("Six small graphs in two rows of three. K_5: five dots on a circle with all ten edges. C_6: six dots on a "
       "circle joined in a ring. P_4: four dots in a row joined one to the next. K_{3,3}: three dots above three dots, "
       "each upper dot joined to each lower dot. Q_3: the eight corners and twelve edges of a cube. The Petersen "
       "graph: an outer pentagon, an inner five-pointed star, and five spokes between them.")


@figure("d1-graph-gallery", size=(FULL, 3.3), panels=6, cols=3, share=False, alt=ALT)
def gallery(a, b, c, d, e, f):
    graph_plot(a, ring(5), K5)
    a.caption = r"$K_5$"
    graph_plot(b, ring(6, start=0), C6)
    b.caption = r"$C_6$"
    graph_plot(c, [(0.0, 0.0), (0.7, 0.0), (1.4, 0.0), (2.1, 0.0)], P4)
    c.view(-0.3, 2.4, -0.9, 0.9)
    c.caption = r"$P_4$"
    graph_plot(d, [(0.0, 1.0), (0.8, 1.0), (1.6, 1.0), (0.0, 0.0), (0.8, 0.0), (1.6, 0.0)], K33)
    d.caption = r"$K_{3,3}$"
    graph_plot(e, Q3_POS, Q3)
    e.caption = r"$Q_3$"
    graph_plot(f, PET_POS, PET)
    f.caption = "the Petersen graph"
