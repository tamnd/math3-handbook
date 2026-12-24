"""P8, Chapter 10, fig:chn-levels. All links of the chains for 200 points in the plane.

The points are a sample with a fixed seed: Gaussian in a disk of radius 2.2. The nets are greedy, and the net k is the
first one with a radius of at most 2^(-k) times the radius of the first point. The parent of a point of the net k is the
nearest point of the net k - 1. The program checks the radii, and that a link of the net k has a length of at most the
radius of the net k - 1.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(7)
CLOUD = rng.standard_normal((400, 2))
CLOUD = CLOUD[np.hypot(*CLOUD.T) < 2.2][:200]
assert len(CLOUD) == 200
order = [int(np.argmin(np.hypot(*CLOUD.T)))]
dist = np.hypot(*(CLOUD - CLOUD[order[0]]).T)
START = float(dist.max())
NETS = [CLOUD[order]]
for k in (1, 2, 3):
    while dist.max() > START / 2**k:
        order.append(int(np.argmax(dist)))
        dist = np.minimum(dist, np.hypot(*(CLOUD - CLOUD[order[-1]]).T))
    NETS.append(CLOUD[order])

LINKS, LONGEST = [], []
for k in (1, 2, 3):
    links = []
    for p in NETS[k]:
        gap = np.hypot(*(NETS[k - 1] - p).T)
        assert gap.min() <= START / 2 ** (k - 1)
        links.append((p, NETS[k - 1][int(np.argmin(gap))], float(gap.min())))
    LINKS.append(links)
    LONGEST.append(max(x[2] for x in links))
assert LONGEST[0] > LONGEST[1] > LONGEST[2]
assert len(NETS[1]) < len(NETS[2]) < len(NETS[3]) < 200

ALT = ("Three copies of a cloud of 200 grey points. (a) A few dots are joined to one central dot by long segments. "
       "(b) More dots are joined to the dots of the first net by shorter segments. (c) Many dots with short segments.")


@figure("p8-chn-levels", size=(FULL, 1.95), panels=3, alt=ALT)
def levels(*panels):
    for k, c in enumerate(panels, 1):
        c.points([(float(x), float(y)) for x, y in CLOUD], color="muted", r=0.55)
        for p, q, length in LINKS[k - 1]:
            if length > 0:
                c.segment(tuple(map(float, p)), tuple(map(float, q)), color="accent", width=0.8)
        c.points([(float(x), float(y)) for x, y in NETS[k]], color="ink", r=1.3)
        c.caption = f"$k = {k}$"
