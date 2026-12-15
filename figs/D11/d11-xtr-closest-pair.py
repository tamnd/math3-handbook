"""D11, Chapter 4, fig:xtr-closest-pair. Seven people in a field, each throwing a pie at the nearest person.

All 21 distances between the seven points are different. The method: the program checks that the distances are
distinct, finds the nearest neighbour of each point, and checks that the two points of the closest pair throw at
each other, that the three points 2, 5 and 6 (counting from 0) are hit by no pie, and that no point is hit by more
than 3 pies.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

PTS = [(0.0, 0.0), (1.0, 0.3), (2.3, -0.2), (0.6, 1.4), (2.0, 1.3), (3.4, 0.9), (1.3, 2.6)]
D = sorted(math.dist(p, q) for p, q in combinations(PTS, 2))
assert len(set(round(d, 9) for d in D)) == 21
NEAR = [min((q for q in range(7) if q != p), key=lambda q: math.dist(PTS[p], PTS[q])) for p in range(7)]
HITS = [NEAR.count(i) for i in range(7)]
CLOSE = min(combinations(range(7), 2), key=lambda e: math.dist(PTS[e[0]], PTS[e[1]]))
assert CLOSE == (0, 1) and NEAR[0] == 1 and NEAR[1] == 0
assert [i for i in range(7) if HITS[i] == 0] == [2, 5, 6] and max(HITS) == 3

ALT = ("Seven dots in a field. From each dot an arrow points to the nearest other dot. The two dots at the lower left "
       "are the closest pair, and they point at each other with a thick double arrow. Three dots, drawn hollow, "
       "receive no arrow.")


def shrink(p, q, a=0.12, b=0.12):
    d = math.dist(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    return (p[0] + a * ux, p[1] + a * uy), (q[0] - b * ux, q[1] - b * uy)


@figure("d11-xtr-closest-pair", size=(FULL, 2.4), alt=ALT)
def closest(c):
    for p, q in enumerate(NEAR):
        if (p, q) in (CLOSE, CLOSE[::-1]):
            continue
        a, b = shrink(PTS[p], PTS[q])
        c.arrow(a, b, color="ink", width=0.7)
    a, b = shrink(PTS[0], PTS[1])
    c.arrow(a, b, color="accent", width=1.3, both=True)
    for i, p in enumerate(PTS):
        c.point(p, r=2.4, hollow=HITS[i] == 0)
