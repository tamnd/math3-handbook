"""N11, Chapter 12, fig:esy-opening. A plate of 3 x 1, held at the left and pulled down at the right, before and after.

Plane elasticity with linear elements on 48 x 16 squares, each cut into two triangles, for lambda = mu = 1 and a
constant force on the right side. The displacement is enlarged so that the largest one is 0.9. The program checks
the balance of the forces and that points move to the left, to the right and down.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

M = 16
NX, NY = 3 * M, M
LAM = MU = 1.0


def node(i, j):
    return j * (NX + 1) + i


XY = np.array([(i / M, j / M) for j in range(NY + 1) for i in range(NX + 1)])
SIZE = 2 * len(XY)
K, LOAD = np.zeros((SIZE, SIZE)), np.zeros(SIZE)
D = np.array([[LAM + 2 * MU, LAM, 0], [LAM, LAM + 2 * MU, 0], [0, 0, MU]])
for J in range(NY):
    for I in range(NX):
        a, b, c, d = node(I, J), node(I + 1, J), node(I, J + 1), node(I + 1, J + 1)
        for tri in ((a, b, d), (a, d, c)):
            G = np.linalg.inv(np.column_stack([np.ones(3), XY[list(tri)]]))[1:]     # the gradients of the hat functions
            B = np.zeros((3, 6))
            B[0, 0::2], B[1, 1::2], B[2, 0::2], B[2, 1::2] = G[0], G[1], G[1], G[0]
            e = [2 * k + s for k in tri for s in (0, 1)]
            K[np.ix_(e, e)] += B.T @ D @ B / (2 * M * M)
for J in range(NY):
    for k in (node(NX, J), node(NX, J + 1)):
        LOAD[2 * k + 1] -= 0.5 / M
FREE = [2 * node(i, j) + s for j in range(NY + 1) for i in range(1, NX + 1) for s in (0, 1)]
U = np.zeros(SIZE)
U[FREE] = np.linalg.solve(K[np.ix_(FREE, FREE)], LOAD[FREE])
BACK = (K @ U - LOAD)[[2 * node(0, j) + 1 for j in range(NY + 1)]].sum()
assert abs(BACK - 1) < 1e-9                     # the wall carries the whole load
W = U.reshape(-1, 2)
assert W[:, 0].max() > 0.1 * abs(W).max() and W[:, 0].min() < -0.1 * abs(W).max() and W[:, 1].max() < 1e-9
W = W * (0.9 / abs(W).max())
NEW = XY + W
assert W[node(NX, NY), 0] > 0.2 and W[node(NX, 0), 0] < -0.2

ALT = ("Two pictures of a plate that is three times as long as high, with a grid of squares. (a) The plate is a "
       "rectangle, held by a wall at its left side, with arrows down at its right side. (b) The plate is bent down. "
       "Its upper side is longer and its lower side shorter than before, and a dashed rectangle shows the old place.")


@figure("n11-esy-opening", size=(FULL * 0.95, 2.1), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, pts in ((one, XY), (two, NEW)):
        c.view(-0.25, 3.35, -1.05, 1.15)
        rim = ([node(i, 0) for i in range(NX + 1)] + [node(NX, j) for j in range(1, NY + 1)]
               + [node(i, NY) for i in range(NX - 1, -1, -1)] + [node(0, j) for j in range(NY - 1, 0, -1)])
        c.polygon([tuple(pts[k]) for k in rim], fill=tint("accent", 0.88), color=None, layer=0)
        for j in range(0, NY + 1, 4):
            c.path([tuple(pts[node(i, j)]) for i in range(NX + 1)], color="accent", width=0.6)
        for i in range(0, NX + 1, 4):
            c.path([tuple(pts[node(i, j)]) for j in range(NY + 1)], color="accent", width=0.6)
        c.path([tuple(pts[k]) for k in rim], color="ink", width=1.1, closed=True)
        c.polygon([(-0.14, -0.15), (0, -0.15), (0, 1.15), (-0.14, 1.15)], fill=tint("ink", 0.65), color=None, layer=0)
        c.segment((0, -0.15), (0, 1.15), color="ink", width=1.4)
    for j in range(0, NY + 1, 4):
        one.arrow((3.12, j / M + 0.05), (3.12, j / M - 0.17), color="ink", width=0.9)
    two.path([(0, 0), (3, 0), (3, 1), (0, 1)], color="muted", width=0.7, dash="dashed", closed=True)
