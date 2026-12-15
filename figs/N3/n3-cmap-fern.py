"""N3, Chapter 8, fig:cmap-fern.

Barnsley's fern: the attractor of the four affine maps
  f_1(x, y) = (0, 0.16 y),
  f_2(x, y) = (0.85 x + 0.04 y, -0.04 x + 0.85 y + 1.6),
  f_3(x, y) = (0.2 x - 0.26 y, 0.23 x + 0.22 y + 1.6),
  f_4(x, y) = (-0.15 x + 0.28 y, 0.26 x + 0.24 y + 0.44),
chosen with the probabilities 0.01, 0.85, 0.07 and 0.07. The chaos game runs 50 000 steps from the origin, with a
fixed seed, and each point marks a pixel of a grid of 120 by 240 pixels on [-2.4, 2.8] x [0, 10.1]. Runs of
marked pixels in a row are drawn as one rectangle.

The method: the program checks that all points lie in the window, and that the marked pixels form one fern shape
with the top near y = 10.
"""

import random

from mhb.figlib import FULL, figure

MAPS = (((0.0, 0.0, 0.0, 0.16), (0.0, 0.0)),
        ((0.85, 0.04, -0.04, 0.85), (0.0, 1.6)),
        ((0.2, -0.26, 0.23, 0.22), (0.0, 1.6)),
        ((-0.15, 0.28, 0.26, 0.24), (0.0, 0.44)))
PROBS = (0.01, 0.85, 0.07, 0.07)
X0, X1, Y0, Y1 = -2.4, 2.8, 0.0, 10.1
NX, NY = 120, 240
rng = random.Random(1)
x, y = 0.0, 0.0
ON = set()
for _ in range(50000):
    (a, b, c, d), (e, f) = rng.choices(MAPS, PROBS)[0]
    x, y = a * x + b * y + e, c * x + d * y + f
    assert X0 <= x <= X1 and Y0 <= y <= Y1
    ON.add((min(int((x - X0) / (X1 - X0) * NX), NX - 1), min(int((y - Y0) / (Y1 - Y0) * NY), NY - 1)))
TOP = max(j for _, j in ON)
assert TOP * (Y1 - Y0) / NY > 9.5
RUNS = []
for j in range(NY):
    row = sorted(i for i, jj in ON if jj == j)
    start = None
    for k, i in enumerate(row):
        if start is None:
            start = i
        if k + 1 == len(row) or row[k + 1] != i + 1:
            RUNS.append((start, i + 1, j))
            start = None
DX, DY = (X1 - X0) / NX, (Y1 - Y0) / NY
ALT = ("A fern leaf drawn in small dots. A curved stem rises from the bottom and bends to the right near the top. "
       "Small leaves grow from both sides of the stem, and they shrink towards the tip. Each small leaf has "
       "smaller leaves of its own, so it looks like the whole fern.")


@figure("n3-cmap-fern", size=(FULL * 0.45, 3.0), aspect="equal", alt=ALT)
def fern(c):
    c.view(X0, X1, Y0, Y1)
    for i0, i1, j in RUNS:
        xa, xb = X0 + i0 * DX, X0 + i1 * DX
        ya, yb = Y0 + j * DY, Y0 + (j + 1) * DY
        c.region([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color="accent", k=0.0)
