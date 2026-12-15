"""S21, Chapter 5, fig:bnt-tree (01-bnt-expand.md).

The tree of choices for (a + b)(a + b)(a + b): from each bracket we take a or b. The eight leaves are the eight
strings of length 3, and each string gives one product. The strings with k letters b give a^(3-k) b^k, and there
are 1, 3, 3 and 1 of them.
"""
from itertools import product

from mhb.figlib import WIDE, figure

leaves = ["".join(p) for p in product("ab", repeat=3)]
assert len(leaves) == 8 and [sum(s.count("b") == k for s in leaves) for k in range(4)] == [1, 3, 3, 1]


def mono(s: str) -> str:
    i, j = s.count("a"), s.count("b")
    part = lambda v, e: "" if e == 0 else (v if e == 1 else f"{v}^{e}")
    return part("a", i) + part("b", j)


@figure("s21-bnt-tree", size=(WIDE, 2.6), alt="A tree that starts at one point on the left and splits three times, once for each bracket. The upper branch of each split is labelled a and the lower branch b. The eight ends on the right are labelled with the strings aaa, aab, aba, abb, baa, bab, bba and bbb, and next to each string is its product: a cubed; a squared b three times; a b squared three times; and b cubed.")
def tree(c):
    dx, top = 1.4, 3.5
    nodes = {(): (0.0, 0.0)}
    for level in range(1, 4):
        for p in product("ab", repeat=level):
            parent = nodes[p[:-1]]
            idx = int("".join("0" if ch == "a" else "1" for ch in p), 2)
            pt = (level * dx, top - (7.0 / 2 ** level) * (idx + 0.5))
            nodes[p] = pt
            c.segment(parent, pt, color="ink")
            mid = ((parent[0] + pt[0]) / 2, (parent[1] + pt[1]) / 2)
            c.label(mid, p[-1], pos="above" if p[-1] == "a" else "below", size="small", color="accent")
    for p in product("ab", repeat=3):
        x, yy = nodes[p]
        s = "".join(p)
        c.point((x, yy))
        c.label((x + 0.2, yy), s, pos="right", size="small")
        c.label((x + 1.5, yy), mono(s), pos="right", size="small")
