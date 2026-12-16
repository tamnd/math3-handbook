"""F3, Chapter 1, fig:zfc-hf-trees. The hereditarily finite sets d(0) to d(15) as trees, with the code of each in
decimal and binary. The tree of n has the tree of i as a child exactly when bit i of n is 1.

The program decodes each n into a tree, lays the trees out with the leaves one unit apart, and checks the coding
both ways: the code of the decoded tree of n is n.
"""

from mhb.figlib import FULL, figure


def children(n):
    return [i for i in range(n.bit_length()) if n >> i & 1]


def code(t):
    return sum(1 << code(s) for s in t)


def tree(n):
    return [tree(i) for i in children(n)]


assert all(code(tree(n)) == n for n in range(16))


def width(n):
    return max(1, sum(width(i) for i in children(n)))


def depth(n):
    return 1 + max((depth(i) for i in children(n)), default=-1)


assert max(depth(n) for n in range(16)) == 3 and width(15) == 5

LEVEL, GAP, ROWH = 0.8, 1.0, 4.6
ALT = ("Sixteen small trees in two rows of eight, for the codes 0 to 15, drawn with the root at the top. Under each "
       "tree is its code in decimal and in binary. Tree 0 is one dot, the empty set. Tree 1 has one child, tree 0. "
       "Tree 2 has one child, tree 1. Tree 3 has children tree 0 and tree 1, and so on: the children of tree n are the "
       "trees of the positions of the 1-bits of n. Tree 15 has the four children tree 0, 1, 2 and 3.")


def draw(c, n, x, y):
    """Draw the tree of n with its leaves from x to the right and its root at height y; return the root."""
    kids, xx, pts = children(n), x, []
    for i in kids:
        pts.append(draw(c, i, xx, y - LEVEL))
        xx += width(i)
    p = ((pts[0][0] + pts[-1][0]) / 2, y) if pts else (x, y)
    for q in pts:
        c.segment(p, q, width=0.5)
    c.point(p, r=1.3, color="accent" if y == ROWTOP else "ink")
    return p


ROWTOP = 0.0


@figure("f3-zfc-hf-trees", size=(FULL, 2.3), alt=ALT)
def hf_trees(c):
    global ROWTOP
    span = sum(width(n) for n in range(8, 16)) + GAP * 7
    for row in range(2):
        ns = list(range(8 * row, 8 * row + 8))
        ROWTOP = -ROWH * row
        if row == 1:
            xs, x = [], 0.0
            for n in ns:
                xs.append(x)
                x += width(n) + GAP
        else:
            step = (span - width(7)) / 7
            xs = [step * k for k in range(8)]
        for n, x in zip(ns, xs):
            draw(c, n, x, ROWTOP)
            mid = x + (width(n) - 1) / 2
            base = ROWTOP - 3 * LEVEL - 0.45
            c.text((mid, base), str(n), size="footnotesize")
            c.text((mid, base - 0.55), r"\texttt{" + format(n, "b") + "}", size="scriptsize", color="muted")
