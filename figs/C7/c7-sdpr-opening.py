"""C7, Chapter 11, fig:sdpr-opening. Five people in a circle with a best split, and the same people as unit vectors.

The program checks by a search that 4 of the 5 pairs is the largest cut, that neighbors have an angle of 144 degrees, and
that the drawn line separates exactly four of the five pairs."""

import math
from itertools import product

from mhb.figlib import WIDE, figure

PAIRS = [(i, (i + 1) % 5) for i in range(5)]
SPLIT = [0, 1, 0, 1, 0]
CUT = [e for e in PAIRS if SPLIT[e[0]] != SPLIT[e[1]]]
assert len(CUT) == 4 == max(sum(s[i] != s[j] for i, j in PAIRS) for s in product((0, 1), repeat=5))
DEG = [90 + 144 * i for i in range(5)]
LINE = 36


def at(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


for i, j in PAIRS:
    a, b = at(DEG[i]), at(DEG[j])
    assert abs(a[0] * b[0] + a[1] * b[1] - math.cos(math.radians(144))) < 1e-12
SIDE = [math.sin(math.radians(d - LINE)) > 0 for d in DEG]
assert all(abs(math.sin(math.radians(d - LINE))) > 0.1 for d in DEG)
assert sum(SIDE[i] != SIDE[j] for i, j in PAIRS) == 4

ALT = ("Two panels. (a) Five numbered people on a circle. The people 1, 3 and 5 are circles and the people 2 and 4 are "
       "squares. Solid lines join 1 and 2, 2 and 3, 3 and 4, 4 and 5. A dashed line joins 5 and 1. (b) Five arrows of "
       "the same length from the center of a circle. The arrow 1 points up, and each next arrow is turned by 144 degrees "
       "to the left. A thin line through the center has the arrows 1 and 4 on one side and 2, 3 and 5 on the other side.")


@figure("c7-sdpr-opening", size=(WIDE, 2.3), panels=2, alt=ALT)
def opening(a, b):
    a.view(-1.35, 1.35, -1.3, 1.35)
    P = [at(90 - 72 * i) for i in range(5)]
    for i, j in PAIRS:
        a.segment(P[i], P[j], color="series1" if (i, j) in CUT else "ink", width=1.1,
                  dash="solid" if (i, j) in CUT else "dashed")
    for i, p in enumerate(P):
        if SPLIT[i] == 0:
            a.point(p, color="series1", r=4.2)
        else:
            h = 0.1
            a.polygon([(p[0] - h, p[1] - h), (p[0] + h, p[1] - h), (p[0] + h, p[1] + h), (p[0] - h, p[1] + h)],
                      fill="series2", color="series2", width=0.5)
        a.label((1.27 * p[0], 1.27 * p[1]), str(i + 1), pos="center")
    b.view(-1.35, 1.35, -1.3, 1.35)
    b.circle((0, 0), 1, color="light", width=0.6)
    b.segment(at(LINE, 1.3), at(LINE + 180, 1.3), color="muted", width=0.7)
    for i, d in enumerate(DEG):
        b.arrow((0, 0), at(d), color="series1" if SIDE[i] else "series2", width=1.1)
        b.label(at(d, 1.19), str(i + 1), pos="center")
    b.arc((0, 0), 0.3, 90, 234, color="ink", width=0.5)
    b.label(at(180, 0.36), r"144^\circ", pos="left", gap=1)
