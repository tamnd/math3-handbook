"""D1, Chapter 7, fig:gf-binary-trees. The five binary trees with three nodes.

A binary tree is empty, or a root with a left and a right binary tree. Each node is drawn at the height of its depth
and at the place of its rank in the order left subtree, root, right subtree, so a left child lies to the left of its
parent. The method: the program lists the binary trees with n nodes by the recursion of the text, checks the counts
1, 1, 2, 5, 14, 42 for n = 0 to 5, and draws the five trees for n = 3.
"""

from mhb.figlib import WIDE, figure, style


def trees(n):
    """All binary trees with n nodes, as None or (left, right)."""
    if n == 0:
        return [None]
    return [(l, r) for k in range(n) for l in trees(k) for r in trees(n - 1 - k)]


assert [len(trees(n)) for n in range(6)] == [1, 1, 2, 5, 14, 42]


def place(t, depth=0, start=0, out=None):
    """The nodes of t as (rank, depth) in order; returns the list and the next free rank."""
    if out is None:
        out = []
    if t is None:
        return None, start
    lp, start = place(t[0], depth + 1, start, out)
    me = (start, depth)
    out.append(me)
    rp, nxt = place(t[1], depth + 1, start + 1, out)
    return (me, lp, rp), nxt


def edges(node, acc):
    if node is None:
        return acc
    me, lp, rp = node
    for ch in (lp, rp):
        if ch is not None:
            acc.append((me, ch[0]))
            edges(ch, acc)
    return acc


ALT = ("Five small trees in a row, each with three nodes joined by edges. The first is a path that goes down to the "
       "right twice, the second goes right and then left, the third is a root with a left and a right child, the "
       "fourth goes left and then right, and the fifth goes left twice.")

DX, DY, GAP = 0.32, 0.36, 1.25


@figure("d1-binary-trees", size=(WIDE, 1.2), alt=ALT)
def binary_trees(c):
    for k, t in enumerate(trees(3)):
        root, _ = place(t)
        x0 = k * GAP

        def xy(p):
            return (x0 + p[0] * DX, -p[1] * DY)

        for p, q in edges(root, []):
            c.segment(xy(p), xy(q), color="ink", width=style.VECTOR)
        stack = [root]
        while stack:
            n = stack.pop()
            if n is not None:
                c.point(xy(n[0]), color="accent", r=2.6)
                stack += [n[1], n[2]]
