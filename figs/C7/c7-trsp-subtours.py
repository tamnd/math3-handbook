"""C7, Chapter 12, fig:trsp-subtours. Two round trips that satisfy all degree equations, and the cut between them.

The program checks the lengths 18 and 20, the two edges at each town, and that no edge crosses the cut."""

from math import atan2, cos, pi, sin

from mhb.figlib import figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
FIRST, SECOND = ["AB", "BE", "EH", "AH"], ["CD", "DG", "FG", "CF"]
assert sum(ROAD[r] for r in FIRST) == 18 and sum(ROAD[r] for r in SECOND) == 20
assert all(sum(v in r for r in FIRST + SECOND) == 2 for v in TOWN)
U = "ABEH"
assert not [r for r in FIRST + SECOND if (r[0] in U) != (r[1] in U)]
CROSS = sorted(r for r in ROAD if (r[0] in U) != (r[1] in U))
assert CROSS == ["AC", "BC", "DE"]

# The dashed curve has the distance 0.75 from the convex polygon A, B, E, H.
HULL, R, CURVE = [TOWN[v] for v in U], 0.75, []
for i, p in enumerate(HULL):
    o, q = HULL[i - 1], HULL[(i + 1) % 4]
    a0 = atan2(p[1] - o[1], p[0] - o[0]) - pi / 2
    a1 = atan2(q[1] - p[1], q[0] - p[0]) - pi / 2
    turn = (a1 - a0) % (2 * pi)
    assert 0 < turn < pi  # the polygon is convex
    CURVE += [(p[0] + R * cos(a0 + turn * k / 12), p[1] + R * sin(a0 + turn * k / 12)) for k in range(13)]

ALT = ("The map of the eight towns. The thick roads AB, BE, EH and AH form one round trip on the left, and CD, DG, FG "
       "and CF form another one on the right. A dashed closed curve surrounds A, B, E and H. Only the thin roads AC, BC "
       "and DE cross it. The thin road BH is inside it.")
POS = {"A": "left", "B": "left", "C": "below", "D": "left", "E": "below", "F": "right", "G": "above", "H": "left"}


@figure("c7-trsp-subtours", size=(4.0, 2.8), alt=ALT)
def subtours(c):
    for r in ROAD:
        on = r in FIRST + SECOND
        c.segment(TOWN[r[0]], TOWN[r[1]], color="accent" if on else "muted", width=1.8 if on else 0.5)
    c.path([*CURVE, CURVE[0]], color="second", width=1.2, dash="dashed")
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.2)
    c.text((1.1, 7.35), "18 km", size="footnotesize")
    c.text((7.2, 3.6), "20 km", size="footnotesize")
