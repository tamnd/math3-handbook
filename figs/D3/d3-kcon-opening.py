"""D3, Chapter 1, fig:kcon-opening. Ten cities and the roads between them, with the roads colored by block.

The cities are a to j. The blocks are the kite a b c d (the 4-cycle a b c d with the chord ac), the 4-cycle d e f g,
the single road fh, and the triangle h i j. The method: the program finds the cut vertices by their definition (the
removal of the vertex adds a component) and the bridges (the removal of the edge adds a component), and checks that
they are d, f, h and the road fh.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge, key  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

NAMES = "abcdefghij"
BLOCKS = [[(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], [(3, 4), (4, 5), (5, 6), (6, 3)], [(5, 7)],
          [(7, 8), (8, 9), (9, 7)]]
EDGES = [e for b in BLOCKS for e in b]
ADJ = adjacency(10, EDGES)
CUTS = [v for v in range(10) if len(components(ADJ, [v])) > 1]
BRIDGES = [e for e in EDGES if len(components(adjacency(10, [f for f in EDGES if f != e]))) > 1]
assert len(components(ADJ)) == 1
assert CUTS == [3, 5, 7] and BRIDGES == [(5, 7)]
POS = {0: (0.0, 1.0), 1: (-0.95, 0.5), 2: (0.0, 0.0), 3: (0.95, 0.5), 4: (1.65, 1.1), 5: (2.35, 0.5),
       6: (1.65, -0.1), 7: (3.25, 0.5), 8: (3.95, 1.0), 9: (3.95, 0.0)}
LPOS = {0: "above", 1: "left", 2: "below", 3: "below left", 4: "above", 5: "below", 6: "below", 7: "below",
        8: "right", 9: "right"}

ALT = ("Ten dots a to j joined by lines in four colors. On the left, a, b, c and d form a four-sided shape with "
       "the diagonal ac. The dot d also lies on a second four-sided shape d, e, f, g. A single thick line joins f to "
       "h, and h, i and j form a triangle on the right. The dots d, f and h are drawn hollow and larger.")


@figure("d3-kcon-opening", size=(WIDE, 1.45), alt=ALT)
def opening(c):
    for i, b in enumerate(BLOCKS):
        for u, v in b:
            edge(c, POS[u], POS[v], color=f"series{i + 1}", width=style.CURVE + (0.8 if len(b) == 1 else 0.0))
    for v in range(10):
        big = v in CUTS
        c.point(POS[v], NAMES[v], pos=LPOS[v], hollow=big, r=3.0 if big else 2.0)
