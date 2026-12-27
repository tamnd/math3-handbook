"""C7, Chapter 4, fig:fcut-opening. The map with the capacities of the roads, and the cut around D, F and G.

The program computes the capacity 3 of the cut, checks that no other group with F and without A has a smaller one, and
that the roads at A and at F carry 9 and 5."""

import math
from itertools import combinations

from mhb.figlib import WIDE, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"AB": 2, "AC": 4, "AH": 3, "BC": 1, "BE": 5, "BH": 5, "CD": 1, "CF": 1, "DE": 1, "DG": 3, "EH": 3, "FG": 4}
assert sum(ROAD.values()) == 33


def cut(group):
    """The roads with exactly one end in the group."""
    return {r for r in ROAD if (r[0] in group) != (r[1] in group)}


def capacity(group):
    return sum(ROAD[r] for r in cut(group))


GROUP = "DFG"
assert cut(GROUP) == {"CD", "CF", "DE"} and capacity(GROUP) == 3
assert min(capacity({"F", *g}) for k in range(7) for g in combinations("BCDEGH", k)) == 3
assert capacity("A") == 9 and capacity("F") == 5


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


ALT = ("The map of the eight towns. A number on a road is its capacity: AB 2, AC 4, AH 3, BC 1, BE 5, BH 5, CD 1, CF 1, "
       "DE 1, DG 3, EH 3 and FG 4. A dashed closed curve goes around the towns D, F and G. The roads CD, CF and DE are "
       "thick, and they are the only ones that cross the curve.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above",
       "H": "above"}


@figure("c7-fcut-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.polygon(round_hull(GROUP, 0.85), color="accent", width=1.0, dash="dashed")
    for r in ROAD:
        thick = r in cut(GROUP)
        c.segment(TOWN[r[0]], TOWN[r[1]], width=2.2 if thick else 0.8, color="accent" if thick else "ink")
    for r, u in ROAD.items():
        p, q = TOWN[r[0]], TOWN[r[1]]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.circle(m, 0.3, color="white", fill="white", width=0.3)
        c.label(m, str(u), pos="center", size="footnotesize")
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.4)
