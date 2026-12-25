"""F9, Chapter 6, fig:cnch-triangles. Seven pairs with three disjoint ones, and six pairs without a Delta-system."""

from itertools import combinations

from mhb.figlib import FULL, figure

LEFT = {"a": (0, 0), "b": (1.6, 0), "c": (0.8, 1.4), "d": (2.5, 0), "e": (3.9, 0), "f": (3.9, 1.4), "g": (2.5, 1.4)}
PAIRS = ["ab", "bc", "ca", "de", "ef", "fg", "gd"]
THICK = ["bc", "de", "fg"]
RIGHT = {"a": (6.2, 0), "b": (7.8, 0), "c": (7.0, 1.4), "d": (8.6, 0), "e": (10.2, 0), "f": (9.4, 1.4)}
SIX = ["ab", "bc", "ca", "de", "ef", "fd"]


def delta(x, y, z):
    x, y, z = set(x), set(y), set(z)
    return x & y == x & z == y & z


assert len(PAIRS) == 7 and all(not set(x) & set(y) for x, y in combinations(THICK, 2))
assert len(SIX) == 6 and not any(delta(*t) for t in combinations(SIX, 3))
assert all(sum(p in s for s in fam) <= 2 for fam in (PAIRS, SIX) for p in "abcdefg")

ALT = ("Two drawings of points and edges. Left, a triangle and a square with separate points, seven edges in all. "
       "One edge of the triangle and two opposite edges of the square are thick, and no two of these three edges "
       "have a common point. Right, two separate triangles, six edges in all, none of them thick.")


@figure("f9-cnch-triangles", size=(FULL * 0.95, 1.5), alt=ALT)
def triangles(c):
    for pos, pairs in ((LEFT, PAIRS), (RIGHT, SIX)):
        for s in pairs:
            thick = pairs is PAIRS and s in THICK
            c.segment(pos[s[0]], pos[s[1]], color="accent" if thick else "ink", width=2.4 if thick else 0.8)
        for p in pos.values():
            c.point(p, r=2.4)
    c.text((1.95, -0.5), "seven pairs", pos="center", size="footnotesize")
    c.text((8.2, -0.5), "six pairs", pos="center", size="footnotesize")
