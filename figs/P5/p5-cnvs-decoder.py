"""P5, Chapter 8, fig:cnvs-decoder. The sets of a decoder and the likely outputs of the codewords.

The space of the output words is a rectangle. The points are codewords, the sets D_m are the cells of the points that
are nearest to them, and the disks have the same radius in both panels. The points are a grid that is moved a little by
numpy.random.default_rng(8). The program checks that on the left each disk lies in its cell, and that on the right each
cell has at most a third of the area of a whole disk.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

WIDE_BOX, HIGH_BOX, RADIUS = 3.0, 2.3, 0.44
rng = np.random.default_rng(8)


def points(cols, rows, move):
    return np.array([((i + 0.5 + move * rng.uniform(-1, 1)) * WIDE_BOX / cols,
                      (j + 0.5 + move * rng.uniform(-1, 1)) * HIGH_BOX / rows) for j in range(rows) for i in range(cols)])


def cell(k, pts):
    """The points of the rectangle that are nearest to pts[k], cut out by one line for each other point."""
    poly = [np.array(v) for v in ((0.0, 0.0), (WIDE_BOX, 0.0), (WIDE_BOX, HIGH_BOX), (0.0, HIGH_BOX))]
    for j, q in enumerate(pts):
        if j == k:
            continue
        side = [float((v - (pts[k] + q) / 2) @ (q - pts[k])) for v in poly]
        new = []
        for a, b, s, t in zip(poly, poly[1:] + poly[:1], side, side[1:] + side[:1]):
            if s <= 0:
                new.append(a)
            if s * t < 0:
                new.append(a + (b - a) * s / (s - t))
        poly = new
    return np.array(poly)


def area(poly):
    x, y = poly[:, 0], poly[:, 1]
    return float(np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)) / 2)


def disk(p):
    t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    return np.column_stack([np.clip(p[0] + RADIUS * np.cos(t), 0, WIDE_BOX),
                            np.clip(p[1] + RADIUS * np.sin(t), 0, HIGH_BOX)])


FEW, MANY = points(3, 2, 0.05), points(8, 6, 0.17)
LEFT, RIGHT = [cell(k, FEW) for k in range(len(FEW))], [cell(k, MANY) for k in range(len(MANY))]
for cells in (LEFT, RIGHT):
    assert np.isclose(sum(area(p) for p in cells), WIDE_BOX * HIGH_BOX)
for p, poly in zip(FEW, LEFT):
    for a, b in zip(poly, np.roll(poly, -1, axis=0)):
        u = (b - a) / np.linalg.norm(b - a)
        assert u[0] * (p - a)[1] - u[1] * (p - a)[0] > RADIUS
assert max(area(p) for p in RIGHT) < np.pi * RADIUS**2 / 3
ONE = int(np.argmin(np.linalg.norm(MANY - [WIDE_BOX * 0.45, HIGH_BOX * 0.55], axis=1)))

ALT = ("Two equal rectangles, each cut into cells with a dot in every cell. Left: six cells, and around each dot a "
       "shaded disk that lies inside the cell. Right: 48 small cells with disks of the same size around the dots. The "
       "disks overlap a lot. One cell in the middle is dark, and the thick disk around its dot covers many other "
       "cells too.")


@figure("p5-cnvs-decoder", size=(FULL, 2.0), panels=2, alt=ALT)
def decoder(a, b):
    for p, poly in zip(FEW, LEFT):
        a.polygon(poly, color="ink", width=0.5)
        a.polygon(disk(p), fill=tint("accent", 0.8), color="accent", width=0.9)
        a.point(p, color="ink", r=1.4)
    for p in MANY:
        b.polygon(disk(p), color="light", width=0.4)
    b.polygon(disk(MANY[ONE]), fill=tint("accent", 0.8), color=None)
    b.polygon(RIGHT[ONE], fill="accent", color=None)
    for p, poly in zip(MANY, RIGHT):
        b.polygon(poly, color="ink", width=0.5)
        b.point(p, color="ink", r=0.9)
    b.polygon(disk(MANY[ONE]), color="accent", width=1.4)
    a.caption = "few messages"
    b.caption = "too many messages"
