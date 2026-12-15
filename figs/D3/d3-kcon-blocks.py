"""D3, Chapter 1, fig:kcon-blocks. A graph with five blocks, each in its own color.

The graph is G1 of d3kit.py. The method: the program checks the blocks by the test of the text, two edges lie in one
block exactly when no vertex separates them (an edge at the vertex counts with its other end), and checks that the
cut vertices are c, e and g.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import G1_BLOCKS, G1_EDGES, G1_NAMES, G1_POS, adjacency, components, edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

ADJ = adjacency(12, G1_EDGES)


def side(comps, e, x):
    w = e[1] if e[0] == x else e[0]
    return next(i for i, cpt in enumerate(comps) if w in cpt)


def same_block(e, f):
    for x in range(12):
        comps = components(ADJ, [x])
        if side(comps, e, x) != side(comps, f, x):
            return False
    return True


BLOCK_OF = {e: i for i, b in enumerate(G1_BLOCKS) for e in b}
assert all((BLOCK_OF[e] == BLOCK_OF[f]) == same_block(e, f) for e in G1_EDGES for f in G1_EDGES)
assert [v for v in range(12) if len(components(ADJ, [v])) > 1] == [2, 4, 6]
LPOS = {0: "above", 1: "below", 2: "left", 3: "above", 4: "above", 5: "below", 6: "below", 7: "above",
        8: "right", 9: "below", 10: "below", 11: "below"}
LABEL_AT = [(-0.6, 0.4), (0.8, 0.72), (2.05, 0.6), (3.1, 0.4), (1.6, -0.62)]

ALT = ("Twelve dots a to l. Lines in five colors: a triangle a, b, c; a four-sided shape c, d, e, f with the "
       "diagonal ce; a single line from e to g; a four-sided shape g, h, i, j; and a triangle e, k, l below e. The "
       "dots c, e and g, where two colors meet, are hollow and larger.")


@figure("d3-kcon-blocks", size=(WIDE * 0.85, 1.5), alt=ALT)
def blocks(c):
    for i, b in enumerate(G1_BLOCKS):
        for u, v in b:
            edge(c, G1_POS[u], G1_POS[v], color=f"series{i + 1}", width=style.CURVE)
        c.label(LABEL_AT[i], f"B_{i + 1}", pos="center", color=f"series{i + 1}", size="footnotesize")
    for v in range(12):
        cut = v in (2, 4, 6)
        c.point(G1_POS[v], G1_NAMES[v], pos=LPOS[v], hollow=cut, r=3.0 if cut else 2.0)
