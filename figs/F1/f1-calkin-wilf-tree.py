"""F1, Chapter 10, fig:calkin-wilf-tree. The first four levels of the Calkin-Wilf tree.

The root is 1/1, and a/b has the left child a/(a + b) and the right child (a + b)/b. Level k has 2^k nodes, placed
evenly across the width. The method: the program builds the tree by the rule, checks that the levels read from left
to right begin 1/1, 1/2, 2/1, 1/3, 3/2, 2/3, 3/1, 1/4, 4/3, 3/5 (the list of the text and of the Go tests), that each
fraction is in lowest terms, and that no fraction repeats.
"""

from math import gcd

from mhb.figlib import FULL, figure, style

LEVELS = 4
levels = [[(1, 1)]]
for _ in range(LEVELS - 1):
    nxt = []
    for a, b in levels[-1]:
        nxt += [(a, a + b), (a + b, b)]
    levels.append(nxt)
flat = [f for lev in levels for f in lev]
assert [f"{a}/{b}" for a, b in flat[:10]] == "1/1 1/2 2/1 1/3 3/2 2/3 3/1 1/4 4/3 3/5".split()
assert all(gcd(a, b) == 1 for a, b in flat) and len(set(flat)) == len(flat)

ALT = ("A binary tree with four levels. The root is 1/1. Its children are 1/2 and 2/1. The next level is 1/3, 3/2, "
       "2/3, 3/1, and the last level is 1/4, 4/3, 3/5, 5/2, 2/5, 5/3, 3/4, 4/1.")

W, H = 5.0, 0.62


def place(k, i):
    n = 2 ** k
    return ((i + 0.5) * W / n, -k * H)


@figure("f1-calkin-wilf-tree", size=(FULL, 1.95), alt=ALT)
def tree(c):
    for k in range(LEVELS - 1):
        for i, (a, b) in enumerate(levels[k]):
            x, y = place(k, i)
            for j in (0, 1):
                cx, cy = place(k + 1, 2 * i + j)
                c.segment((x + (cx - x) * 0.14, y - 0.14 * H), (cx - (cx - x) * 0.14, cy + 0.14 * H),
                          color="muted", width=style.CONSTR)
    for k, lev in enumerate(levels):
        for i, (a, b) in enumerate(lev):
            c.label(place(k, i), rf"\tfrac{{{a}}}{{{b}}}", pos="center", color="accent" if k == 0 else "ink")
