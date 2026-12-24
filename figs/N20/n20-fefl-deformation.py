"""N20, Chapter 9, fig:fefl-deformation. The unit circle and its image on the grid of side 1/2.

The program pushes the circle from the centers of the squares, and checks that the image has the length 8 and the area 3, and that the
regions between the two curves have the area 0.489.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.5
A = np.linspace(0, 2 * math.pi, 7201)
CIRCLE = np.stack([np.cos(A), np.sin(A)], axis=1)
QUARTER = [(1, 0), (1, 0.5), (0.5, 0.5), (0.5, 1)]
CORNERS = [(math.cos(k * math.pi / 2) * x - math.sin(k * math.pi / 2) * y, math.sin(k * math.pi / 2) * x + math.cos(k * math.pi / 2) * y)
           for k in range(4) for x, y in QUARTER]


def push(p):
    cell = np.floor(p / EPS) + 0.5
    u = p / EPS - cell
    return EPS * (cell + u / (2 * np.abs(u).max(axis=1, keepdims=True)))


def area(p):
    x, y = np.asarray(p).T
    return (x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2


def distance(p, q, r):
    """The distance of the points p from the segment from q to r."""
    q, r = np.asarray(q), np.asarray(r)
    s = np.clip((p - q) @ (r - q) / ((r - q) @ (r - q)), 0, 1)
    return np.hypot(*(p - q - s[:, None] * (r - q)).T)


IMAGE = push(CIRCLE[5:-5:10])
near = np.min([distance(IMAGE, CORNERS[k], CORNERS[(k + 1) % 16]) for k in range(16)], axis=0)
assert near.max() < 1e-9
assert np.isclose(sum(math.dist(CORNERS[k], CORNERS[(k + 1) % 16]) for k in range(16)), 8) and np.isclose(area(CORNERS), 3)


def arc(a, b, corner):
    return [(math.cos(t), math.sin(t)) for t in np.linspace(a, b, 41)] + [corner]


PARTS = []
for k in range(4):
    q, c, s = k * math.pi / 2, *((1, 0), (0, 1), (-1, 0), (0, -1))[k]
    for a, b, (x, y) in ((0, math.pi / 6, (1, 0.5)), (math.pi / 6, math.pi / 3, (0.5, 0.5)), (math.pi / 3, math.pi / 2, (0.5, 1))):
        PARTS.append(arc(q + a, q + b, (c * x - s * y, s * x + c * y)))
assert np.isclose(sum(abs(area(p)) for p in PARTS), 0.489, atol=1e-3)
ALT = ("Two panels with a grid of squares. (a) The unit circle on the grid, with a dot in the center of each square. (b) The same circle, "
       "thin, and a thick closed path along the edges of the grid with sixteen edges. The regions between the two curves are shaded.")


@figure("n20-fefl-deformation", size=(FULL * 0.95, 2.5), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.grid(-1, 1, -1, 1, 0.5, color="muted", width=0.4)
    for x in (-0.75, -0.25, 0.25, 0.75):
        for y in (-0.75, -0.25, 0.25, 0.75):
            one.point((x, y), color="muted", r=1.1)
    one.path(CIRCLE[::50], closed=True, color="series1", width=1.5)
    one.arrow(CIRCLE[900], CIRCLE[950], color="series1", width=1.5)
    one.label((math.sqrt(0.5), math.sqrt(0.5)), "T", pos="above right", color="series1", gap=4)
    for p in PARTS:
        two.region(p, color="series2", k=0.8)
    two.path(CIRCLE[::50], closed=True, color="series1", width=0.9)
    two.path(CORNERS, closed=True, color="series2", width=1.8)
    two.arrow((1, 0.2), (1, 0.3), color="series2", width=1.8)
    two.label((1, 0.25), "P", pos="right", color="series2", gap=5)
