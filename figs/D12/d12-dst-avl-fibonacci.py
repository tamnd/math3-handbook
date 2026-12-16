"""D12, Chapter 4, fig:dst-avl-fibonacci. The smallest AVL trees of heights 0 to 4.

T_0 is one node, T_1 a root with one child, and T_h for h >= 2 a root with the subtrees T_{h-1} and T_{h-2}. These
trees have 1, 2, 4, 7 and 12 nodes, which is F_{h+3} - 1. The method: the program builds T_h, checks that every node
has balance -1, 0 or 1, that the height is h, that the size is F_{h+3} - 1, and, by a search over all binary trees with
at most 12 nodes, that no AVL tree of height h has fewer nodes.
"""

from functools import lru_cache

from mhb.figlib import FULL, figure, style, tint

FIB = [0, 1]
while len(FIB) < 12:
    FIB.append(FIB[-1] + FIB[-2])


def T(h):
    if h == 0:
        return (None, None)
    if h == 1:
        return ((None, None), None)
    return (T(h - 1), T(h - 2))


def height(t):
    return -1 if t is None else 1 + max(height(t[0]), height(t[1]))


def size(t):
    return 0 if t is None else 1 + size(t[0]) + size(t[1])


def balanced(t):
    return t is None or (abs(height(t[0]) - height(t[1])) <= 1 and balanced(t[0]) and balanced(t[1]))


for h in range(5):
    assert height(T(h)) == h and balanced(T(h)) and size(T(h)) == FIB[h + 3] - 1


@lru_cache(None)
def avl_heights(n):
    """The set of heights of AVL trees with n nodes."""
    if n == 0:
        return frozenset([-1])
    out = set()
    for k in range(n):
        for a in avl_heights(k):
            for b in avl_heights(n - 1 - k):
                if abs(a - b) <= 1:
                    out.add(1 + max(a, b))
    return frozenset(out)


for h in range(5):
    assert min(n for n in range(13) if h in avl_heights(n)) == FIB[h + 3] - 1

ALT = ("Five binary trees in a row, labelled h = 0 to 4 with n = 1, 2, 4, 7 and 12 nodes. Each tree of height h "
       "at least 2 has a root whose left subtree is the tree of height h - 1 and whose right subtree is the tree of "
       "height h - 2.")

DX, DY, R = 0.2, 0.36, 0.07


def place(t, d, pts, rank):
    """In-order positions: x is the rank of the node in the in-order sequence."""
    if t is None:
        return None
    a = place(t[0], d + 1, pts, rank)
    p = (rank[0] * DX, -d * DY)
    rank[0] += 1
    b = place(t[1], d + 1, pts, rank)
    pts.append((p, a, b))
    return p


@figure("d12-dst-avl-fibonacci", size=(FULL, 2.0), alt=ALT)
def avl_fib(c):
    x0 = 0
    for h in range(5):
        pts = []
        root = place(T(h), 0, pts, [0])
        width = (size(T(h)) - 1) * DX
        shift = x0 - 0
        for p, a, b in pts:
            for q in (a, b):
                if q is not None:
                    c.segment((p[0] + shift, p[1]), (q[0] + shift, q[1]), color="muted", width=style.CTRL)
        for p, _, _ in pts:
            fill = tint("accent", 0.5) if p == root else "white"
            c.circle((p[0] + shift, p[1]), R, color="ink", width=style.CTRL, fill=fill)
        mid = x0 + width / 2
        c.label((mid, 0.25), rf"h = {h}", pos="above", size="footnotesize")
        c.label((mid, -4 * DY - 0.25), rf"n = {size(T(h))}", pos="below", size="footnotesize")
        x0 += width + 0.75
