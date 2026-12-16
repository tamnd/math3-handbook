"""F3, Chapter 1, fig:zfc-pairing-union. Sets as trees: the pair {a, b} is a new root over a and b, and the union of A
removes the top level of A.

The program computes the sample union: A = {B, C} with B = {x, y} and C = {y, z}, so the union of A is {x, y, z}, and
y, which is under both children, counts once.
"""

from mhb.figlib import FULL, figure, tint

B, C = {"x", "y"}, {"y", "z"}
UNION = B | C
assert UNION == {"x", "y", "z"} and len(UNION) == len(B) + len(C) - 1

ALT = ("Two panels of trees, drawn with the root at the top. Left: a new root, the pair of a and b, with edges down to "
       "the nodes a and b, each with a small triangle for its own tree. Right: a root A with children B and C; B has "
       "children x and y, C has children y and z, and the node y is shared. Under them a new root, the union of A, "
       "has edges to x, y and z.")


def node(c, p, name, color="ink", pos="right"):
    c.point(p, name, pos=pos, color=color)


@figure("f3-zfc-pairing-union", size=(FULL * 0.95, 2.2), panels=2, ratios=(0.8, 1.2), alt=ALT)
def pairing_union(a, b):
    top, mid = (0, 1.4), {"a": (-0.9, 0.2), "b": (0.9, 0.2)}
    for k, p in mid.items():
        a.segment(top, p, color="accent", width=0.8)
        a.polygon([p, (p[0] - 0.4, p[1] - 0.9), (p[0] + 0.4, p[1] - 0.9)], color="muted", width=0.5)
        node(a, p, k, pos="left" if k == "a" else "right")
    node(a, top, r"\{a, b\}", color="accent", pos="above")
    a.caption = "pairing"
    root, kids = (0, 1.6), {"B": (-0.9, 0.7), "C": (0.9, 0.7)}
    grand = {"x": (-1.4, -0.2), "y": (0, -0.2), "z": (1.4, -0.2)}
    for k, p in kids.items():
        b.segment(root, p, width=0.6)
        for g in sorted(B if k == "B" else C):
            b.segment(p, grand[g], width=0.6)
        node(b, p, k, pos="left" if k == "B" else "right")
    node(b, root, "A", pos="above")
    u = (0, -1.3)
    for g, p in grand.items():
        b.segment(u, p, color="accent", width=0.8)
        node(b, p, g, pos="left" if g != "z" else "right")
    node(b, u, r"\textstyle\bigcup A", color="accent", pos="below")
    b.caption = "union"
