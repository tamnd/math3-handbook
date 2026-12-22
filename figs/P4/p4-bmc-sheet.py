"""P4, Chapter 10, fig:bmc-sheet. A simulated Brownian sheet as a surface.

Each of the 32 x 32 cells gets an independent N(0, 1/1024) variable from the generator of seed 5, and the value at a
grid point is the sum over the cells below and to the left of it. The program checks that the surface is 0 on the two
edges. It draws the patches from back to front, with a tint from a light at the upper left.
"""

import numpy as np
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

N = 32
X = np.zeros((N + 1, N + 1))
X[1:, 1:] = np.cumsum(np.cumsum(np.random.default_rng(5).standard_normal((N, N)) / N, axis=0), axis=1)
assert np.all(X[0] == 0) and np.all(X[:, 0] == 0)
CAM = Camera(-135, 32, (0.5, 0.5, 0))
SCALE = 0.45

ALT = ("A rough grey-blue surface over a square, drawn as a mesh of small patches. It is flat at height 0 along the two "
       "edges x = 0 and y = 0, and it has ridges and valleys that grow away from them.")


def at(x, y, z):
    return tuple(round(float(v), 4) for v in CAM.project((x, y, SCALE * z)))


@figure("p4-bmc-sheet", size=(FULL, 2.7), alt=ALT)
def sheet(c):
    light = np.array([-0.3, -0.5, 0.81])
    cells = [(CAM.depth(((i + 0.5) / N, (j + 0.5) / N, 0)), i, j) for i in range(N) for j in range(N)]
    for _, i, j in sorted(cells):
        q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        gx = SCALE * (X[i + 1, j] + X[i + 1, j + 1] - X[i, j] - X[i, j + 1]) * N / 2
        gy = SCALE * (X[i, j + 1] + X[i + 1, j + 1] - X[i, j] - X[i + 1, j]) * N / 2
        nrm = np.array([-gx, -gy, 1.0]) / np.sqrt(1 + gx * gx + gy * gy)
        k = 0.35 + 0.5 * max(0.0, float(nrm @ light))
        c.region([at(a / N, b / N, X[a, b]) for a, b in q], color="accent", k=round(k, 2), edge="muted", width=0.15)
    for p, q in (((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0))):
        c.path([at(*p), at(*q)], color="ink", width=1.0)
    c.label(at(1.02, 0, 0), "x", size="footnotesize", pos="below right")
    c.label(at(0, 1.02, 0), "y", size="footnotesize", pos="below left")
    c.label(at(0, 0, 0), "0", size="footnotesize", pos="below")
