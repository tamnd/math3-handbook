"""G25, Chapter 6, fig:ndpl-fano. The units of the octonions on the Fano plane.

The seven rules e_r e_s = e_u of @eq:ndpl-octonion-rules, with their cyclic shifts. On a straight line with the points
P, M, Q in this order, one arrow direction P -> M -> Q stands for P M = Q, M Q = P and Q P = M. The program checks
that each line of the drawing carries a cyclic shift of one rule, and that the seven lines form a Fano plane.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

RULES = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]
S3 = math.sqrt(3)
POS = {3: (0.0, 2.0), 5: (-S3, -1.0), 7: (S3, -1.0), 1: (0.0, 0.0)}
POS[6] = ((POS[3][0] + POS[5][0]) / 2, (POS[3][1] + POS[5][1]) / 2)
POS[4] = ((POS[3][0] + POS[7][0]) / 2, (POS[3][1] + POS[7][1]) / 2)
POS[2] = ((POS[5][0] + POS[7][0]) / 2, (POS[5][1] + POS[7][1]) / 2)
# The straight lines as (P, M, Q) in the order of the arrows, and the circle through 2, 4, 6 in the order 2 -> 4 -> 6.
STRAIGHT = [(3, 1, 2), (5, 1, 4), (6, 1, 7), (7, 2, 5), (3, 4, 7), (3, 6, 5)]
CIRCLE = (2, 4, 6)


def shifts(t):
    return {t, (t[1], t[2], t[0]), (t[2], t[0], t[1])}


ALLOWED = set().union(*(shifts(r) for r in RULES))
for t in STRAIGHT + [CIRCLE]:
    assert t in ALLOWED
for p, m, q in STRAIGHT:
    d = (POS[q][0] - POS[p][0]) * (POS[m][1] - POS[p][1]) - (POS[q][1] - POS[p][1]) * (POS[m][0] - POS[p][0])
    assert abs(d) < 1e-12
lines = [set(r) for r in RULES]
for x, y in combinations(range(1, 8), 2):
    assert sum(1 for l in lines if x in l and y in l) == 1

ALT = ("An equilateral triangle with the vertices e_3 at the top, e_5 at the bottom left and e_7 at the bottom right, "
       "the midpoints e_6, e_4 and e_2 of its sides, the centre e_1, and the circle through the midpoints. Arrows: "
       "e_3 to e_1 to e_2, e_5 to e_1 to e_4, e_6 to e_1 to e_7, e_7 to e_2 to e_5, e_3 to e_4 to e_7, e_3 to e_6 to "
       "e_5, and around the circle from e_2 to e_4 to e_6.")


def mid_arrow(a, p, q):
    # A segment from a vertex to the centre crosses the circle at its midpoint, so its arrow sits near the vertex.
    s, t = 0.42, 0.6
    if p == (0.0, 0.0) and math.hypot(*q) > 1.5:
        s, t = 0.62, 0.8
    elif q == (0.0, 0.0) and math.hypot(*p) > 1.5:
        s, t = 0.2, 0.38
    a.arrow((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])),
            (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), color="accent", width=0.9)


@figure("g25-ndpl-fano", size=(FULL * 0.55, 2.7), alt=ALT)
def plot(a):
    for p, m, q in STRAIGHT:
        a.segment(POS[p], POS[q], width=0.7)
        mid_arrow(a, POS[p], POS[m])
        mid_arrow(a, POS[m], POS[q])
    a.circle((0.0, 0.0), 1.0, color="ink", width=0.7)
    # 2 -> 4 -> 6 runs counterclockwise: 2 at -90 degrees, 4 at 30, 6 at 150.
    for ang in (-60, 60, 180):
        t0, t1 = math.radians(ang - 8), math.radians(ang + 8)
        a.arrow((math.cos(t0), math.sin(t0)), (math.cos(t1), math.sin(t1)), color="accent", width=0.9)
    where = {1: "below right", 2: "below", 3: "above", 4: "above right", 5: "below left", 6: "above left", 7: "below right"}
    for k, p in POS.items():
        a.point(p, "e_%d" % k, pos=where[k], r=2.2, halo=True)
