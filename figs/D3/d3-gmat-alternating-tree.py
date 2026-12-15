"""D3, Chapter 2, fig:gmat-alternating-tree. An alternating forest with two trees.

The tree of the free vertex r has the odd vertices a1, a2, a3 and the even vertices r, b1, b2, b3; the tree of the
free vertex r' has a4 and b4. The method: the program checks that every tree edge from an even vertex to its child
lies outside M, that every odd vertex is matched to its child, and that the two dashed edges join even vertices.
The edge b3 b4 joins two trees and gives the augmenting path r a2 b2 a3 b3 b4 a4 r'. The edge b1 b3 lies inside one
tree and closes the odd cycle r a1 b1 b3 a3 b2 a2 r, a blossom.
"""

from mhb.figlib import WIDE, figure, style

PARENT = {"a_1": "r", "b_1": "a_1", "a_2": "r", "b_2": "a_2", "a_3": "b_2", "b_3": "a_3", "a_4": "r'",
          "b_4": "a_4"}
M = {frozenset(e) for e in [("a_1", "b_1"), ("a_2", "b_2"), ("a_3", "b_3"), ("a_4", "b_4")]}
EVEN = {"r", "r'", "b_1", "b_2", "b_3", "b_4"}
for v, p in PARENT.items():
    assert (frozenset((v, p)) in M) == (v in EVEN) and (v in EVEN) != (p in EVEN)


def up(v):
    out = [v]
    while out[-1] in PARENT:
        out.append(PARENT[out[-1]])
    return out


PATH = up("b_3")[::-1] + up("b_4")
assert len(PATH) == 8 and all((frozenset(PATH[i:i + 2]) in M) == (i % 2 == 1) for i in range(7))
CYCLE = up("b_1")[::-1] + up("b_3")[:-1]
assert len(CYCLE) % 2 == 1

POS = {"r": (-0.6, 2.0), "a_1": (-1.3, 1.4), "b_1": (-1.3, 0.8), "a_2": (0.1, 1.4), "b_2": (0.1, 0.8),
       "a_3": (0.1, 0.2), "b_3": (0.1, -0.4), "r'": (1.5, 2.0), "a_4": (1.5, 1.4), "b_4": (1.5, 0.8)}

ALT = ("Two trees drawn from the top down. The left tree has root r with children a1 and a2; a1 has the child b1, "
       "a2 has the child b2, b2 has the child a3 and a3 has the child b3. The right tree has root r' with the child "
       "a4 and the grandchild b4. Thick lines are the matching edges a1b1, a2b2, a3b3 and a4b4. Even vertices are "
       "filled dots, odd vertices are hollow. A dashed line b3b4 joins the two trees, and a dashed line b1b3 lies "
       "inside the left tree.")


@figure("d3-gmat-alternating-tree", size=(WIDE * 0.55, 2.3), alt=ALT)
def alternating_tree(c):
    for v, p in PARENT.items():
        thick = frozenset((v, p)) in M
        c.segment(POS[v], POS[p], width=style.CURVE * 1.8 if thick else style.VECTOR)
    c.segment(POS["b_3"], POS["b_4"], color="series1", width=style.CURVE, dash="dashed")
    c.segment(POS["b_1"], POS["b_3"], color="series2", width=style.CURVE, dash="dashed")
    for v, p in POS.items():
        c.point(p, v, pos="left" if v in ("a_1", "b_1") else "below" if v == "b_3" else "right", hollow=v not in EVEN, r=2.4)
