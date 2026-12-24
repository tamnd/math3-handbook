"""P8, Chapter 12, fig:gnc-sequence. Three sets of an admissible sequence for a region with a thin part.

The region is the union of a disc of radius 1 around (-1, 0) and a thin tail to the right. The program takes a grid of
points in it, starts at the point with the least largest distance, and adds each time the grid point that is farthest
from all points so far. It stops at 1, 4 and 16 points. It checks that the sets increase and that the largest distance
decreases. The small points are a part of the grid.
"""

import numpy as np

from mhb.figlib import FULL, figure


def half(x):
    """Half of the height of the region over x."""
    disc = np.sqrt(np.maximum(0, 1 - (x + 1) ** 2))
    tail = np.where((x > -0.9) & (x < 2.4), 0.16 * (1 - x / 3.4), 0)
    return np.maximum(disc, tail)


xs = np.linspace(-2, 2.399, 240)
RIM = [(float(x), float(h)) for x, h in zip(xs, half(xs))]
RIM += [(x, -y) for x, y in reversed(RIM)]
g = np.arange(-2, 2.4, 0.05)
GRID = np.array([(x, y) for x in g for y in np.arange(-1, 1.001, 0.05) if abs(y) <= half(np.array(x)) - 0.01])
D = np.linalg.norm(GRID[:, None] - GRID[None], axis=2)
order = [int(D.max(axis=1).argmin())]
dist = D[order[0]].copy()
SETS, WIDE = [], []
for size in (1, 4, 16):
    while len(order) < size:
        order.append(int(dist.argmax()))
        dist = np.minimum(dist, D[order[-1]])
    SETS.append(list(order))
    WIDE.append(float(dist.max()))
assert [len(s) for s in SETS] == [1, 4, 16] and all(set(s) <= set(t) for s, t in zip(SETS, SETS[1:]))
assert WIDE == sorted(WIDE, reverse=True) and WIDE[2] < 0.6
rng = np.random.default_rng(8)
SMALL = sorted(set(rng.permutation(len(GRID))[:110].tolist()) - set(order))

ALT = ("Three copies of a disc with a thin tail to the right, with many small dots. In the first one all dots are joined "
       "to one large dot, in the second one to the nearest of 4 large dots, in the third one to the nearest of 16. The "
       "segments get shorter.")


@figure("p8-gnc-sequence", size=(FULL, 1.35), panels=3, alt=ALT)
def sequence(*panels):
    for n, c in enumerate(panels):
        c.view(-2.15, 2.55, -1.15, 1.15)
        c.region(RIM, color="muted", k=0.88)
        for i in SMALL:
            near = SETS[n][int(D[i, SETS[n]].argmin())]
            c.segment(tuple(map(float, GRID[i])), tuple(map(float, GRID[near])), color="muted", width=0.4)
        c.scatter([tuple(map(float, GRID[i])) for i in SMALL], color="ink", r=0.6)
        c.points([tuple(map(float, GRID[i])) for i in SETS[n]], color="accent", r=1.9)
        c.caption = f"$T_{n}$"
