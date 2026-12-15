"""D3, Chapter 1, fig:kcon-block-tree. The block-cutvertex tree of the graph of fig:kcon-blocks.

The tree has a node for each block B1 to B5 (a box in the color of the block) and a node for each cut vertex c, e
and g (a dot), and a block is joined to each cut vertex that it contains. The method: the program builds the tree
from the blocks, checks that it is connected and has one edge fewer than nodes, and finds the leaves B1, B4 and B5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import G1_BLOCKS, G1_NAMES, adjacency, components, edge  # noqa: E402

from mhb.figlib import WIDE, figure, style, tint  # noqa: E402

CUTS = [2, 4, 6]
VERTS = [sorted({w for e in b for w in e}) for b in G1_BLOCKS]
TREE = [(f"B{i}", f"x{v}") for i, vs in enumerate(VERTS) for v in vs if v in CUTS]
NODES = [f"B{i}" for i in range(5)] + [f"x{v}" for v in CUTS]
ADJ = adjacency(NODES, TREE)
assert len(components(ADJ)) == 1 and len(TREE) == len(NODES) - 1
LEAVES = [x for x in NODES if len(ADJ[x]) == 1]
assert LEAVES == ["B0", "B3", "B4"]
AT = {"B0": (0.0, 0.0), "x2": (0.8, 0.0), "B1": (1.6, 0.0), "x4": (2.4, 0.0), "B2": (3.2, 0.35), "x6": (4.0, 0.35),
      "B3": (4.8, 0.35), "B4": (3.2, -0.35)}

ALT = ("A tree drawn left to right. Colored boxes B1 to B5 alternate with dots c, e and g: B1, c, B2, e, then e "
       "branches to B3 above and B5 below, and B3 leads to g and then to B4.")


@figure("d3-kcon-block-tree", size=(WIDE * 0.85, 0.8), alt=ALT)
def block_tree(c):
    for u, v in TREE:
        edge(c, AT[u], AT[v], width=style.VECTOR)
    for i in range(5):
        x, y = AT[f"B{i}"]
        col = f"series{i + 1}"
        c.rounded_rect(x - 0.24, y - 0.16, x + 0.24, y + 0.16, 0.05, color=col, width=0.8, fill=tint(col, 0.88))
        c.label((x, y), f"B_{i + 1}", pos="center", size="footnotesize")
    for v in CUTS:
        c.point(AT[f"x{v}"], G1_NAMES[v], pos="above", hollow=True, r=3.0)
