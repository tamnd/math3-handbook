"""D5, Chapter 11, fig:asm-opening. The seven codewords of weight 3 of the [7, 4] Hamming code and the plane of order 2.

A word is in the code if the numbers of its nonzero positions have the binary sum zero. The program finds the words of
weight 3 and names their supports a to g. In the plane the points 1, 2 and 3 are the middles of the sides of a triangle
with the center 4. The program checks that six supports are straight and that the seventh one, 123, is the circle.
"""

from itertools import combinations
from math import dist, sqrt

from mhb.figlib import FULL, figure

LINES = [t for t in combinations(range(1, 8), 3) if t[0] ^ t[1] ^ t[2] == 0]
assert ["".join(map(str, t)) for t in LINES] == ["123", "145", "167", "246", "257", "347", "356"]
NAMES = dict(zip(LINES, "abcdefg"))
P = {5: (-sqrt(3), -1), 6: (sqrt(3), -1), 7: (0, 2), 4: (0, 0)}
for m, (u, v) in {3: (5, 6), 2: (5, 7), 1: (6, 7)}.items():
    P[m] = tuple((a + b) / 2 for a, b in zip(P[u], P[v]))


def flat(t):
    (a, b), (c, d), (e, f) = (P[v] for v in t)
    return abs((c - a) * (f - b) - (d - b) * (e - a)) < 1e-9


assert [t for t in LINES if not flat(t)] == [(1, 2, 3)]
assert all(abs(dist(P[v], (0, 0)) - 1) < 1e-9 for v in (1, 2, 3))
assert all(sum(set(p) <= set(t) for t in LINES) == 1 for p in combinations(range(1, 8), 2))

ALT = ("Left: a grid with seven rows a to g and seven columns 1 to 7. The filled cells are a: 1, 2, 3; b: 1, 4, 5; "
       "c: 1, 6, 7; d: 2, 4, 6; e: 2, 5, 7; f: 3, 4, 7; g: 3, 5, 6. Right: a triangle with the points 5, 6 and 7 at its "
       "corners, 3, 2 and 1 at the middles of its sides and 4 at the center. The three sides, the three lines "
       "through the center and the circle through 1, 2 and 3 have the letters of the rows.")


@figure("d5-asm-opening", size=(FULL, 2.6), aspect="equal", panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def opening(grid, plane):
    for i, t in enumerate(LINES):
        for j in range(1, 8):
            grid.polygon([(j - 1, -i), (j, -i), (j, 1 - i), (j - 1, 1 - i)], color="muted", width=0.5,
                         fill="accent" if j in t else "white")
        grid.label((-0.15, 0.5 - i), NAMES[t], pos="left", size="footnotesize")
    for j in range(1, 8):
        grid.label((j - 0.5, 1.05), str(j), pos="above", size="footnotesize", color="muted")
    plane.circle((0, 0), 1, color="accent", width=1.1)
    for t in LINES[1:]:
        a, b = max(combinations(t, 2), key=lambda uv: dist(P[uv[0]], P[uv[1]]))
        plane.segment(P[a], P[b], color="accent", width=1.1)
    where = {5: "left", 6: "right", 7: "above", 3: "below", 2: "above left", 1: "above right"}
    for v, p in P.items():
        plane.point(p, color="ink", r=2.6)
        if v != 4:
            plane.label(p, str(v), pos=where[v], size="footnotesize", gap=5)
    plane.label((0.1, 0.02), "4", pos="right", size="footnotesize", gap=4)
    spots = {(1, 2, 3): (0.42, 0.72), (1, 4, 5): (-1.12, -0.46), (2, 4, 6): (1.12, -0.46), (3, 4, 7): (0.14, 1.28),
             (3, 5, 6): (-0.95, -1.17), (2, 5, 7): (-1.5, -0.2), (1, 6, 7): (1.5, -0.2)}
    for t, p in spots.items():
        plane.label(p, NAMES[t], pos="center", size="footnotesize", color="accent", gap=0)
