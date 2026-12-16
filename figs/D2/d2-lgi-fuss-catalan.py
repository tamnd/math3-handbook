"""D2, Chapter 12, fig:lgi-fuss-catalan. The 12 ternary trees with three internal nodes, in four groups.

The method: the program generates the ternary trees with n internal nodes recursively (a leaf, or a node with three
subtrees whose internal nodes add up to n - 1), checks the counts 1, 1, 3, 12 of def:lgi-fuss-catalan for n = 0 to
3, and checks that each tree with three internal nodes has 7 leaves. It sorts the 12 trees by the subtrees of the root
that hold the other two internal nodes: both in the left, the middle or the right subtree, or one in each of two
subtrees, and checks that each group has 3 trees. Internal nodes are filled and leaves hollow; each group has a colour.
"""

from math import comb

from mhb.figlib import FULL, figure, style

LEAF = None


def trees(n):
    if n == 0:
        return [LEAF]
    out = []
    for a in range(n):
        for b in range(n - a):
            cc = n - 1 - a - b
            for x in trees(a):
                for y in trees(b):
                    for z in trees(cc):
                        out.append((x, y, z))
    return out


def internal(t):
    return 0 if t is LEAF else 1 + sum(internal(s) for s in t)


def leaves(t):
    return 1 if t is LEAF else sum(leaves(s) for s in t)


assert [len(trees(n)) for n in range(4)] == [comb(3 * n, n) // (2 * n + 1) for n in range(4)] == [1, 1, 3, 12]
T3 = trees(3)
assert all(leaves(t) == 7 for t in T3)


def group(t):
    sizes = [internal(s) for s in t]
    return sizes.index(2) if 2 in sizes else 3


GROUPS = [[t for t in T3 if group(t) == g] for g in range(4)]
assert [len(g) for g in GROUPS] == [3, 3, 3, 3]
COLS = ["series1", "series2", "series3", "series4"]


def layout(t):
    pos, edges, nxt = [], [], [0.0]

    def place(s, d):
        if s is LEAF:
            pos.append((nxt[0], -d, False))
            nxt[0] += 1
            return len(pos) - 1
        ids = [place(u, d + 1) for u in s]
        pos.append((sum(pos[i][0] for i in ids) / 3, -d, True))
        me = len(pos) - 1
        edges.extend((me, i) for i in ids)
        return me

    place(t, 0)
    return pos, edges


ALT = ("Twelve small ternary trees in two rows of six, each with three filled internal nodes and seven hollow leaves. "
       "The first three are blue and have the two other internal nodes in the left subtree of the root, the next three "
       "are orange with them in the middle subtree, then three green with them in the right subtree, and the last three "
       "purple have one internal node in each of two subtrees of the root.")


@figure("d2-lgi-fuss-catalan", size=(FULL, 2.3), alt=ALT)
def fuss(c):
    k = 0
    for g, ts in enumerate(GROUPS):
        col = COLS[g]
        for t in ts:
            pos, edges = layout(t)
            ox, oy = (k % 6) * 0.9, -(k // 6) * 1.25
            sx, sy = 0.12, 0.3
            for a, b in edges:
                c.segment((ox + pos[a][0] * sx, oy + pos[a][1] * sy), (ox + pos[b][0] * sx, oy + pos[b][1] * sy),
                          color=col, width=style.VECTOR)
            for x, y, inner in pos:
                c.circle((ox + x * sx, oy + y * sy), 0.045, color=col, width=style.CTRL,
                         fill=col if inner else "white")
            k += 1
