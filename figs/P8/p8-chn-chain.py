"""P8, Chapter 10, fig:chn-chain. The chain of one point through four nets.

The set is a region in the plane with the boundary r(u) = 1 + 0.18 cos(3u) + 0.1 sin(2u), stretched by 1.15 in the
first coordinate. The program takes a grid of points in it with step 0.025 and builds nets by the greedy rule from the
point (-0.7, 0.5): the next point is the grid point that is farthest from all points so far. It takes the first net
with radius at most 0.8, 0.4, 0.2 and 0.1. It checks the radii, and that the chain of the point t has links of length
at most the sum of two radii.
"""

import math
from itertools import pairwise

import numpy as np

from mhb.figlib import FULL, figure


def edge(u):
    return 1 + 0.18 * math.cos(3 * u) + 0.1 * math.sin(2 * u)


RIM = [(1.15 * edge(u) * math.cos(u), edge(u) * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 181).tolist()]
GRID = np.array([(x, y) for x in np.arange(-1.5, 1.5, 0.025).tolist() for y in np.arange(-1.3, 1.3, 0.025).tolist()
                 if math.hypot(x / 1.15, y) <= edge(math.atan2(y, x / 1.15))])
RADII = [0.8, 0.4, 0.2, 0.1]
order = [int(np.argmin(np.hypot(GRID[:, 0] + 0.7, GRID[:, 1] - 0.5)))]
dist = np.hypot(*(GRID - GRID[order[0]]).T)
NETS = []
for r in RADII:
    while dist.max() > r:
        order.append(int(np.argmax(dist)))
        dist = np.minimum(dist, np.hypot(*(GRID - GRID[order[-1]]).T))
    NETS.append(GRID[order])
SIZES = [len(net) for net in NETS]
assert SIZES == sorted(set(SIZES))

T = np.array([-0.7, -0.025])
CHAIN = []
for r, net in zip(RADII, NETS):
    gap = np.hypot(*(net - T).T)
    CHAIN.append(net[int(np.argmin(gap))])
    assert gap.min() <= r + 0.018
for k in range(1, 4):
    assert np.hypot(*(CHAIN[k] - CHAIN[k - 1])) <= RADII[k] + RADII[k - 1]
assert len({tuple(p) for p in CHAIN}) == 4

ALT = ("Four copies of a region in the plane with a cross at a point t. From left to right the region has more and "
       "more dots, and a circle around the dot nearest to t gets smaller. A polygon goes from dot to dot towards the "
       "cross.")


@figure("p8-chn-chain", size=(FULL, 1.6), panels=4, alt=ALT)
def chain(*panels):
    for k, c in enumerate(panels):
        c.view(-1.55, 1.65, -1.3, 1.35)
        c.region(RIM, color="muted", k=0.88)
        c.points([(float(x), float(y)) for x, y in NETS[k]], color="ink", r=0.7)
        near = tuple(map(float, CHAIN[k]))
        c.circle(near, RADII[k], color="accent", width=0.7)
        if k:
            steps = [tuple(map(float, p)) for p in CHAIN[:k + 1]]
            for p, q in pairwise(steps):
                c.segment(p, q, color="accent", width=1.1)
            c.points(steps[:-1], color="accent", r=1.1)
        c.point(near, color="accent", r=2.0 - 0.3 * k)
        x, y = map(float, T)
        for s in (-1, 1):
            c.segment((x - 0.06, y - 0.06 * s), (x + 0.06, y + 0.06 * s), color="ink", width=1.0)
        c.caption = f"radius ${RADII[k]}$"
