"""D1, Chapter 1, fig:product-tree. The tree of choices for an outfit of a shirt and a pair of trousers.

The root branches to the three shirts s_1, s_2, s_3, and each shirt branches to the two trousers t_1, t_2. The six
leaves are the outfits, in three groups of two. The method: the program builds the leaves as the pairs of the
Cartesian product, in the order of the tree, and checks that there are 3 * 2 of them, each pair once, and that each
group under a shirt has the same size.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import dots  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

SHIRTS = ["s_1", "s_2", "s_3"]
TROUSERS = ["t_1", "t_2"]
LEAVES = list(product(SHIRTS, TROUSERS))
assert len(LEAVES) == len(SHIRTS) * len(TROUSERS) == 6
assert len(set(LEAVES)) == 6
assert all(sum(1 for s, _ in LEAVES if s == x) == len(TROUSERS) for x in SHIRTS)

ALT = ("A tree drawn from left to right. The root on the left has three branches to the shirts s1, s2, s3. Each "
       "shirt has two branches to the trousers t1 and t2. The six leaves on the right are labelled s1 t1, s1 t2, "
       "s2 t1, s2 t2, s3 t1, s3 t2, and a light box groups the two leaves of each shirt.")

GAP = 0.42          # between two leaves


@figure("d1-product-tree", size=(WIDE, 2.5), alt=ALT)
def tree(c):
    xr, xs, xl = 0.0, 1.5, 3.0
    ys_leaf = [GAP * (len(LEAVES) - 1) / 2 - GAP * k - 0.12 * (k // 2) + 0.12 for k in range(len(LEAVES))]
    leaf = {pair: (xl, y) for pair, y in zip(LEAVES, ys_leaf)}
    shirt = {s: (xs, (leaf[(s, TROUSERS[0])][1] + leaf[(s, TROUSERS[1])][1]) / 2) for s in SHIRTS}
    root = (xr, sum(p[1] for p in shirt.values()) / len(SHIRTS))
    for s in SHIRTS:
        ya, yb = leaf[(s, TROUSERS[0])][1], leaf[(s, TROUSERS[1])][1]
        c.rounded_rect(xl - 0.12, yb - 0.16, xl + 0.95, ya + 0.16, 0.08, color=None, fill=tint("accent", 0.85))
    for s in SHIRTS:
        c.segment(root, shirt[s], color="ink")
        for t in TROUSERS:
            c.segment(shirt[s], leaf[(s, t)], color="accent", width=1.0)
    c.point(root, r=2.0)
    for s, side in zip(SHIRTS, ("above", "above", "below")):
        dots(c, [shirt[s]], [s], side=side)
    dots(c, [leaf[p] for p in LEAVES], [p[0] + p[1] for p in LEAVES], side="right")
    yb = min(ys_leaf) - 0.42
    c.text(((xr + xs) / 2, yb), "3 shirts", pos="center")
    c.text(((xs + xl) / 2, yb), "2 trousers each", pos="center")
    c.text((xl + 0.4, yb), "6 outfits", pos="center")
