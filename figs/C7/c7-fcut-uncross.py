"""C7, Chapter 4, fig:fcut-uncross. Two groups of towns that cross, and the four groups that come from them.

The program computes the six capacities, checks both inequalities, and checks which cuts contain the roads AH and BC."""

import math

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"AB": 2, "AC": 4, "AH": 3, "BC": 1, "BE": 5, "BH": 5, "CD": 1, "CF": 1, "DE": 1, "DG": 3, "EH": 3, "FG": 4}
assert sum(ROAD.values()) == 33


def cut(group):
    """The roads with exactly one end in the group."""
    return {r for r in ROAD if (r[0] in group) != (r[1] in group)}


def capacity(group):
    return sum(ROAD[r] for r in cut(group))


U, W = set("BEH"), set("AB")
MEET, JOIN, LEFT, RIGHT = U & W, U | W, U - W, W - U
assert [capacity(g) for g in (U, W, MEET, JOIN, LEFT, RIGHT)] == [7, 18, 13, 6, 14, 9]
assert 13 + 6 <= 25 and 14 + 9 <= 25
assert "AH" in cut(U) & cut(W) and "AH" not in cut(MEET) | cut(JOIN)
assert "BC" in cut(U) & cut(W) and "BC" not in cut(LEFT) | cut(RIGHT)
assert (7 + 18) - (13 + 6) == 2 * ROAD["AH"] and (7 + 18) - (14 + 9) == 2 * ROAD["BC"]


def round_hull(vs, m):
    """The convex hull of the circles of radius m around the towns vs. No other town may be inside."""
    pts = sorted((TOWN[v][0] + m * math.cos(math.pi * k / 24), TOWN[v][1] + m * math.sin(math.pi * k / 24))
                 for v in vs for k in range(48))

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])):
                out.pop()
            out.append(p)
        return out[:-1]
    hull = half(pts) + half(pts[::-1])
    for v, p in TOWN.items():
        inside = all((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) > 0
                     for a, b in zip(hull, hull[1:] + hull[:1]))
        assert inside == (v in vs)
    return hull


ALT = ("Three copies of the map with the capacities of the roads: AB 2, AC 4, AH 3, BC 1, BE 5, BH 5, CD 1, CF 1, DE 1, DG 3, "
       "EH 3 and FG 4. Left: a solid closed curve around B, E and H and a dashed one around A and B. The road AH is thick and "
       "crosses both curves. Middle: a solid curve around B and a dashed one around A, B, E and H. The road AH is thick, lies "
       "inside of the dashed curve and does not enter the solid one. Right: a solid curve around E and H and a dashed one around "
       "A. The road BC is thick and crosses no curve.")
POS = {"A": "below", "B": "below right", "C": "below", "D": "right", "E": "above", "F": "below", "G": "above", "H": "above"}


def draw(c, solid, dashed, thick, r0, r1):
    c.polygon(round_hull(solid, r0), color="accent", width=1.1)
    c.polygon(round_hull(dashed, r1), color="accent", width=1.1, dash="dashed")
    for r in ROAD:
        c.segment(TOWN[r[0]], TOWN[r[1]], width=2.2 if r == thick else 0.6)
    for r, u in ROAD.items():
        p, q = TOWN[r[0]], TOWN[r[1]]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.circle(m, 0.36, color="white", fill="white", width=0.2)
        c.label(m, str(u), pos="center", size="scriptsize")
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=1.8, size="scriptsize")


@figure("c7-fcut-uncross", size=(FULL, 1.75), panels=3, alt=ALT)
def uncross(a, b, c):
    draw(a, U, W, "AH", 1.05, 0.85)
    a.caption = "7 solid, 18 dashed"
    draw(b, MEET, JOIN, "AH", 0.8, 1.1)
    b.caption = "13 solid, 6 dashed"
    draw(c, LEFT, RIGHT, "BC", 1.0, 0.95)
    c.caption = "14 solid, 9 dashed"
