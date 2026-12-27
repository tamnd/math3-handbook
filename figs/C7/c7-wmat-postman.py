"""C7, Chapter 5, fig:wmat-postman. A shortest walk through all twelve roads of the map.

The program checks that the walk is closed, that it uses AH and DE twice and each other road once, that it has 57 + 9 = 66
km, and by a complete search over the pairs of the towns of odd degree that 9 is the least cost of a T-join."""

from collections import Counter

from mhb.figlib import WIDE, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
WALK = "AHACDEHBCFGDEBA"
STEPS = ["".join(sorted(p)) for p in zip(WALK, WALK[1:])]
USE = Counter(STEPS)
assert WALK[0] == WALK[-1] and set(USE) == set(ROAD) and len(STEPS) == 14
assert {r for r, k in USE.items() if k == 2} == {"AH", "DE"} and max(USE.values()) == 2
assert sum(ROAD[r] for r in STEPS) == 66 == sum(ROAD.values()) + 9
T = [v for v in TOWN if sum(v in r for r in ROAD) % 2]
assert T == ["A", "D", "E", "H"]
DIST = {(a, b): 0 if a == b else ROAD.get(a + b, ROAD.get(b + a, 99)) for a in TOWN for b in TOWN}
for w in TOWN:
    for a in TOWN:
        for b in TOWN:
            DIST[a, b] = min(DIST[a, b], DIST[a, w] + DIST[w, b])
assert [DIST["A", "H"] + DIST["D", "E"], DIST["A", "E"] + DIST["D", "H"], DIST["A", "D"] + DIST["E", "H"]] == [9, 17, 15]

ALT = ("The map of the eight towns with an arrow and a number on each road. The walk goes 1 from A to H, 2 from H to A, 3 from A to C, "
       "4 from C to D, 5 from D to E, 6 from E to H, 7 from H to B, 8 from B to C, 9 from C to F, 10 from F to G, 11 from G to D, "
       "12 from D to E, 13 from E to B and 14 from B to A. The roads AH and DE are double lines, one solid and one dashed.")
POS = {"A": "below", "B": "right", "C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}


@figure("c7-wmat-postman", size=(WIDE, 3.3), alt=ALT)
def postman(c):
    seen = Counter()
    for k, (a, b) in enumerate(zip(WALK, WALK[1:]), 1):
        r = "".join(sorted(a + b))
        p, q = TOWN[r[0]], TOWN[r[1]]
        length = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        shift = 0.0 if USE[r] == 1 else 0.17 if seen[r] == 0 else -0.17
        if r == "AH":
            shift += 0.17
        n = (-(q[1] - p[1]) / length * shift, (q[0] - p[0]) / length * shift)
        p, q = TOWN[a], TOWN[b]
        u = ((q[0] - p[0]) / length, (q[1] - p[1]) / length)
        s = (p[0] + n[0] + 0.18 * u[0], p[1] + n[1] + 0.18 * u[1])
        t = (q[0] + n[0] - 0.18 * u[0], q[1] + n[1] - 0.18 * u[1])
        c.arrow(s, t, color="accent" if USE[r] == 2 else "ink", width=1.2 if USE[r] == 2 else 0.9,
                dash="dashed" if seen[r] else "solid")
        f = 0.5 if USE[r] == 1 else 0.38 if seen[r] == 0 else 0.62
        if a > b and USE[r] == 2:
            f = 1 - f
        m = (s[0] + f * (t[0] - s[0]), s[1] + f * (t[1] - s[1]))
        c.circle(m, 0.27, color="white", fill="white", width=0.3)
        c.label(m, str(k), pos="center", size="scriptsize")
        seen[r] += 1
    for v, p in TOWN.items():
        c.point(p, v, pos=POS[v], r=2.4)
