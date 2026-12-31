"""G25, Chapter 1, fig:plax-deck. Seven cards with three pictures on each, and the plane that they form.

The cards are L_i = {i, i+1, i+3} modulo 7. The program checks that any two cards share exactly one picture. The right
panel draws the plane with the centre 0, the corners 1, 4, 6 and the middles 3, 5, 2 of the opposite sides. The program
checks that six of the lines are straight in this drawing and that the points 2, 3, 5 of the last one lie on a circle
around 0.
"""

import math

from mhb.figlib import FULL, figure

LINES = [tuple(sorted({i % 7, (i + 1) % 7, (i + 3) % 7})) for i in range(7)]
assert all(len(set(a) & set(b)) == 1 for a in LINES for b in LINES if a != b)

R = 2.0
CORNER = {1: 90, 4: 210, 6: 330}
P = {k: (R * math.cos(math.radians(t)), R * math.sin(math.radians(t))) for k, t in CORNER.items()}
P[0] = (0.0, 0.0)
MIDDLE = {3: (4, 6), 5: (6, 1), 2: (1, 4)}
for m, (a, b) in MIDDLE.items():
    P[m] = ((P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


STRAIGHT = [t for t in LINES if abs(det(*(P[k] for k in t))) < 1e-9]
assert sorted(set(LINES) - set(STRAIGHT)) == [(2, 3, 5)]
assert all(abs(math.hypot(*P[k]) - R / 2) < 1e-9 for k in (2, 3, 5))

ALT = ("Two panels. Left: seven cards in rows of four and three, with the numbers 0 1 3, 1 2 4, 2 3 5, 3 4 6, 0 4 5, "
       "1 5 6 and 0 2 6. Right: a triangle with the corners 1, 4 and 6, the middles 2, 3 and 5 of its sides, the centre "
       "0, the three lines from the corners through the centre, and the circle through 2, 3 and 5.")


@figure("g25-plax-deck", size=(FULL * 0.95, 2.1), panels=2, alt=ALT)
def plot(a, b):
    w, h = 1.15, 1.75
    for i, t in enumerate(LINES):
        x = 1.45 * i if i < 4 else 1.45 * (i - 4) + 0.725
        y = 2.1 if i < 4 else 0.0
        a.rounded_rect(x, y, x + w, y + h, 0.15, color="accent" if t == (2, 3, 5) else "ink", width=0.8)
        for k, (u, v) in zip(t, ((0.3, 0.72), (0.7, 0.5), (0.3, 0.28))):
            a.label((x + u * w, y + v * h), str(k), pos="center")
    for t in STRAIGHT:
        ends = max(((p, q) for p in t for q in t), key=lambda e: math.dist(P[e[0]], P[e[1]]))
        b.segment(P[ends[0]], P[ends[1]], width=0.9)
    b.circle((0.0, 0.0), R / 2, color="accent", width=1.1)
    pos = {0: 60, 1: "above", 2: 150, 3: "below", 4: "below left", 5: 30, 6: "below right"}
    for k, p in P.items():
        b.point(p, str(k), pos=pos[k], r=2.2)
