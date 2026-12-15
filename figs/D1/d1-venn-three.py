"""D1, Chapter 5, fig:ie-venn-three. Three sets and the count of each region in the formula for |A u B u C|.

A point in exactly one of the sets is counted once by |A| + |B| + |C| and never by the other terms. A point in
exactly two sets is counted twice by the first sum and once by the pairs, so 2 - 1. A point in all three is counted
3 - 3 + 1 times. The method: for each of the seven regions, given by the sets that contain it, the program adds the
signs of the formula over the nonempty subsets of {A, B, C} that the region lies in, and checks that each total is 1.
"""

import math
from itertools import combinations

from mhb.figlib import WIDE, figure, style, tint

SETS = "ABC"
CENTRES = {"A": (-0.5, 0.3), "B": (0.5, 0.3), "C": (0.0, -0.55)}
R = 0.95


def terms(region):
    """The signed terms of the formula that count a point of the region: one for each nonempty J inside it."""
    out = []
    for j in range(1, 4):
        n = sum(1 for J in combinations(SETS, j) if set(J) <= set(region))
        if n:
            out.append((j, n))
    return out


def text(region):
    parts = [("-" if j % 2 == 0 else "+") + str(n) for j, n in terms(region)]
    s = "".join(parts)
    return s[1:] if s.startswith("+") else s


for k in range(1, 4):
    for region in combinations(SETS, k):
        assert sum((-1) ** (j - 1) * n for j, n in terms(region)) == 1
assert text("A") == "1" and text("AB") == "2-1" and text("ABC") == "3-3+1"


SPOTS = {"A": (-1.0, 0.6), "B": (1.0, 0.6), "C": (0.0, -1.1), "AB": (0.0, 0.78), "AC": (-0.62, -0.3),
         "BC": (0.62, -0.3), "ABC": (0.0, 0.03)}


def inside(p, s):
    cx, cy = CENTRES[s]
    return math.hypot(p[0] - cx, p[1] - cy) < R - 0.15


for region, p in SPOTS.items():
    assert all(inside(p, s) == (s in region) for s in SETS)


ALT = ("Three overlapping circles A, B and C. Each of the seven regions shows how often the formula counts its "
       "points: 1 in the parts inside one circle, 2 - 1 in the parts inside two circles, and 3 - 3 + 1 in the middle, "
       "inside all three.")


@figure("d1-venn-three", size=(WIDE, 2.3), alt=ALT)
def venn(c):
    for s in SETS:
        c.circle(CENTRES[s], R, color=None, fill=tint("accent", 0.55), opacity=0.35, layer=0)
    for s in SETS:
        c.circle(CENTRES[s], R, color="ink", width=style.VECTOR)
    for k in range(1, 4):
        for region in combinations(SETS, k):
            c.label(SPOTS["".join(region)], text("".join(region)), pos="center", size="footnotesize")
    c.label((-1.45, 1.05), "A", pos="center")
    c.label((1.45, 1.05), "B", pos="center")
    c.label((0.0, -1.68), "C", pos="center")
