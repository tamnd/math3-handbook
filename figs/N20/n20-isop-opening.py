"""N20, Chapter 7, fig:isop-opening. Regular polygons with 3, 4, 6 and 12 sides and a disc, all with the boundary length 2 pi.

The program computes the areas from the corners, compares them with 2 pi^2 / (2 k tan(pi / k)) and with the table of the chapter, and
checks that they grow.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def polygon(k):
    r = 2 * math.pi / k / (2 * math.sin(math.pi / k))
    t = 2 * math.pi * (np.arange(k) - 0.5) / k - math.pi / 2
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=1)


def area(p):
    q = np.roll(p, -1, axis=0)
    return abs((p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]).sum()) / 2


KS = (3, 4, 6, 12)
AREAS = [area(polygon(k)) for k in KS] + [math.pi]
for k, a, w in zip(KS, AREAS, (1.899, 2.467, 2.849, 3.069)):
    p = polygon(k)
    assert abs(np.linalg.norm(p - np.roll(p, -1, axis=0), axis=1).sum() - 2 * math.pi) < 1e-9
    assert abs(a - w) < 5.01e-4 and abs(a - math.pi ** 2 / (k * math.tan(math.pi / k))) < 1e-9
assert AREAS == sorted(AREAS)
ALT = ("Five figures stand in a row on one line: an equilateral triangle, a square, a regular hexagon, a regular polygon with 12 "
       "sides and a disc. Below them are the areas 1.899, 2.467, 2.849, 3.069 and 3.142.")


@figure("n20-isop-opening", size=(FULL * 0.95, 1.35), alt=ALT)
def draw(a):
    x = 0
    for k, s in zip(KS + (0,), AREAS):
        t = np.linspace(0, 2 * math.pi, 121)[:-1]
        p = polygon(k) if k else np.stack([np.cos(t), np.sin(t)], axis=1)
        p = p - (0, p[:, 1].min())
        w = p[:, 0].max()
        x += w
        a.path(p + (x, 0), closed=True, color="accent", width=1.2, fill=tint("accent", 0.8), layer=1)
        a.label((x, 0), f"{s:.3f}", pos="below", gap=5)
        x += w + 0.45
