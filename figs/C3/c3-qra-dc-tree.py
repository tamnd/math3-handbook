"""C3, Chapter 7, fig:qra-dc-tree. The tree of splittings of divide and conquer for n = 16: each node of size m > 1
splits into two of size m / 2 by a rank-one change. Merging at a node of size m with eigenvectors costs about m^3
flops (the product of the block diagonal eigenvector matrix with the m by m eigenvectors of the rank-one problem).
The program builds the tree by the same split as hqr.DivideConquer (m / 2 rounded down on the left) and checks the
31 nodes, 16 leaves and the total merge cost 4096 + 1024 + 256 + 64 = 5440, which is (4/3) 16^3 (1 - 4^-4)."""

from mhb.figlib import WIDE, figure

N = 16
LEVELS = [[(0, N)]]
while any(m > 1 for _, m in LEVELS[-1]):
    nxt = []
    for s, m in LEVELS[-1]:
        if m > 1:
            nxt += [(s, m // 2), (s + m // 2, m - m // 2)]
    LEVELS.append(nxt)
NODES = sum(len(lv) for lv in LEVELS)
COST = [sum(m ** 3 for _, m in lv if m > 1) for lv in LEVELS]
assert NODES == 31 and len(LEVELS[-1]) == 16 and COST == [4096, 1024, 256, 64, 0]
assert sum(COST) == 5440 and abs(sum(COST) - 4 / 3 * N ** 3 * (1 - 4 ** -4)) < 1e-9

ALT = ("A binary tree of five levels. The root is a box labelled 16, its two children are boxes labelled 8, then "
       "four boxes of 4, eight of 2 and sixteen of 1. At the right of each level is its merge cost: n cubed, n "
       "cubed over 4, over 16 and over 64, and 0 for the leaves.")
LAB = ["n^3", "n^3/4", "n^3/16", "n^3/64", "0"]


@figure("c3-qra-dc-tree", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def tree(c):
    y = {k: -1.0 * k for k in range(len(LEVELS))}
    for k, lv in enumerate(LEVELS):
        for s, m in lv:
            x = s + m / 2
            if k + 1 < len(LEVELS):
                for s2, m2 in LEVELS[k + 1]:
                    if s <= s2 < s + m:
                        c.segment((x, y[k] - 0.22), (s2 + m2 / 2, y[k + 1] + 0.22), color="muted", width=0.5)
            w = min(0.42 * m, 1.6) if m > 1 else 0.38
            c.rounded_rect(x - w, y[k] - 0.22, x + w, y[k] + 0.22, 0.08, color="accent" if k == 0 else "ink",
                           width=0.6)
            c.label((x, y[k]), str(m), pos="center", size="scriptsize", gap=0)
        c.label((17.2, y[k]), LAB[k], pos="right", size="scriptsize", gap=0)
