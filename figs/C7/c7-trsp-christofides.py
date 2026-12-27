"""C7, Chapter 12, fig:trsp-christofides. The four steps of the algorithm on the eight towns.

The program checks the odd towns of the tree, the cheapest perfect matching on them among all three, the Euler circuit
of 42 km, and the tour of its first visits."""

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

TREE = ["BE", "BH", "DE", "DG", "AB", "BC", "CF"]
ODD = [v for v in V if sum(v in r for r in TREE) % 2]
assert ODD == list("AFGH")
costs = {m: sum(D[p[0], p[1]] for p in m) for m in (("AF", "GH"), ("AG", "FH"), ("AH", "FG"))}
MATCH = min(costs, key=costs.get)
assert sorted(costs.values()) == [11, 23, 29] and MATCH == ("AH", "FG")
WALK = "ABEDGFCBHA"
STEPS = list(zip(WALK, WALK[1:]))
assert sorted("".join(sorted(s)) for s in STEPS) == sorted([*TREE, *MATCH]) and sum(D[s] for s in STEPS) == 42
TOUR = "".join(dict.fromkeys(WALK))
CLOSED = list(zip(TOUR, TOUR[1:] + "A"))
assert TOUR == "ABEDGFCH" and sum(D[s] for s in CLOSED) == 42
assert [s for s in CLOSED if s not in STEPS] == [("C", "H")]

ALT = ("The eight towns four times. (a) The tree BE, BH, DE, DG, AB, BC, CF. The towns A, F, G, H are squares, the "
       "others are dots. (b) The same tree with thin lines, and the pairs AH and FG as thick dashed lines. (c) Nine "
       "arrows with the numbers 1 to 9 along A, B, E, D, G, F, C, B, H, A. (d) The tour A, B, E, D, G, F, C, H, A. The "
       "pair CH is a dashed curve that passes the town B.")
POS = {"A": "below", "B": "below", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


@figure("c7-trsp-christofides", size=(FULL, 3.6), panels=4, cols=2, alt=ALT)
def christofides(*cs):
    a, b, c, d = cs
    for r in TREE:
        p, q = TOWN[r[0]], TOWN[r[1]]
        a.segment(p, q, color="accent", width=1.8)
        b.segment(p, q, color="muted", width=0.6)
    for r in MATCH:
        b.segment(TOWN[r[0]], TOWN[r[1]], color="second", width=1.8, dash="dashed")
    for k, (u, v) in enumerate(STEPS, 1):
        (x0, y0), (x1, y1) = TOWN[u], TOWN[v]
        n = hypot(x1 - x0, y1 - y0)
        ex, ey = (x1 - x0) / n, (y1 - y0) / n
        c.arrow((x0 + 0.3 * ex, y0 + 0.3 * ey), (x1 - 0.3 * ex, y1 - 0.3 * ey), color="accent", width=1.1)
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(k), pos="center", size="scriptsize", halo=True)
    for u, v in CLOSED:
        if u + v == "CH":
            d.curve([(5 * (1 - t) ** 2 + 2 * t * (1 - t) * 3.2, (1 - t) ** 2 + 2 * t * (1 - t) * 4.2 + 5 * t * t)
                     for t in (k / 24 for k in range(25))], color="second", width=1.6, dash="dashed")
        else:
            d.segment(TOWN[u], TOWN[v], color="accent", width=1.8)
    for p, name in zip(cs, ("the tree", "the matching", "the Euler circuit", "the tour")):
        for v, (x, y) in TOWN.items():
            if v in ODD and p in (a, b):
                h = 0.2
                p.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
                p.label((x, y), v, pos=POS[v], gap=4)
            else:
                p.point((x, y), v, pos=POS[v], r=2.0)
        p.caption = name
