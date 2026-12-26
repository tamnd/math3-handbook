"""C7, Chapter 1, fig:gopt-five-answers. One best answer for each of the five questions about the map.

The program finds the optimal values again by complete search: the shortest path from A to G (15), the cheapest
connecting set of roads (31, by the algorithm of Kruskal), the cheapest pairing (18), the shortest tour (38) and the
largest split (48 of the 57 km). It checks that the drawn answers reach these values."""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = sorted(TOWN)
D = {(u, v): 0 if u == v else ROAD.get(u + v, ROAD.get(v + u, 99)) for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            D[u, v] = min(D[u, v], D[u, k] + D[k, v])


def pairings(rest):
    if not rest:
        yield ()
        return
    for u in rest[1:]:
        for p in pairings([x for x in rest[1:] if x != u]):
            yield (rest[0] + u,) + p


def split(side):
    return [r for r in ROAD if (r[0] in side) != (r[1] in side)]


def connected(roads):
    seen = {"A"}
    for _ in V:
        seen |= {v for r in roads for v in r if set(r) & seen}
    return len(seen) == 8


ROUTE = ["AC", "CD", "DG"]
NET = ["BE", "BH", "DE", "DG", "AB", "BC", "CF"]
PAIRS = ["AB", "CF", "DG", "EH"]
TOUR = ["AB", "BC", "CF", "FG", "DG", "DE", "EH", "AH"]
SIDE = "CEGH"
km = lambda roads: sum(ROAD[r] for r in roads)
assert km(ROUTE) == D["A", "G"] == 15
assert connected(NET) and km(NET) == 31
assert min(km(s) for k in range(7, 13) for s in combinations(ROAD, k) if connected(s)) == 31
sums = [sum(D[p[0], p[1]] for p in P) for P in pairings(V)]
assert len(sums) == 105 and min(sums) == km(PAIRS) == 18
tours = [sum(D[a, b] for a, b in zip("A" + "".join(p), "".join(p) + "A")) for p in permutations(V[1:]) if p[0] < p[-1]]
assert len(tours) == 2520 and min(tours) == km(TOUR) == 38
cuts = sorted(km(split({V[i + 1] for i in range(7) if k >> i & 1})) for k in range(128))
assert cuts[-1] == km(split(SIDE)) == 48 and cuts[-2] == 47

PANELS = [("route", ROUTE, 15), ("network", NET, 31), ("pairs", PAIRS, 18), ("tour", TOUR, 38),
          ("split", split(SIDE), 48)]
ALT = ("Five copies of the map of the eight towns, each with some thick roads. Route: AC, CD and DG, 15 km. Network: "
       "BE, BH, DE, DG, AB, BC and CF, 31 km. Pairs: AB, CF, DG and EH, 18 km. Tour: AB, BC, CF, FG, DG, DE, EH and "
       "AH, 38 km. Split: the towns C, E, G and H are squares, the other four are dots, and the ten roads between the "
       "two groups are thick, 48 km; the two thin roads are EH and AB.")
assert sorted(set(ROAD) - set(split(SIDE))) == ["AB", "EH"]
POS = {"A": "below", "B": "below right", "C": "below", "D": "above left", "E": "above", "F": "right", "G": "above",
       "H": "above"}


@figure("c7-gopt-five-answers", size=(FULL, 3.1), panels=5, cols=3, alt=ALT)
def five(*cs):
    for c, (name, roads, value) in zip(cs, PANELS):
        for r in ROAD:
            p, q = TOWN[r[0]], TOWN[r[1]]
            if r in roads:
                c.segment(p, q, color="accent", width=1.8)
            else:
                c.segment(p, q, color="muted", width=0.4)
        for v, (x, y) in TOWN.items():
            if name == "split" and v in SIDE:
                h = 0.27
                c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
                c.label((x, y), v, pos=POS[v], size="scriptsize", gap=3.4)
            else:
                c.point((x, y), v, pos=POS[v], r=1.7, size="scriptsize")
        c.text((4.5, -1.9), f"{name}: {value} km", pos="center", size="footnotesize")
