"""A15, Chapter 7, fig:gfit-totals. The six totals of the points 1 to 6, each one five synthemes in five line styles.

The program finds all totals and the pairs that the transposition (1 2) exchanges."""

from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure

DUADS = [frozenset(d) for d in combinations(range(1, 7), 2)]
SYNTHEMES = [frozenset(s) for s in combinations(DUADS, 3) if len(frozenset().union(*s)) == 6]
TOTALS = [frozenset(t) for t in combinations(SYNTHEMES, 5) if len(frozenset().union(*t)) == 15]
assert (len(DUADS), len(SYNTHEMES), len(TOTALS)) == (15, 15, 6)


def order(total):
    """The synthemes of a total, by the partner of 1, as sorted pairs."""
    return sorted(sorted(tuple(sorted(d)) for d in s) for s in total)


def swap(total):
    f = {1: 2, 2: 1}
    return frozenset(frozenset(frozenset(f.get(x, x) for x in d) for d in s) for s in total)


LIST = sorted(TOTALS, key=order)
assert order(LIST[0]) == [[(1, 2), (3, 4), (5, 6)], [(1, 3), (2, 5), (4, 6)], [(1, 4), (2, 6), (3, 5)],
                          [(1, 5), (2, 4), (3, 6)], [(1, 6), (2, 3), (4, 5)]]
for k in (0, 2, 4):
    assert swap(LIST[k]) == LIST[k + 1] and order(LIST[k])[0] == order(LIST[k + 1])[0]

AT = {i: (cos(pi / 2 - (i - 1) * pi / 3), sin(pi / 2 - (i - 1) * pi / 3)) for i in range(1, 7)}
SIDE = {i: 90 - 60 * (i - 1) for i in AT}
STYLES = [("accent", 2.6, "solid"), ("ink", 0.8, "solid"), ("muted", 1.6, "solid"), ("ink", 1.2, "dotted"),
          ("ink", 1.0, "dashed")]
ALT = ("Six panels in two rows of three. Each one shows the points 1 to 6 as the corners of a regular hexagon, with 1 at the top "
       "and the numbers clockwise, and all 15 lines between them. Three lines without a common end have the same style, and there "
       "are five styles. The thick lines are 12, 34, 56 in the first column, 12, 35, 46 in the second and 12, 36, 45 in the "
       "third. The other lines have different partners in the two panels of a column.")


@figure("a15-gfit-totals", size=(FULL, 3.6), panels=6, cols=3, alt=ALT)
def totals(*cs):
    for k, c in enumerate(cs):
        col, row = k % 3, k // 3
        n = 2 * col + row
        for s, (color, width, dash) in zip(order(LIST[n]), STYLES):
            for d in s:
                c.segment(AT[d[0]], AT[d[1]], color=color, width=width, dash=dash)
        for i, p in AT.items():
            c.point(p, str(i), pos=SIDE[i], r=2.0, size="footnotesize")
        c.caption = f"$X_{n + 1}$"
