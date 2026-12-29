"""D13, Chapter 8, fig:mtd-vamos. The Vamos matroid on the pairs aa', bb', cc', dd'. Checked: the family H of the
five sets aa'bb', aa'cc', aa'dd', bb'cc', bb'dd' has pairwise intersections of at most 2 elements; the sets with at
most 3 elements and the sets of 4 elements outside H obey the augmentation law (all pairs tested); there are 65
bases and 41 circuits (5 of size 4 and 36 of size 5); cc'dd' is a base; in the picture no point lies inside the
shaded quadrilateral of a set of H that it does not belong to."""

import math
from itertools import combinations

from mhb.figlib import figure

E = ["a", "a'", "b", "b'", "c", "c'", "d", "d'"]
PAIR = {"a": ["a", "a'"], "b": ["b", "b'"], "c": ["c", "c'"], "d": ["d", "d'"]}
HSETS = [frozenset(PAIR[x] + PAIR[y]) for x, y in (("a", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"))]
assert all(len(A & B) <= 2 for A, B in combinations(HSETS, 2))


def indep(S):
    return len(S) <= 3 or (len(S) == 4 and frozenset(S) not in HSETS)


IND = [frozenset(S) for k in range(5) for S in combinations(E, k) if indep(S)]
INDSET = set(IND)
for I in IND:
    for J in IND:
        if len(I) < len(J):
            assert any(I | {x} in INDSET for x in J - I)
BASES = [S for S in IND if len(S) == 4]
DEP = [frozenset(S) for k in range(9) for S in combinations(E, k) if frozenset(S) not in INDSET]
CIRC = [D for D in DEP if all(D - {x} in INDSET for x in D)]
assert len(BASES) == 65 and len(CIRC) == 41
assert sum(len(C) == 4 for C in CIRC) == 5 and sum(len(C) == 5 for C in CIRC) == 36
assert frozenset(PAIR["c"] + PAIR["d"]) in INDSET

AT = {"a": (-1.0, 0.25), "a'": (-1.0, -0.25), "b": (-0.25, 1.0), "b'": (0.25, 1.0),
      "c": (1.0, 0.25), "c'": (1.0, -0.25), "d": (-0.25, -1.0), "d'": (0.25, -1.0)}
POS = {"a": "left", "a'": "left", "b": "above", "b'": "above", "c": "right", "c'": "right", "d": "below",
       "d'": "below"}
NAME = {"a": "a", "a'": "a'", "b": "b", "b'": "b'", "c": "c", "c'": "c'", "d": "d", "d'": "d'"}


def hull(S):
    cx = sum(AT[x][0] for x in S) / len(S)
    cy = sum(AT[x][1] for x in S) / len(S)
    return sorted((AT[x] for x in S), key=lambda p: math.atan2(p[1] - cy, p[0] - cx))


def inside(p, poly):
    sign = None
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        s = (x1 - x0) * (p[1] - y0) - (y1 - y0) * (p[0] - x0)
        if abs(s) < 1e-12:
            return True
        if sign is None:
            sign = s > 0
        elif sign != (s > 0):
            return False
    return True


for S in HSETS:
    assert not any(inside(AT[x], hull(S)) for x in E if x not in S)

PANELS = [(S, False) for S in HSETS] + [(frozenset(PAIR["c"] + PAIR["d"]), True)]
CAPS = ["aa'bb'", "aa'cc'", "aa'dd'", "bb'cc'", "bb'dd'", "cc'dd'"]

ALT = ("Six panels in two rows of three. Each shows the same eight points: a and a' at the left, b and b' at the "
       "top, c and c' at the right, d and d' at the bottom, the two points of each pair close together. In the first "
       "five panels a quadrilateral with corners at two pairs is shaded: aa'bb' (upper left), aa'cc' (a horizontal "
       "band across the middle), aa'dd' (lower left), bb'cc' (upper right) and bb'dd' (a vertical band). In the "
       "sixth panel the quadrilateral cc'dd' at the lower right is only outlined with a dashed line.")


@figure("d13-mtd-vamos", size=(4.4, 3.2), panels=6, cols=3, aspect="equal", alt=ALT)
def vamos(*cs):
    for c, (S, dashed), cap in zip(cs, PANELS, CAPS):
        poly = hull(S)
        if dashed:
            c.polygon(poly, color="muted", width=0.9, dash="dashed")
        else:
            c.region(poly, color="accent", k=0.7, edge="accent", width=0.9)
        for x in E:
            c.point(AT[x], label=NAME[x], pos=POS[x], r=1.8, size="footnotesize",
                    color="accent" if x in S and not dashed else "ink", lcolor="ink")
        c.caption = f"${cap}$"
