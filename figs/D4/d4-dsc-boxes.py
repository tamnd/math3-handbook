"""D4, Chapter 10, fig:dsc-boxes. The boxes of the pigeonhole argument for two sets on ten points.

The points are 1, ..., 10, with S_1 = {1, ..., 6} and S_2 = {4, ..., 10}, so that the sets share the points 4, 5 and
6. Each of the 2^10 colorings x gives the point (x(S_1), x(S_2)) of the plane. With Delta = 5/2 the box of a sum v is
the integer b = floor(v/(2 Delta) + 1/2), so that the boxes are intervals of width 5 centered at the multiples of 5,
and no sum lies on the edge of a box. The program counts the colorings at each point and in each box; a dot has an
area in proportion to its count. It checks that there are 1024 colorings, that the largest box is (0, 0) with 460
colorings, and that two colorings in one box have set sums that differ by less than 2 Delta = 5.
"""

from collections import Counter
from math import floor, sqrt

from mhb.figlib import FULL, figure

N, DELTA = 10, 2.5
S1, S2 = range(0, 6), range(3, 10)


def box(v):
    return floor(v / (2 * DELTA) + 0.5)


POINTS, BOXES = Counter(), Counter()
MEMBERS = {}
for c in range(1 << N):
    x = [1 if c >> j & 1 else -1 for j in range(N)]
    p = (sum(x[j] for j in S1), sum(x[j] for j in S2))
    POINTS[p] += 1
    b = (box(p[0]), box(p[1]))
    BOXES[b] += 1
    MEMBERS.setdefault(b, []).append(p)
BIG, COUNT = BOXES.most_common(1)[0]
assert sum(POINTS.values()) == 1024
assert BIG == (0, 0) and COUNT == 460, (BIG, COUNT)
for ps in MEMBERS.values():
    assert max(p[0] for p in ps) - min(p[0] for p in ps) < 2 * DELTA
    assert max(p[1] for p in ps) - min(p[1] for p in ps) < 2 * DELTA
assert all(abs(v - round(v)) > 0.4 for v in (2.5, 7.5))

ALT = ("A plane with the sum over the first set across, from -6 to 6, and the sum over the second set up, from -7 to "
       "7. Dots stand at the points that some coloring reaches, larger where more colorings reach them. Gray lines "
       "at -7.5, -2.5, 2.5 and 7.5 in both directions cut the plane into boxes, and the central box is shaded; it "
       "holds 460 of the 1024 colorings.")


@figure("d4-dsc-boxes", size=(FULL, 2.9), alt=ALT)
def boxes(c):
    c.region([(-2.5, -2.5), (2.5, -2.5), (2.5, 2.5), (-2.5, 2.5)], color="accent", k=0.8)
    for t in (-7.5, -2.5, 2.5, 7.5):
        c.segment((t, -8.2), (t, 8.2), color="muted", width=0.5)
        c.segment((-8.2, t), (8.2, t), color="muted", width=0.5)
    for (u, v), k in POINTS.items():
        c.point((u, v), color="accent" if (box(u), box(v)) == BIG else "ink", r=0.5 + 0.55 * sqrt(k))
    for t in (-6, -4, -2, 0, 2, 4, 6):
        c.label((t, -8.2), str(t), pos="below", size="scriptsize")
    for t in (-7, -5, -3, -1, 1, 3, 5, 7):
        c.label((-8.2, t), str(t), pos="left", size="scriptsize")
    c.label((0, -9.4), r"\chi(S_1)", pos="below", size="footnotesize")
    c.label((-9.6, 0), r"\chi(S_2)", pos="left", size="footnotesize")
