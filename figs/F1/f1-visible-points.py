"""F1, Chapter 8, fig:visible-points. The integer points (x, y) with gcd(x, y) = 1.

Stand at the origin and look at the integer points with 1 <= x, y <= 12. The point (x, y) is in view exactly when no
other integer point lies on the segment from the origin to it, which happens exactly when gcd(x, y) = 1: if
d = gcd(x, y) > 1, then (x/d, y/d) blocks the view. The filled dots are the points in view; the ray through (6, 4)
first meets (3, 2). The method: the program marks a point when math.gcd is 1 and checks, for each point, that this
agrees with the test "no integer point strictly between the origin and it".
"""

import math

from mhb.figlib import figure

N = 12
PTS = [(x, y) for x in range(1, N + 1) for y in range(1, N + 1)]


def blocked(x, y):
    return any((x * t) % s == 0 and (y * t) % s == 0 for s in range(2, max(x, y) + 1) for t in range(1, s))


for x, y in PTS:
    assert (math.gcd(x, y) == 1) == (not blocked(x, y))
VISIBLE = [p for p in PTS if math.gcd(*p) == 1]
assert len(VISIBLE) == 91

ALT = ("A square of integer points from (1, 1) to (12, 12). The points with coprime coordinates are filled; the others "
       "are hollow. A ray from the origin through (6, 4) first meets the filled point (3, 2), which hides (6, 4) and "
       "(9, 6) and (12, 8).")


@figure("f1-visible-points", size=(2.7, 2.7), alt=ALT)
def visible(c):
    c.path([(0, 0), (N + 0.5, 0)], color="muted", width=0.4, arrow="->")
    c.path([(0, 0), (0, N + 0.5)], color="muted", width=0.4, arrow="->")
    c.path([(0, 0), (12.4, 12.4 * 2 / 3)], color="accent", width=0.8)
    for p in PTS:
        if math.gcd(*p) == 1:
            c.point(p, color="accent" if p == (3, 2) else "ink", r=2.2 if p == (3, 2) else 1.5)
        else:
            c.point(p, color="muted", hollow=True, r=1.3)
    c.point((0, 0), r=1.8)
    for k in (1, 6, 12):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3)
    c.label((3, 2), "(3, 2)", pos="below right", size="scriptsize", color="accent", gap=2)
