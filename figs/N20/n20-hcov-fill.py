"""N20, Chapter 1, fig:hcov-fill. An open L-shaped set of area 3 after one, two and three rounds of discs.

In each round every square of a grid whose interior lies in the rest gets its inscribed disc. The program checks that
the discs do not overlap and lie in the set, and that each round takes a fixed part of the rest.
"""

import math

from mhb.figlib import FULL, figure, tint

L = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
ROUNDS = []            # the discs (x, y, r) of each round
LEFT = [3.0]
for M in (1, 10, 50):   # the squares have the side 1/M
    OLD = [d for r in ROUNDS for d in r]
    NEW = []
    for i in range(2 * M):
        for j in range(2 * M):
            if i >= M and j >= M:
                continue
            x0, y0, h = i / M, j / M, 1 / M
            if all(math.hypot(max(x0 - x, 0, x - x0 - h), max(y0 - y, 0, y - y0 - h)) >= r - 1e-12 for x, y, r in OLD):
                NEW.append((x0 + h / 2, y0 + h / 2, h / 2))
    ROUNDS.append(NEW)
    LEFT.append(LEFT[-1] - sum(math.pi * r * r for _, _, r in NEW))
ALL = [d for r in ROUNDS for d in r]
assert all(math.hypot(a[0] - b[0], a[1] - b[1]) >= a[2] + b[2] - 1e-9 for k, a in enumerate(ALL) for b in ALL[:k])
assert all(min(x, y) >= r - 1e-12 and max(x, y) <= 2 - r + 1e-12 and min(x, y) <= 1 - r + 1e-12 for x, y, r in ALL)
assert math.isclose(LEFT[1], 3 * (1 - math.pi / 4))
assert all(b < 0.6 * a for a, b in zip(LEFT, LEFT[1:])) and LEFT[3] > 0

ALT = ("The same L-shaped set three times. (a) Three large discs, one in each square of side 1. (b) Many small discs "
       "stand in the corners between the large ones. (c) Tiny discs fill a large part of the places that were left.")


@figure("n20-hcov-fill", size=(FULL * 0.95, 1.85), panels=3, aspect="equal", alt=ALT)
def draw(*panels):
    for k, c in enumerate(panels):
        c.path(L, color=None, closed=True, fill=tint("accent", 0.88), layer=0)
        for r in ROUNDS[:k + 1]:
            for x, y, s in r:
                c.circle((x, y), s, n=24, color=None, fill=tint("accent", 0.3), layer=0)
        c.path(L, color="ink", width=0.8, closed=True)
