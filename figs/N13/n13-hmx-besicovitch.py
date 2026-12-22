"""N13, Chapter 1, fig:hmx-besicovitch. Five discs through a point, and discs chosen as in the covering proof.

Left: five closed discs with radii from 1 to 1.3 hold the point p = 0. No disc holds the center of another one, so each
angle at p between two centers is above 60 degrees. The program asserts that the smallest one is 70 degrees. Right: 40 points
in a rectangle, each the center of a disc. The program chooses discs as in the proof, each time the first point not yet
covered whose radius is above 3/4 of the largest radius left. It asserts that the chosen discs cover all the points,
counts the largest overlap at the crossings of the circles, and colors the discs one after the other.
"""

import math
import random

from mhb.figlib import FULL, figure

RADII = (1.0, 1.3, 1.1, 1.2, 1.05)
ANGLES = (90, 160, 233, 303, 19)
DIST = (0.98, 1.28, 1.08, 1.17, 1.03)
CENTERS = [(d * math.cos(math.radians(a)), d * math.sin(math.radians(a))) for d, a in zip(DIST, ANGLES)]

for i in range(5):
    assert DIST[i] < RADII[i]
    for j in range(i):
        assert math.dist(CENTERS[i], CENTERS[j]) > max(RADII[i], RADII[j])
_s = sorted(ANGLES)
SMALLEST = min([b - a for a, b in zip(_s, _s[1:])] + [_s[0] + 360 - _s[-1]])
assert 60 < SMALLEST == 70

rng = random.Random(5)
POINTS = [(rng.uniform(0, 6), rng.uniform(0, 4)) for _ in range(40)]
R = [rng.uniform(0.45, 1.25) for _ in POINTS]


def choose():
    left, out = list(range(len(POINTS))), []
    while left:
        top = max(R[i] for i in left)
        k = next(i for i in left if R[i] > 0.75 * top)
        out.append(k)
        left = [i for i in left if math.dist(POINTS[i], POINTS[k]) > R[k]]
    return out


CHOSEN = choose()
assert all(any(math.dist(p, POINTS[k]) <= R[k] for k in CHOSEN) for p in POINTS)
for a, i in enumerate(CHOSEN):
    for j in CHOSEN[a + 1:]:
        assert math.dist(POINTS[i], POINTS[j]) > R[i] and R[j] < 4 / 3 * R[i]


def crossings(i, j):
    (x, y), (u, v) = POINTS[i], POINTS[j]
    d = math.dist((x, y), (u, v))
    if not abs(R[i] - R[j]) <= d <= R[i] + R[j]:
        return []
    a = (d * d + R[i] ** 2 - R[j] ** 2) / (2 * d)
    h = math.sqrt(max(R[i] ** 2 - a * a, 0))
    ex, ey = (u - x) / d, (v - y) / d
    return [(x + a * ex - s * h * ey, y + a * ey + s * h * ex) for s in (1, -1)]


SPOTS = [POINTS[k] for k in CHOSEN] + [q for i in CHOSEN for j in CHOSEN if i < j for q in crossings(i, j)]
OVERLAP = max(sum(math.dist(q, POINTS[k]) <= R[k] + 1e-9 for k in CHOSEN) for q in SPOTS)

COLOR = {}
for a, k in enumerate(CHOSEN):
    used = {COLOR[i] for i in CHOSEN[:a] if math.dist(POINTS[i], POINTS[k]) <= R[i] + R[k]}
    COLOR[k] = next(c for c in range(20) if c not in used)
COLORS = 1 + max(COLOR.values())
for a, i in enumerate(CHOSEN):
    for j in CHOSEN[a + 1:]:
        assert COLOR[i] != COLOR[j] or math.dist(POINTS[i], POINTS[j]) > R[i] + R[j]
assert (len(CHOSEN), OVERLAP, COLORS) == (13, 3, 3)

ALT = ("Two panels. Left: five discs of nearly equal size around a common point, with their centers joined to it. The five "
       "centers lie around the point like the corners of a pentagon, and no center is in another disc. Right: many "
       "points in a rectangle, covered by discs around some of them. The discs have a few colors, and discs of one "
       "color do not meet.")


@figure("n13-hmx-besicovitch", size=(FULL * 0.95, 2.4), panels=2, share=False, ratios=(2, 3), alt=ALT)
def besicovitch(left, right):
    for (x, y), r in zip(CENTERS, RADII):
        left.circle((x, y), r, color="accent", width=0.9)
        left.segment((0, 0), (x, y), color="muted", width=0.6)
        left.point((x, y), color="accent", r=1.5)
    left.point((0, 0), "p", pos="below right", size="scriptsize", r=1.8, halo=True)
    names = ("series1", "series2", "series3", "series4", "series5")
    dashes = ("solid", "dashed", "dotted", "solid", "dashed")
    for k in CHOSEN:
        right.circle(POINTS[k], R[k], color=names[COLOR[k]], width=0.9, dash=dashes[COLOR[k]])
    for i, p in enumerate(POINTS):
        right.point(p, color=names[COLOR[i]] if i in COLOR else "ink", r=1.7 if i in COLOR else 1.0)
