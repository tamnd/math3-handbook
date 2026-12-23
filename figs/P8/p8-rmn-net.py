"""P8, Chapter 6, fig:rmn-net. A maximal packing of the closed unit disc is a net.

The program draws points of the disc with a fixed seed and keeps each one with distances of at least 0.5 from the points
before. Then it adds the point of the disc that is farthest from the list, until no point has a distance of at least 0.5.
The farthest point is a point with the same distance from three points of the list, a point of the unit circle with the
same distance from two of them, or a point of the unit circle opposite to one of them. The program checks the distances,
the covering, and the bounds 4 and 25 for the number of points.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.5


def corners(pts):
    out = [-p / np.linalg.norm(p) for p in pts]
    for p, q in itertools.combinations(pts, 2):
        d, m = q - p, (q @ q - p @ p) / 2  # the line <d, x> = m
        foot, up = m * d / (d @ d), np.array([-d[1], d[0]]) / np.linalg.norm(d)
        rest = 1 - foot @ foot
        if rest >= 0:
            out += [foot + s * math.sqrt(rest) * up for s in (1, -1)]
    for p, q, r in itertools.combinations(pts, 3):
        mat = np.array([q - p, r - p])
        if abs(np.linalg.det(mat)) > 1e-9:
            c = np.linalg.solve(mat, [(q @ q - p @ p) / 2, (r @ r - p @ p) / 2])
            if c @ c <= 1:
                out.append(c)
    return np.array(out)


def farthest(pts):
    c = corners(pts)
    d = np.min(np.linalg.norm(c[:, None] - np.array(pts)[None], axis=2), axis=1)
    return c[np.argmax(d)], d.max()


rng = np.random.default_rng(3)
PTS = [np.array([0.1, 0.05])]
for _ in range(60):
    x = rng.uniform(-1, 1, 2)
    if x @ x <= 1 and min(np.linalg.norm(x - p) for p in PTS) >= EPS:
        PTS.append(x)
while farthest(PTS)[1] >= EPS:
    PTS.append(farthest(PTS)[0])
K = len(PTS)
assert min(np.linalg.norm(p - q) for p, q in itertools.combinations(PTS, 2)) >= EPS - 1e-9
assert all(p @ p <= 1 + 1e-9 for p in PTS) and farthest(PTS)[1] < EPS
assert K == 12
assert EPS**-2 <= K <= (1 + 2 / EPS) ** 2

ALT = ("Two panels with the same points of the unit disc. (a) Circles of radius 0.5 around the points overlap and "
       "cover the unit disc. (b) Circles of radius 0.25 around the points do not overlap and lie in the dashed "
       "circle of radius 1.25.")


@figure("p8-rmn-net", size=(0.85 * FULL, 2.1), panels=2, alt=ALT)
def net(a, b):
    for c in (a, b):
        c.circle((0, 0), 1, color="ink", width=1.3)
        for p in PTS:
            c.circle(tuple(p), EPS if c is a else EPS / 2, color="accent", width=0.6)
            c.point(tuple(p), color="ink", r=1.4)
    b.circle((0, 0), 1 + EPS / 2, color="muted", width=0.8, dash="dashed")
    a.caption = r"radius $\varepsilon$"
    b.caption = r"radius $\varepsilon/2$"
