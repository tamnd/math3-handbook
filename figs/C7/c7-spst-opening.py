"""C7, Chapter 3, fig:spst-opening. The net of strings of the eight towns, held at the knot A.

The program finds the distances from A and from G by complete relaxation. Left: each knot hangs as low as the strings
allow, so its depth is the distance from A. Right: A and G are pulled 15 apart, and each other knot is as high as
possible, so its depth is 15 minus the distance to G. The program checks for both nets that no string is longer than
allowed, and it finds the tight strings."""

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = "ABCDEFGH"


def distances(s):
    d = {v: 0 if v == s else 99 for v in V}
    for _ in V:
        for r, km in ROAD.items():
            for u, w in (r, r[::-1]):
                d[w] = min(d[w], d[u] + km)
    return d


LOW = distances("A")
HIGH = {v: 15 - d for v, d in distances("G").items()}
assert LOW == {"A": 0, "B": 5, "C": 6, "D": 11, "E": 9, "F": 11, "G": 15, "H": 5}
assert HIGH == {"A": 0, "B": 3, "C": 6, "D": 11, "E": 7, "F": 9, "G": 15, "H": 3}


def tight(p):
    assert all(abs(p[r[0]] - p[r[1]]) <= km for r, km in ROAD.items())
    return [r for r, km in ROAD.items() if abs(p[r[0]] - p[r[1]]) == km]


assert sorted(tight(LOW)) == ["AB", "AC", "AH", "BE", "CD", "CF", "DG", "EH"]
assert sorted(tight(HIGH)) == ["AC", "BE", "CD", "DE", "DG", "EH", "FG"]
assert sorted(set(tight(LOW)) & set(tight(HIGH))) == ["AC", "BE", "CD", "DG", "EH"]

ALT = ("Two drawings of the net of eight knots with a scale of depth from 0 to 15. (a) A is at 0, B and H at 5, C at 6, "
       "E at 9, D and F at 11, G at 15. The strings AB, AC, AH, BE, CD, CF, DG and EH are thick, and BC, BH, DE and FG "
       "are thin and dashed. (b) A is at 0, B and H at 3, C at 6, E at 7, F at 9, D at 11, G at 15. The strings AC, BE, "
       "CD, DE, DG, EH and FG are thick, and AB, AH, BC, BH and CF are thin and dashed.")
X = {"A": 4, "B": 3, "C": 6, "D": 5.5, "E": 2, "F": 8, "G": 5.5, "H": 1}
POS = {"A": "above", "B": "right", "C": "right", "D": "left", "E": "left", "F": "right", "G": "below", "H": "left"}


def net(c, p, side):
    for y in (0, 5, 10, 15):
        c.segment((-0.6, -y), (9, -y), color="light", width=0.4)
        c.label((-0.8, -y), str(y), pos="left", size="scriptsize", color="muted")
    for r in ROAD:
        a, b = (X[r[0]], -p[r[0]]), (X[r[1]], -p[r[1]])
        if r in tight(p):
            c.segment(a, b, color="accent", width=1.6)
        else:
            c.segment(a, b, color="ink", width=0.5, dash="dashed")
    for v in V:
        c.point((X[v], -p[v]), v, pos=side.get(v, POS[v]), r=2.0, size="footnotesize")


@figure("c7-spst-opening", size=(FULL, 3.3), panels=2, alt=ALT)
def opening(a, b):
    net(a, LOW, {"B": "above right"})
    a.caption = "all knots hang down from A"
    net(b, HIGH, {})
    b.caption = "A and G pulled apart"
