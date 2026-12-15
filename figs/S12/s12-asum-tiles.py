"""S12, Chapter 2, fig:asum-tiles. The three floors with one regular tile: equilateral triangles (6 at a point),
squares (4 at a point) and regular hexagons (3 at a point). One meeting point in each floor is marked.

Method: each floor is cut out of a lattice of tiles (side 1, side 0.6 for the hexagons) and kept to the tiles whose
centres lie in a box. In each floor a corner of the tiles is at the origin.
The code checks k x (interior angle) = 360 for (k, n) = (6, 3), (4, 4) and (3, 6).
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, PALE, kid, regular  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

for k, n in ((6, 3), (4, 4), (3, 6)):
    assert abs(k * (n - 2) * 180 / n - 360) < 1e-9
H = math.sqrt(3) / 2
BOX = 1.45


def keep(p):
    return abs(p[0]) <= BOX + 1e-9 and abs(p[1]) <= BOX + 1e-9


def triangles():
    out = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            o = np.array((i + 0.5 * j, j * H))
            up = [o, o + (1, 0), o + (0.5, H)]
            down = [o + (1, 0), o + (1.5, H), o + (0.5, H)]
            out += [up, down]
    return [t for t in out if keep(sum(t) / 3)]


def squares():
    return [[np.array(p) for p in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            for i in range(-2, 2) for j in range(-2, 2)]


def hexagons(side=0.6):
    out = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            cen = np.array((-side + 1.5 * side * i, 2 * H * side * j + H * side * (i % 2)))
            out.append(regular(6, cen, side, start=0))
    return [h for h in out if keep(sum(h) / 6)]


@figure("s12-asum-tiles", size=(WIDE, 1.9), panels=3, share=True, alt="Three floors. The first is covered with equilateral triangles, six at each point. The second with squares, four at each point. The third with regular hexagons, three at each point. One meeting point in each floor is marked with a dot.")
def asum_tiles(*cs):
    floors = (triangles(), squares(), hexagons())
    for c, tiles in zip(cs, floors):
        kid(c)
        for k, t in enumerate(tiles):
            c.polygon(t, color="ink", width=0.8, fill=LIGHT if k % 2 else PALE)
    cs[0].point((0.0, 0.0))
    cs[1].point((0.0, 0.0))
    cs[2].point((0.0, 0.0))
