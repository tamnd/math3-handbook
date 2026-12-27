"""C7, Chapter 4, fig:fcut-tree. The Gomory-Hu tree of the map, with the cuts of three of its edges.

The program computes the smallest cut for each of the 28 pairs by trying all groups, and checks that each edge of the
tree shows a smallest cut between its two ends, and that the tree gives all 28 numbers."""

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


TREE = {"AB": 7, "AC": 6, "CD": 3, "BE": 9, "DG": 4, "FG": 5, "BH": 11}
GROUPS = [set(g) for k in range(1, 8) for g in combinations("ABCDEFGH", k)]
SMALL = {x + y: min(capacity(g) for g in GROUPS if (x in g) != (y in g)) for x, y in combinations("ABCDEFGH", 2)}


def part(edge):
    """The side of the second end of the edge, after the edge is removed from the tree."""
    out = {edge[1]}
    for _ in TOWN:
        out |= {v for e in TREE if e != edge and set(e) & out for v in e}
    return out


def path_min(x, y):
    return min(k for e, k in TREE.items() if (x in part(e)) != (y in part(e)))


assert set(TREE) <= set(ROAD)
assert all(capacity(part(e)) == k == SMALL[e] for e, k in TREE.items())
assert all(path_min(*e) == k for e, k in SMALL.items())
CUTS = {"CD": set("DFG"), "AC": set("ABEH"), "AB": set("BEH")}
for e, g in CUTS.items():
    assert part(e) in (g, set(TOWN) - g) and capacity(g) == TREE[e]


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


ALT = ("The map of the eight towns. Seven roads are thick and form a tree. Their labels are AB 7, AC 6, CD 3, BE 9, DG 4, FG 5 "
       "and BH 11. The other five roads AH, BC, CF, DE and EH are thin and gray, without labels. Three dashed closed curves go "
       "around the towns D, F, G, around the towns A, B, E, H, and, inside of the second one, around the towns B, E, H.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above",
       "H": "above"}


@figure("c7-fcut-tree", size=(WIDE, 3.1), alt=ALT)
def tree(c):
    for e, m in (("CD", 0.85), ("AC", 1.15), ("AB", 0.75)):
        c.polygon(round_hull(CUTS[e], m), color="accent", width=0.9, dash="dashed")
    for r in ROAD:
        if r not in TREE:
            c.segment(TOWN[r[0]], TOWN[r[1]], width=0.6, color="muted")
    for r in TREE:
        c.segment(TOWN[r[0]], TOWN[r[1]], width=1.9)
    for r, k in TREE.items():
        p, q = TOWN[r[0]], TOWN[r[1]]
        t = 0.36 if r == "AB" else 0.5
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.circle(m, 0.32, color="white", fill="white", width=0.3)
        c.label(m, str(k), pos="center", size="footnotesize")
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.4)
