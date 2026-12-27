"""C7, Chapter 5, fig:wmat-opening. The map with the four pairs and a circle around each town.

A circle is taken for the distance along the two axes, so it is a square that stands on a corner. The program checks that
no two circles overlap, that no pair of towns is nearer than the sum of the two radii, and by a complete search that 18 is
the least length of a pairing."""

from itertools import combinations

from mhb.figlib import WIDE, figure, tint

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
PAIRS = ["AB", "CF", "DG", "EH"]
Y = {v: 3 if v in "AF" else 2 for v in TOWN}


def axis(a, b):
    return abs(TOWN[a][0] - TOWN[b][0]) + abs(TOWN[a][1] - TOWN[b][1])


DIST = {(a, b): 0 if a == b else ROAD.get(a + b, ROAD.get(b + a, 99)) for a in TOWN for b in TOWN}
for w in TOWN:
    for a in TOWN:
        for b in TOWN:
            DIST[a, b] = min(DIST[a, b], DIST[a, w] + DIST[w, b])
for a, b in combinations(TOWN, 2):
    assert DIST[a, b] >= axis(a, b) >= Y[a] + Y[b]


def pairings(towns):
    if not towns:
        yield 0
        return
    for b in towns[1:]:
        for rest in pairings([v for v in towns if v not in (towns[0], b)]):
            yield DIST[towns[0], b] + rest


ALL = list(pairings(sorted(TOWN)))
assert len(ALL) == 105 and min(ALL) == 18 == sum(Y.values()) == sum(ROAD[p] for p in PAIRS) and ALL.count(18) == 2

ALT = ("The map of the eight towns A at (0, 0), B at (2, 3), C at (5, 1), D at (6, 5), E at (3, 6), F at (9, 2), G at (8, 7) "
       "and H at (0, 5) with its twelve roads. The roads AB, CF, DG and EH are thick. Around each town there is a gray square "
       "that stands on a corner. Its corners are 3 away from A and from F, and 2 away from the other towns. The squares touch, "
       "but no two of them overlap.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


@figure("c7-wmat-opening", size=(WIDE, 3.4), alt=ALT)
def opening(c):
    for v, (x, y) in TOWN.items():
        r = Y[v]
        c.polygon([(x + r, y), (x, y + r), (x - r, y), (x, y - r)], fill=tint("muted", 0.8), color="muted", width=0.5)
    for r in ROAD:
        if r not in PAIRS:
            c.segment(TOWN[r[0]], TOWN[r[1]], color="ink", width=0.5)
    for r in PAIRS:
        c.segment(TOWN[r[0]], TOWN[r[1]], color="accent", width=2.0)
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.2)
