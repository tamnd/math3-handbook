"""F8, Chapter 2, fig:cpct-slope. The positive elements of Z^2 for the order given by m sqrt(2) + n.

The program decides the sign of m sqrt(2) + n with integers only. It checks on the 63 points that the positive
elements are closed under sums, that exactly one of p, -p is positive for p not 0, and that only 0 is on the line.
"""

from math import sqrt

from mhb.figlib import FULL, figure, tint

PTS = [(m, n) for m in range(-4, 5) for n in range(-3, 4)]


def sign(m, n):
    """The sign of m sqrt(2) + n, exact."""
    if m >= 0 and n >= 0:
        return int((m, n) != (0, 0))
    if m <= 0 and n <= 0:
        return -1
    big = 2 * m * m - n * n
    return (1 if big > 0 else -1) if m > 0 else (-1 if big > 0 else 1)


assert len(PTS) == 63
assert all((sign(m, n) > 0) == (m * sqrt(2) + n > 1e-12) for m, n in PTS)
assert [p for p in PTS if sign(*p) == 0] == [(0, 0)]
POSITIVE = [p for p in PTS if sign(*p) > 0]
assert len(POSITIVE) == 31 and all(sign(-m, -n) < 0 for m, n in POSITIVE)
assert all(sign(p[0] + q[0], p[1] + q[1]) > 0 for p in POSITIVE for q in POSITIVE)

ALT = ("A grid of 9 by 7 points around the origin and a steep line through the origin that falls from the upper left "
       "to the lower right. All points on the right side of the line are filled, all points on the left side are empty "
       "circles. No other point is on the line.")


@figure("f8-cpct-slope", size=(FULL * 0.7, 2.7), alt=ALT)
def slope(c):
    t = 3.55
    s = t / sqrt(2)
    pale = tint("accent", 0.9)
    c.polygon([(-s, t), (4.45, t), (4.45, -t), (s, -t)], fill=pale, color=pale, width=0.1)
    c.segment((-s, t), (s, -t), color="accent", width=1.0)
    for p in PTS:
        if p == (0, 0):
            c.point(p, r=2.2, color="accent")
        elif sign(*p) > 0:
            c.point(p, r=2.0)
        else:
            c.point(p, r=2.0, hollow=True)
    c.label((0, 0), "0", pos="below left", size="small", gap=3, color="accent")
    c.label((1, 0), "(1,0)", pos="below right", size="scriptsize", gap=2)
    c.label((0, 1), "(0,1)", pos="above right", size="scriptsize", gap=2)
