"""D13, Chapter 2, fig:lnx-forest. The binary tree with seven nodes, the root at the top, so that each element has at
most one upper cover. Each node shows the size of its principal down-set. Checked: each node other than the root has
one upper cover, the sizes are those of the down-sets, the formula gives 7!/(7 * 3 * 3) = 80, and 80 is the number
of linear extensions, counted by the rule over the maximal elements."""

from math import factorial, prod

from mhb.figlib import figure, tint

PARENT = {1: None, 2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 7: 3}
NODES = list(PARENT)


def below(x):
    """The principal down-set of x: x and all nodes under it."""
    return {x} | {z for y in NODES if PARENT[y] == x for z in below(y)}


SIZE = {x: len(below(x)) for x in NODES}
assert SIZE == {1: 7, 2: 3, 3: 3, 4: 1, 5: 1, 6: 1, 7: 1}
F = factorial(7) // prod(SIZE.values())
assert F * prod(SIZE.values()) == factorial(7) and F == 80


def e(s):
    """Linear extensions of the down-set s: the sum over its maximal elements x, those whose parent is not in s."""
    if not s:
        return 1
    return sum(e(s - {x}) for x in s if PARENT[x] not in s)


assert e(frozenset(NODES)) == 80
AT = {1: (1.5, 2), 2: (0.5, 1), 3: (2.5, 1), 4: (0, 0), 5: (1, 0), 6: (2, 0), 7: (3, 0)}

ALT = ("A binary tree with seven nodes drawn as circles, the root at the top. The root holds the number 7, its two "
       "children hold 3, and the four leaves at the bottom hold 1. Lines join each node to its parent above it. Next "
       "to the tree: 7! divided by 7 times 3 times 3 equals 80.")


@figure("d13-lnx-forest", size=(3.2, 1.6), aspect="equal", alt=ALT)
def forest(c):
    for x, p in PARENT.items():
        if p:
            c.segment(AT[x], AT[p], color="ink", width=0.8)
    for x, (u, v) in AT.items():
        c.circle((u, v), 0.25, color="ink", width=0.5, fill=tint("accent", 0.85))
        c.text((u, v), str(SIZE[x]), size="footnotesize")
    c.label((5.0, 1.0), r"\frac{7!}{7 \cdot 3 \cdot 3} = 80", size="footnotesize")
