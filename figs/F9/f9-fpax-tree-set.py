"""F9, Chapter 12, fig:fpax-tree-set. Two trees for the set {0, {0}}, with the index types Bool and N."""

from mhb.figlib import FULL, figure, tint

LEAF = ()
ONE = (LEAF,)
LEFT = (LEAF, ONE)                          # indices false, true
RIGHT = (LEAF, ONE, ONE, ONE, ONE)          # indices 0, 1, 2, 3 and one place for all later ones


def value(tree):
    return frozenset(value(t) for t in tree)


assert LEFT != RIGHT
assert value(LEFT) == value(RIGHT) == frozenset({frozenset(), frozenset({frozenset()})})

ALT = ("Two trees. The left tree has two branches at the root, with the labels false and true. The branch false ends "
       "at once. The branch true goes to a point with one more branch below it. The right tree has infinitely many "
       "branches at the root, with the labels 0, 1, 2, 3 and dots. The branch 0 ends at once. Each other branch goes "
       "to a point with one more branch below it. Below both trees is the same set, {0, {0}}.")


@figure("f9-fpax-tree-set", size=(FULL * 0.9, 2.1), alt=ALT)
def trees(c):
    def node(p):
        c.circle(p, 0.1, color="ink", width=0.8, fill=tint("accent", 0.6))

    def tree(root, kids, xs, labels):
        for x, kid, name in zip(xs, kids, labels):
            p = (x, 1.2)
            c.segment(root, p, color="ink", width=0.8)
            side = "left" if x < root[0] else "right"
            c.label(((root[0] + 2 * x) / 3, (2.4 + 2 * 1.2) / 3), name, pos=side, size="scriptsize", gap=4,
                    color="accent", math=name.isdigit())
            for _ in kid:
                c.segment(p, (x, 0), color="ink", width=0.8)
                node((x, 0))
            node(p)
        node(root)

    tree((0, 2.4), LEFT, (-0.9, 0.9), ("false", "true"))
    tree((6.6, 2.4), RIGHT[:4], (4.2, 5.8, 7.4, 9.0), ("0", "1", "2", "3"))
    c.label((9.9, 1.2), r"\cdots", pos="center", size="footnotesize")
    c.label((0, -0.65), r"\{\emptyset, \{\emptyset\}\}", pos="center", size="footnotesize")
    c.label((6.6, -0.65), r"\{\emptyset, \{\emptyset\}\}", pos="center", size="footnotesize")
    c.label((2.9, -0.65), "=", pos="center", size="footnotesize")
