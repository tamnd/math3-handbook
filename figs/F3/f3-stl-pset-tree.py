"""F3, Chapter 11, fig:stl-pset-tree. Pre-sets as trees whose children are indexed by a type.

Left: PSet.mk Bool (fun _ => empty), a root with two children, indexed by true and false, both the empty pre-set.
Right: PSet.mk Unit (fun _ => empty), a root with one child. The two pre-sets are extensionally equal, so they give
the same ZFSet {empty}.
"""

from mhb.figlib import FULL, figure

LEFT = (0.0, 1.6)
RIGHT = (4.2, 1.6)
KIDS_L = [(-0.8, 0.2, r"\mathtt{true}"), (0.8, 0.2, r"\mathtt{false}")]
KIDS_R = [(4.2, 0.2, r"()")]
assert len(KIDS_L) == 2 and len(KIDS_R) == 1

ALT = ("Two trees. The left root is labelled mk Bool and has two children, both the empty pre-set, on edges labelled "
       "true and false. The right root is labelled mk Unit and has one child, the empty pre-set, on an edge labelled "
       "with the unit value. Between the trees is a sign for extensional equality, and below them the text: the same "
       "ZFSet, the set containing the empty set.")


@figure("f3-stl-pset-tree", size=(FULL * 0.7, 1.7), alt=ALT)
def pset_tree(c):
    for root, kids, name in ((LEFT, KIDS_L, r"\mathtt{mk\ Bool}"), (RIGHT, KIDS_R, r"\mathtt{mk\ Unit}")):
        c.point(root, r=2.0, color="accent")
        c.label(root, name, pos="above", size="footnotesize", color="accent")
        for x, y, idx in kids:
            c.segment(root, (x, y), color="muted", width=0.6)
            mid = ((root[0] + x) / 2, (root[1] + y) / 2)
            c.label(mid, idx, pos="left" if x < root[0] else "right", size="scriptsize", color="muted")
            c.point((x, y), r=1.8, color="ink")
            c.label((x, y), r"\emptyset", pos="below", size="footnotesize")
    c.label((2.1, 1.0), r"\approx", pos="center")
    c.label((2.1, -0.55), r"\text{the same }\mathtt{ZFSet}\text{: } \{\emptyset\}", pos="center", size="footnotesize")
