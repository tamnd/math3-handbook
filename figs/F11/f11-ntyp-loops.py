"""F11, Chapter 5, fig:ntyp-loops. The loop criterion for the levels -1, 0 and 1.

A grid of three columns, for an n-type A with n = -1, 0 and 1, and three rows, for Omega^k(A, a) with k = 0, 1 and 2.
A box is shaded when the criterion and the inclusion of levels make the type contractible, that is when k >= n + 1.
The program computes the shading from that rule and checks that each column has exactly 2 - n shaded boxes and that
the shaded boxes of a column form an upper end of the column.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.6, 2.3
NS, KS = [-1, 0, 1], [0, 1, 2]
BW, BH, GX, GY = 1.15, 0.5, 0.18, 0.12
X0, Y0 = (W - 3 * BW - 2 * GX) / 2, 0.15
SHADE = {(n, k): k >= n + 1 for n in NS for k in KS}
for n in NS:
    col = [SHADE[(n, k)] for k in KS]
    assert sum(col) == 2 - n
    assert col == sorted(col)
BOXES = {(n, k): (X0 + i * (BW + GX), Y0 + j * (BH + GY)) for i, n in enumerate(NS) for j, k in enumerate(KS)}
assert max(x for x, _ in BOXES.values()) + BW < W and max(y for _, y in BOXES.values()) + BH + 0.3 < H
ALT = ("A grid of nine boxes in three columns, headed n equals minus 1, 0 and 1. The rows, from bottom to top, hold "
       "Omega 0, Omega 1 and Omega 2 of A at a. In the first column all three boxes are shaded. In the second column "
       "the top two boxes are shaded. In the third column only the top box is shaded.")


@figure("f11-ntyp-loops", size=(W, H), alt=ALT)
def loops(c):
    c.view(0, W, 0, H)
    for (n, k), (x, y) in BOXES.items():
        pts = np.array([(x, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)])
        if SHADE[(n, k)]:
            c.region(pts, color="series1", edge="muted", width=0.6)
        else:
            c.polygon(pts, color="muted", width=0.6)
        c.label((x + BW / 2, y + BH / 2), rf"\Omega^{k}(A, a)", pos="center", size="footnotesize")
    for i, n in enumerate(NS):
        c.label((X0 + i * (BW + GX) + BW / 2, Y0 + 3 * BH + 2 * GY + 0.17), f"n = {n}", pos="center",
                size="footnotesize")
