"""D1, Chapter 6, fig:rec-lines. One, two, three and four lines in general position cut the plane into 2, 4, 7 and 11
regions.

Each panel shows a square window on the plane with the lines and their crossing points. The method: the program
fixes four lines by two points each, checks that no two are parallel, that no three pass through one point, and
that all six crossing points lie inside the window, so that the window shows every region. It then counts the
regions inside the window by Euler's formula for the plane graph that the lines and the edge of the window make,
and checks the count 1 + n + n(n - 1)/2 of the text.
"""

from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import WIDE, figure, style

LINES = [((Q(0), Q(95, 100)), (Q(1), Q(45, 100))),
         ((Q(3, 10), Q(0)), (Q(95, 100), Q(1))),
         ((Q(15, 100), Q(1)), (Q(55, 100), Q(0))),
         ((Q(1), Q(95, 100)), (Q(0), Q(5, 10)))]


def meet(l1, l2):
    """The crossing point of two lines, or None when they are parallel."""
    (p, q), (r, s) = l1, l2
    d1 = (q[0] - p[0], q[1] - p[1])
    d2 = (s[0] - r[0], s[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if den == 0:
        return None
    t = ((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0]) / den
    return (p[0] + t * d1[0], p[1] + t * d1[1])


def regions(lines):
    """The regions inside the unit square, by V - E + F = 2 for the plane graph of the lines and the square."""
    n = len(lines)
    cross = [meet(a, b) for a, b in combinations(lines, 2)]
    inner = len(cross)
    v = 4 + 2 * n + inner                       # corners, ends of the lines on the edge, crossings
    e = (4 + 2 * n) + sum(1 + sum(1 for a in lines if a is not l and meet(a, l) is not None) for l in lines)
    return e - v + 1                            # F - 1, without the outer face


for a, b in combinations(LINES, 2):
    p = meet(a, b)
    assert p is not None and 0 < p[0] < 1 and 0 < p[1] < 1
for a, b, d in combinations(LINES, 3):
    assert len({meet(a, b), meet(a, d), meet(b, d)}) == 3
COUNTS = [regions(LINES[:n]) for n in range(1, 5)]
assert COUNTS == [1 + n + n * (n - 1) // 2 for n in range(1, 5)] == [2, 4, 7, 11]

GAP = 1.22

ALT = ("Four square windows in a row. The first has one line and 2 regions, the second two crossing lines and 4 "
       "regions, the third three lines with three crossing points and 7 regions, the fourth four lines with six "
       "crossing points and 11 regions.")


@figure("d1-lines-regions", size=(WIDE, 1.35), aspect="equal", alt=ALT)
def lines(c):
    for n in range(1, 5):
        x0 = (n - 1) * GAP
        c.polygon([(x0, 0), (x0 + 1, 0), (x0 + 1, 1), (x0, 1)], color="muted", width=style.CTRL)
        for (p, q) in LINES[:n]:
            c.segment((x0 + float(p[0]), float(p[1])), (x0 + float(q[0]), float(q[1])), color="accent",
                      width=style.VECTOR)
        for a, b in combinations(LINES[:n], 2):
            p = meet(a, b)
            c.point((x0 + float(p[0]), float(p[1])), r=1.3)
        c.label((x0 + 0.5, -0.12), rf"n = {n},\ {COUNTS[n - 1]}\ \text{{regions}}", pos="center",
                size="footnotesize")
