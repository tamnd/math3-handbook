"""C7, Chapter 12, fig:trsp-double-tree. A cheapest spanning tree, the closed walk around it, and the tour.

The program checks that the tree has 31 km and that no spanning tree has less, that the walk uses each road of the
tree once in each direction with 62 km, and that the first visits give the tour of 54 km."""

from itertools import combinations
from math import hypot

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = "ABCDEFGH"
D = {(u, v): 0 if u == v else ROAD.get("".join(sorted(u + v)), 99) for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            D[u, v] = min(D[u, v], D[u, k] + D[k, v])


def tree(R):
    comp = {v: v for v in V}
    for a, b in R:
        if comp[a] == comp[b]:
            return False
        old = comp[a]
        comp = {v: comp[b] if s == old else s for v, s in comp.items()}
    return True


TREE = ["BE", "BH", "DE", "DG", "AB", "BC", "CF"]
assert tree(TREE) and sum(ROAD[r] for r in TREE) == 31
assert min(sum(ROAD[r] for r in R) for R in combinations(ROAD, 7) if tree(R)) == 31
WALK = "ABEDGDEBHBCFCBA"
STEPS = list(zip(WALK, WALK[1:]))
assert sorted(STEPS) == sorted([(r[0], r[1]) for r in TREE] + [(r[1], r[0]) for r in TREE])
assert sum(D[s] for s in STEPS) == 62
TOUR = "".join(dict.fromkeys(WALK))
CLOSED = list(zip(TOUR, TOUR[1:] + "A"))
assert TOUR == "ABEDGHCF" and sum(D[s] for s in CLOSED) == 54
SHORT = [s for s in CLOSED if s not in STEPS]
assert SHORT == [("G", "H"), ("H", "C"), ("F", "A")] and [D[s] for s in SHORT] == [12, 9, 11]
BEND = {("G", "H"): -1.5, ("H", "C"): 0.7, ("F", "A"): -1.5}

ALT = ("The eight towns three times. (a) The tree with the roads BE, BH, DE, DG, AB, BC and CF, 31 km. (b) Each road of "
       "the tree is a pair of arrows in opposite directions. The numbers 1 to 14 give the order of the walk A, B, E, D, "
       "G, D, E, B, H, B, C, F, C, B, A, 62 km. (c) The tour A, B, E, D, G, H, C, F, A, 54 km. The pairs GH, HC and FA "
       "are dashed curves, and the other five pairs are roads of the tree.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


def bent(p, q, h, n=24):
    (x0, y0), (x1, y1) = p, q
    d = hypot(x1 - x0, y1 - y0)
    m = ((x0 + x1) / 2 - 2 * h * (y1 - y0) / d, (y0 + y1) / 2 + 2 * h * (x1 - x0) / d)
    at = lambda t, i: (1 - t) ** 2 * p[i] + 2 * t * (1 - t) * m[i] + t * t * q[i]
    return [(at(k / n, 0), at(k / n, 1)) for k in range(n + 1)]


@figure("c7-trsp-double-tree", size=(FULL, 2.1), panels=3, alt=ALT)
def double_tree(*cs):
    a, b, c = cs
    for r in TREE:
        a.segment(TOWN[r[0]], TOWN[r[1]], color="accent", width=1.8)
    for k, (u, v) in enumerate(STEPS, 1):
        (x0, y0), (x1, y1) = TOWN[u], TOWN[v]
        d = hypot(x1 - x0, y1 - y0)
        ex, ey = (x1 - x0) / d, (y1 - y0) / d
        s, e, g = 0.45, d - 0.45, 0.2
        b.arrow((x0 + s * ex + g * ey, y0 + s * ey - g * ex), (x0 + e * ex + g * ey, y0 + e * ey - g * ex),
                color="accent", width=0.8)
        b.label((x0 + d / 2 * ex + 0.62 * ey, y0 + d / 2 * ey - 0.62 * ex), str(k), pos="center", size="tiny")
    for u, v in CLOSED:
        if (u, v) in SHORT:
            c.curve(bent(TOWN[u], TOWN[v], BEND[u, v]), color="second", width=1.4, dash="dashed")
        else:
            c.segment(TOWN[u], TOWN[v], color="accent", width=1.8)
    for p, name in zip(cs, ("the tree, 31 km", "the walk, 62 km", "the tour, 54 km")):
        for v, q in TOWN.items():
            pos = "below" if p is c and v == "E" else "above right" if p is c and v == "C" else POS[v]
            if p is b:
                pos = {"B": "below", "D": "below right", "E": "above left", "C": "below left"}.get(v, pos)
            p.point(q, v, pos=pos, r=1.9, size="footnotesize")
        p.caption = name
