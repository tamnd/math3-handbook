"""F3, Chapter 2, fig:zrel-kuratowski. The Kuratowski pair (a, b) = {{a}, {a, b}} as a membership tree, and the
case a = b, where {a, a} = {a} and the pair has one element.

The program forms both pairs with frozensets for sample sets a and b and checks the number of elements of each node.
"""

from mhb.figlib import FULL, figure

a, b = frozenset(), frozenset({frozenset()})
P = frozenset({frozenset({a}), frozenset({a, b})})
Q = frozenset({frozenset({a}), frozenset({a, a})})
assert len(P) == 2 and len(Q) == 1 and len(frozenset({a, b})) == 2

ALT = ("Two panels of trees with the root at the top. Left: the root (a, b) has two children, the sets {a} and "
       "{a, b}. The child {a} has one child a; the child {a, b} has two children a and b. The letter a appears under "
       "both children and is in the accent colour; b appears under one child only. Right: the root (a, a) has one "
       "child {a}, since {a, a} is the same set as {a}, and that child has one child a.")


@figure("f3-zrel-kuratowski", size=(FULL * 0.85, 1.75), panels=2, ratios=(1.25, 0.75), alt=ALT)
def kuratowski(l, r):
    root, s, p = (1.0, 0.0), (0.2, -0.9), (1.8, -0.9)
    leaves = [((0.2, -1.8), "a"), ((1.4, -1.8), "a"), ((2.2, -1.8), "b")]
    for q in (s, p):
        l.segment(root, q, width=0.6)
    l.segment(s, leaves[0][0], width=0.6)
    l.segment(p, leaves[1][0], width=0.6)
    l.segment(p, leaves[2][0], width=0.6)
    l.point(root, "(a, b)", pos="above")
    l.point(s, r"\{a\}", pos="left")
    l.point(p, r"\{a, b\}", pos="right")
    for q, name in leaves:
        l.point(q, name, pos="below", color="accent" if name == "a" else "ink")
    l.caption = r"$a \ne b$: two elements"
    root, s, leaf = (0.6, 0.0), (0.6, -0.9), (0.6, -1.8)
    r.segment(root, s, width=0.6)
    r.segment(s, leaf, width=0.6)
    r.point(root, "(a, a)", pos="above")
    r.point(s, r"\{a\} = \{a, a\}", pos="right")
    r.point(leaf, "a", pos="below", color="accent")
    r.caption = r"$a = b$: one element"
