"""A6, Chapter 9, fig:flen-jordan-holder. Two composition series of Z/60 and the matching of their factors.

Left: Z/60 > (2) > (4) > (12) > 0. Right: Z/60 > (5) > (15) > (30) > 0. Each subgroup has its order in the muted
colour, and each step its factor Z/p. Lines in the middle join the factors that match. The program computes the
orders and the factors and checks that the two lists of factors are permutations of each other.
"""

from mhb.figlib import FULL, figure

N = 60
LEFT = [1, 2, 4, 12, 60]
RIGHT = [1, 5, 15, 30, 60]
FL = [b // a for a, b in zip(LEFT, LEFT[1:])]
FR = [b // a for a, b in zip(RIGHT, RIGHT[1:])]
assert FL == [2, 2, 3, 5] and FR == [5, 3, 2, 2]
assert sorted(FL) == sorted(FR)
MATCH = []
used = set()
for i, p in enumerate(FL):
    j = next(j for j, q in enumerate(FR) if q == p and j not in used)
    used.add(j)
    MATCH.append((i, j))
assert MATCH == [(0, 2), (1, 3), (2, 1), (3, 0)]

ALT = ("Two columns. Left: Z mod 60 of order 60, the subgroup of 2 of order 30, of 4 of order 15, of 12 of order 5, "
       "and 0, with the factors Z mod 2, Z mod 2, Z mod 3, Z mod 5 on the steps. Right: Z mod 60, the subgroups of "
       "5, 15 and 30 of orders 12, 4 and 2, and 0, with the factors Z mod 5, Z mod 3, Z mod 2, Z mod 2. Lines in the "
       "middle join the equal factors.")

DY, XL, XR = 0.55, 0.0, 3.6


def name(d):
    return r"\mathbb{Z}/60" if d == 1 else ("0" if d == N else f"({d})")


@figure("a6-flen-jordan-holder", size=(FULL, 2.6), alt=ALT)
def jordan_holder(c):
    for x, series, fac, side in ((XL, LEFT, FL, 1), (XR, RIGHT, FR, -1)):
        for i, d in enumerate(series):
            y = -DY * i
            c.label((x, y), name(d), pos="center", size="footnotesize")
            c.label((x - side * 0.55, y), str(N // d), pos="left" if side > 0 else "right", size="footnotesize",
                    color="muted")
        for i, p in enumerate(fac):
            y = -DY * (i + 0.5)
            c.path([(x, y + DY / 2 - 0.15), (x, y - DY / 2 + 0.15)], color="muted", width=0.6)
            c.label((x + side * 0.12, y), rf"\mathbb{{Z}}/{p}", pos="right" if side > 0 else "left",
                    size="footnotesize", color="accent")
    for i, j in MATCH:
        c.path([(XL + 0.95, -DY * (i + 0.5)), (XR - 0.95, -DY * (j + 0.5))], color="accent", width=0.5,
               dash="dashed")
