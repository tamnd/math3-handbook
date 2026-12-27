"""C7, Chapter 3, fig:spst-cuts. The nested cuts between A and G on the map.

The sets are the towns whose distance from A is less than i, for i = 1, ..., 15. The program checks that five different
sets come up, 5, 1, 3, 2 and 4 times, and that each road leaves at most as many of the sets as its length says, in each
direction. The curves are the hulls of circles around the towns of a set, and the program checks that a curve contains
no other town and that the curves do not meet."""

import math

from mhb.figlib import WIDE, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
DIST = {"A": 0, "B": 5, "C": 6, "D": 11, "E": 9, "F": 11, "G": 15, "H": 5}
SETS = {}
for i in range(1, 16):
    u = "".join(v for v in sorted(TOWN) if DIST[v] < i)
    SETS[u] = SETS.get(u, 0) + 1
assert SETS == {"A": 5, "ABH": 1, "ABCH": 3, "ABCEH": 2, "ABCDEFH": 4}
USE = {}
for r, km in ROAD.items():
    for u, w in (r, r[::-1]):
        k = sum(n for s, n in SETS.items() if u in s and w not in s)
        assert k <= km
        USE[u + w] = k
assert [USE[a] for a in ("AC", "CD", "DG")] == [6, 5, 4] and USE["FG"] == 4 and USE["ED"] == 2 and USE["BC"] == 1

MARGIN = {"A": 0.44, "ABH": 0.62, "ABCH": 0.83, "ABCEH": 1.05, "ABCDEFH": 1.28}


def hull(points):
    points = sorted(set(points))

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(points) + half(points[::-1])


def inside(p, poly):
    return all((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) > 0 for a, b in zip(poly, poly[1:] + poly[:1]))


CURVE = {}
for s in SETS:
    m = MARGIN[s]
    CURVE[s] = hull([(round(TOWN[v][0] + m * math.cos(math.pi * k / 24), 6), round(TOWN[v][1] + m * math.sin(math.pi * k / 24), 6))
                     for v in s for k in range(48)])
    assert all(inside(TOWN[v], CURVE[s]) == (v in s) for v in TOWN)
order = list(SETS)
for small, large in zip(order, order[1:]):
    assert all(inside(p, CURVE[large]) for p in CURVE[small])

ALT = ("The map of the eight towns with the twelve roads. Five closed curves lie inside each other. They contain, from "
       "the inside to the outside, A; A, B, H; A, B, C, H; A, B, C, E, H; and all towns except G. They have the labels "
       "5, 1, 3, 2 and 4. The roads AC, CD and DG are thick.")
POS = {"A": "below left", "B": "right", "C": "below", "D": "below right", "E": "above", "F": "right", "G": "above", "H": "left"}
AT = {"A": (0.47, -0.2), "ABH": (2.6, 3.3), "ABCH": (3.2, -0.2), "ABCEH": (4.1, 4.9), "ABCDEFH": (8.9, 4.0)}


@figure("c7-spst-cuts", size=(WIDE, 3.5), alt=ALT)
def cuts(c):
    for r in ROAD:
        p, q = TOWN[r[0]], TOWN[r[1]]
        c.segment(p, q, color="ink", width=1.7 if r in ("AC", "CD", "DG") else 0.5)
    for s, n in SETS.items():
        c.polygon(CURVE[s], color="accent", width=0.9)
        best = min(CURVE[s], key=lambda p: math.dist(p, AT[s]))
        c.label(best, str(n), pos="center", color="accent", size="footnotesize", halo=True)
    for v, p in TOWN.items():
        c.point(p, "" if v == "A" else v, pos=POS[v], r=2.0, size="footnotesize")
    x, y = TOWN["A"]
    c.label((x - 0.19, y - 0.19), "A", pos="center", size="footnotesize")   # inside the curve 5
