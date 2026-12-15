"""D1, Chapter 2, fig:permutations-tree. The tree of the arrangements of the three letters a, b, c.

The root branches to the three first letters, each first letter to the two letters that remain, and each of these to
the last letter. The six leaves are the permutations, read from top to bottom in lexicographic order. The method: the
program builds the tree by recursion on the set of letters not yet used, and checks that the leaves are the 3! = 6
permutations of itertools, in the same order.
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import dots  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LETTERS = "abc"


def leaves(prefix, rest):
    if not rest:
        return [prefix]
    out = []
    for ch in rest:
        out += leaves(prefix + ch, rest.replace(ch, ""))
    return out


LEAVES = leaves("", LETTERS)
assert LEAVES == ["".join(p) for p in permutations(LETTERS)]
assert len(LEAVES) == 3 * 2 * 1 and LEAVES == sorted(LEAVES)

ALT = ("A tree drawn from left to right. The root has three branches to the first letters a, b, c. Each of these "
       "has two branches to the letters that remain, and each of those one branch to the last letter. The six "
       "leaves on the right read abc, acb, bac, bca, cab, cba from top to bottom. Under the levels: 3 options, "
       "2 options, 1 option, 6 permutations.")

GAP = 0.36          # between two leaves
XS = [0.0, 1.0, 2.0, 3.0]


@figure("d1-permutations-tree", size=(WIDE, 2.6), alt=ALT)
def tree(c):
    y_leaf = {w: GAP * (len(LEAVES) - 1) / 2 - GAP * k for k, w in enumerate(LEAVES)}
    pos = {w: (XS[3], y) for w, y in y_leaf.items()}
    for depth in (2, 1, 0):
        for p in sorted({w[:depth] for w in LEAVES}):
            kids = [q for q in pos if len(q) == depth + 1 and q.startswith(p)]
            pos[p] = (XS[depth], sum(pos[q][1] for q in kids) / len(kids))
    for p, (x, y) in pos.items():
        if p:
            parent = pos[p[:-1]]
            c.segment(parent, (x, y), color="accent" if len(p) == 1 else "ink", width=1.0)
    c.point(pos[""], r=2.0)
    for p in pos:
        if 1 <= len(p) <= 2:
            dots(c, [pos[p]], [r"\mathit{" + p[-1] + "}"], side="above")
    dots(c, [pos[w] for w in LEAVES], [r"\mathit{" + w + "}" for w in LEAVES], side="right")
    yb = min(y_leaf.values()) - 0.4
    for x, t in zip((0.5, 1.5, 2.5), ("3 options", "2 options", "1 option")):
        c.text((x, yb), t, pos="center")
    c.text((XS[3] + 0.35, yb), "6 leaves", pos="center")
