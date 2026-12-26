"""C7, Chapter 1, fig:gopt-opening. The map of the eight towns A to H with the twelve roads.

The towns are points of a grid. The length of a road is the sum of the horizontal and the vertical distance of its two
ends. The program checks the twelve lengths of the table in Section 1.1, their sum 57, that the map is connected, and
that no two roads cross."""

from itertools import combinations

from mhb.figlib import WIDE, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
for r, km in ROAD.items():
    p, q = TOWN[r[0]], TOWN[r[1]]
    assert abs(p[0] - q[0]) + abs(p[1] - q[1]) == km
assert len(ROAD) == 12 and sum(ROAD.values()) == 57
seen = {"A"}
for _ in TOWN:
    seen |= {v for r in ROAD for v in r if set(r) & seen}
assert seen == set(TOWN)


def side(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


for r, s in combinations(ROAD, 2):
    if not set(r) & set(s):
        a, b, p, q = TOWN[r[0]], TOWN[r[1]], TOWN[s[0]], TOWN[s[1]]
        assert not (side(a, b, p) * side(a, b, q) <= 0 and side(p, q, a) * side(p, q, b) <= 0)

ALT = ("A map of eight towns on a grid: A at (0, 0), B at (2, 3), C at (5, 1), D at (6, 5), E at (3, 6), F at (9, 2), "
       "G at (8, 7) and H at (0, 5). Twelve straight roads with their lengths: BE 4, BH 4, DE 4, DG 4, EH 4, AB 5, "
       "AH 5, BC 5, CD 5, CF 5, AC 6 and FG 6.")
POS = {"A": "below", "B": "below right", "C": "below", "D": "above left", "E": "above", "F": "right", "G": "above",
       "H": "above"}


@figure("c7-gopt-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.grid(0, 9, 0, 7)
    for r, km in ROAD.items():
        p, q = TOWN[r[0]], TOWN[r[1]]
        c.segment(p, q, width=1.0)
    for r, km in ROAD.items():
        p, q = TOWN[r[0]], TOWN[r[1]]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.circle(m, 0.3, color="white", fill="white", width=0.3)
        c.label(m, str(km), pos="center", size="footnotesize")
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.4, color="accent")
