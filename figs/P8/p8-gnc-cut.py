"""P8, Chapter 12, fig:gnc-cut. A greedy cut of 900 points with N = 4.

F(H) is the number of points of H, a = 0.75 and r = 5. Three times the program takes the point t of the rest for which
the ball of radius a / r around t holds the most points of the rest, and then takes away the ball of radius a. It checks
that the centres have distances of at least a, that the pieces are disjoint, and that no small ball of the rest has more
points than the small ball of the last piece.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(12)
A, R, N = 0.75, 5, 4
CLOUDS = [((-0.9, 0.2), 0.36, 330), ((0.15, 0.42), 0.34, 260), ((1.15, -0.3), 0.3, 160), ((0.2, -0.4), 0.7, 150)]
P = np.concatenate([rng.normal(m, s, (k, 2)) for m, s, k in CLOUDS])
assert len(P) == 900
D = np.linalg.norm(P[:, None] - P[None], axis=2)
rest = np.ones(900, dtype=bool)
CENTRES, PIECES, BEST = [], [], []
for _ in range(N - 1):
    small = ((D < A / R) & rest).sum(axis=1) * rest
    t = int(small.argmax())
    BEST.append(int(small[t]))
    piece = rest & (D[t] < A)
    CENTRES.append(t)
    PIECES.append(piece)
    rest = rest & ~piece
assert all(D[s, t] >= A for i, s in enumerate(CENTRES) for t in CENTRES[:i])
assert sum(p.sum() for p in PIECES) + rest.sum() == 900 and rest.any()
assert BEST == sorted(BEST, reverse=True) and (((D < A / R) & rest).sum(axis=1) * rest).max() <= BEST[-1]
INSIDE = (P[:, 0] > -2.2) & (P[:, 0] < 2.4) & (P[:, 1] > -1.6) & (P[:, 1] < 1.45)
assert (~INSIDE).sum() == 14 and rest[~INSIDE].all()   # the caption names the points outside the picture

ALT = ("Many dots in the plane. Three circles of the same size with the numbers 1, 2 and 3 overlap. The dots in "
       "the circles have three different colours by piece, and the dots outside are small.")


@figure("p8-gnc-cut", size=(0.72 * FULL, 2.1), alt=ALT)
def cut(c):
    c.view(-2.2, 2.4, -1.6, 1.45)
    dots = lambda mask: [(float(x), float(y)) for x, y in P[mask] if -2.2 < x < 2.4 and -1.6 < y < 1.45]
    c.scatter(dots(rest), color="muted", r=0.45)
    for t, piece, colour in zip(CENTRES, PIECES, ("accent", "ink", "muted")):
        c.scatter(dots(piece), color=colour, r=0.8)
        c.circle(tuple(map(float, P[t])), A, color="ink", width=0.8)
    for i, t in enumerate(CENTRES, 1):
        c.label(tuple(map(float, P[t])), f"\\mathbf{{{i}}}", pos="center", halo=True)
