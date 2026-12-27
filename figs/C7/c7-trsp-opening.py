"""C7, Chapter 12, fig:trsp-opening. The round trip of 42 km of the driver and a round trip of 38 km.

The program computes the distances, runs the rule of the nearest neighbor from A, writes its trip as roads, and checks
with all 2520 round trips that 38 km is the smallest length."""

from itertools import permutations

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = "ABCDEFGH"
INF = 99
D = {(u, v): 0 if u == v else ROAD.get("".join(sorted(u + v)), INF) for u in V for v in V}
WAY = {(u, v): u + v for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            if D[u, k] + D[k, v] < D[u, v]:
                D[u, v], WAY[u, v] = D[u, k] + D[k, v], WAY[u, k] + WAY[k, v][1:]

length = lambda t: sum(D[a, b] for a, b in zip(t, t[1:] + t[0]))
near = "A"
while len(near) < 8:
    near += min((v for v in V if v not in near), key=lambda v: (D[near[-1], v], v))
assert near == "ABEDGFCH" and length(near) == 42
assert D["C", "H"] == 9 == D["C", "B"] + D["B", "H"]
BEST = "ABCFGDEH"
assert min(length("A" + "".join(p)) for p in permutations(V[1:])) == length(BEST) == 38


def roads(tour):
    out = []
    for a, b in zip(tour, tour[1:] + tour[0]):
        w = "CBH" if a + b == "CH" else WAY[a, b]
        out += ["".join(sorted(p + q)) for p, q in zip(w, w[1:])]
    return out


FIRST, SECOND = roads(near), roads(BEST)
assert sum(ROAD[r] for r in FIRST) == 42 and sum(ROAD[r] for r in SECOND) == 38
assert sorted(FIRST) == sorted(set(FIRST)) == ["AB", "AH", "BC", "BE", "BH", "CF", "DE", "DG", "FG"]
assert sorted(SECOND) == ["AB", "AH", "BC", "CF", "DE", "DG", "EH", "FG"]

ALT = ("The road map of the eight towns A to H with the lengths of its 12 roads, drawn twice. The roads BE, BH, DE, DG "
       "and EH have the length 4, the roads AB, AH, BC, CD and CF have 5, and AC and FG have 6. (a) The roads AB, BE, "
       "DE, DG, FG, CF, BC, BH and AH are thick, 42 km. (b) The roads AB, BC, CF, FG, DG, DE, EH and AH are thick, "
       "38 km.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


@figure("c7-trsp-opening", size=(FULL, 2.4), panels=2, alt=ALT)
def opening(*cs):
    for c, thick in zip(cs, (FIRST, SECOND)):
        for r, km in ROAD.items():
            p, q = TOWN[r[0]], TOWN[r[1]]
            on = r in thick
            c.segment(p, q, color="accent" if on else "muted", width=2.0 if on else 0.5)
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(km), pos="center", size="scriptsize", halo=True)
        for v, p in TOWN.items():
            c.point(p, v, pos=POS[v], r=2.2)
        c.caption = f"{sum(ROAD[r] for r in thick)} km"
