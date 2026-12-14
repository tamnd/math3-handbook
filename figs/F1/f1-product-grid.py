"""F1, Chapter 4, fig:product-grid. The Cartesian product A x B of A = {1, 2, 3} and B = {p, q} as a grid of pairs.

The elements of A stand on the horizontal axis and those of B on the vertical axis. Each dot is one pair (a, b). The
row of the pairs with second entry q is shaded. The method: the program forms the product as a list, checks that it
has 3 * 2 = 6 pairs, all different, and puts the pair (a, b) at the place (index of a, index of b).
"""

import itertools

from mhb.figlib import figure, style

A = [1, 2, 3]
B = ["p", "q"]
PAIRS = list(itertools.product(A, B))
assert len(PAIRS) == len(set(PAIRS)) == len(A) * len(B) == 6

ALT = ("A grid of six dots in three columns and two rows. Below the columns stand 1, 2 and 3, and to the left of the "
       "rows stand p and q. Each dot carries its pair, from (1, p) to (3, q). The row of q is shaded.")


@figure("f1-product-grid", size=(3.0, 1.75), alt=ALT)
def grid(c):
    X = {a: 1.0 * (i + 1) for i, a in enumerate(A)}
    Y = {b: 0.75 * (j + 1) for j, b in enumerate(B)}
    c.region([(0.6, Y["q"] - 0.22), (3.45, Y["q"] - 0.22), (3.45, Y["q"] + 0.22), (0.6, Y["q"] + 0.22)], k=0.85)
    c.segment((0.3, 0.3), (3.6, 0.3), color="muted", width=style.AXIS)
    c.segment((0.3, 0.3), (0.3, 2.0), color="muted", width=style.AXIS)
    for a in A:
        c.helper((X[a], 0.3), (X[a], Y["q"]))
        c.label((X[a], 0.3), str(a), pos="below")
    for b in B:
        c.label((0.3, Y[b]), b, pos="left")
    for a, b in PAIRS:
        c.point((X[a], Y[b]), r=1.8)
        c.label((X[a] + 0.04, Y[b]), f"({a},{b})", pos="above right", gap=1.2)
    c.label((3.6, 0.3), "A", pos="right")
    c.label((0.3, 2.0), "B", pos="above")
