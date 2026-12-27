"""C7, Chapter 2, fig:pldy-hull. The three perfect matchings of K4 as corners of a triangle with side 2.

The program lists the perfect matchings of the complete graph on 1, 2, 3, 4, checks that their incidence vectors in
R^6 have the distance 2 from each other, computes their costs 7, 6 and 4, and finds the linear function on the plane
of the drawing with these values at the corners. The dashed lines are its level lines for 7, 6, 5 and 4."""

import math
from itertools import combinations

from mhb.figlib import WIDE, figure, tint

COST = {(1, 2): 3, (1, 3): 2, (1, 4): 5, (2, 3): 1, (2, 4): 2, (3, 4): 4}
ROADS = sorted(COST)
MATCH = [m for m in combinations(ROADS, 2) if len({v for e in m for v in e}) == 4]
assert MATCH == [((1, 2), (3, 4)), ((1, 3), (2, 4)), ((1, 4), (2, 3))]
CHI = {m: [int(e in m) for e in ROADS] for m in MATCH}
assert all(math.dist(CHI[a], CHI[b]) == 2 for a, b in combinations(MATCH, 2))
VALUE = {m: sum(COST[e] for e in m) for m in MATCH}
assert [VALUE[m] for m in MATCH] == [7, 4, 6]

R3 = math.sqrt(3)
AT = {MATCH[0]: (0.0, 0.0), MATCH[1]: (2.0, 0.0), MATCH[2]: (1.0, R3)}
assert all(abs(math.dist(AT[a], AT[b]) - 2) < 1e-12 for a, b in combinations(MATCH, 2))
GX, GY = -1.5, 0.5 / R3                       # cost(x, y) = 7 + GX x + GY y
assert all(abs(7 + GX * AT[m][0] + GY * AT[m][1] - VALUE[m]) < 1e-12 for m in MATCH)


def level(v, y):
    """The point with the cost v at the height y."""
    return ((v - 7 - GY * y) / GX, y)


ALT = ("An equilateral triangle. A small picture at each corner shows a perfect matching of four vertices: 12 and 34 "
       "at the left with the cost 7, 14 and 23 at the top with the cost 6, 13 and 24 at the right with the cost 4. "
       "Four steep dashed lines have the costs 7, 6, 5 and 4. An arrow points to the right, and the last line touches "
       "the triangle only at its right corner.")


def small(c, at, m):
    s = 0.21
    p = {1: (at[0] - s, at[1] + s), 2: (at[0] + s, at[1] + s), 3: (at[0] + s, at[1] - s), 4: (at[0] - s, at[1] - s)}
    for e in ROADS:
        if e not in m:
            c.segment(p[e[0]], p[e[1]], color="light", width=0.5)
    for e in m:
        c.segment(p[e[0]], p[e[1]], color="accent", width=1.6)
    for v, pos in ((1, "above left"), (2, "above right"), (3, "below right"), (4, "below left")):
        c.point(p[v], color="ink", r=1.3, label=str(v), pos=pos, size="scriptsize")


@figure("c7-pldy-hull", size=(WIDE, 2.7), alt=ALT)
def hull(c):
    c.view(-1.0, 3.05, -0.62, 2.5)
    c.polygon([AT[m] for m in MATCH], fill=tint("accent", 0.88), color="ink", width=1.0)
    for v in (7, 6, 5, 4):
        c.segment(level(v, -0.35), level(v, 1.35 if v == 5 else 2.1), color="muted", width=0.8, dash="dashed")
        c.label(level(v, -0.35), str(v), pos="below", color="muted", size="footnotesize")
    n = math.hypot(GX, GY)
    q = (0.80, 0.62)
    c.arrow(q, (q[0] - 0.62 * GX / n, q[1] - 0.62 * GY / n), color="accent", width=1.2)
    for m in MATCH:
        c.point(AT[m], color="ink")
    small(c, (-0.62, 0.12), MATCH[0])
    small(c, (2.62, 0.12), MATCH[1])
    small(c, (1.55, 1.95), MATCH[2])
