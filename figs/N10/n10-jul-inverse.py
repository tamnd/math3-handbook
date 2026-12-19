"""N10, Chapter 13, fig:jul-inverse. The Julia set of the rabbit by inverse iteration (alg:jul-inverse).

For the rabbit c = -0.1226 + 0.7449i, 10^3, 10^4 and 10^5 points of the backward orbit z <- +-sqrt(z - c), with the
sign chosen at random and the first 20 steps dropped, starting at the repelling fixed point 1/2 + sqrt(1/4 - c)
(julkit). Each panel marks the cells of a grid of 150 by 128 cells over [-1.6, 1.6] x [-1.36, 1.36] that the points
visit, over the filled Julia set drawn light as in fig:jul-rabbit. The program checks that the points lie within two
cells of the boundary of the light region, and that the share of the boundary cells visited grows with the number of
points; the points crowd at the tips and reach the narrow places where the parts of K_c meet last.
"""

import numpy as np
from chaokit import draw_cells
from julkit import RABBIT, inverse_points, modulus_field, outlines, plane

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

X0, X1, Y0, Y1 = -1.6, 1.6, -1.36, 1.36
NX, NY = 150, 128
COUNTS = (1000, 10000, 100000)
PTS = inverse_points(RABBIT, COUNTS[-1], seed=13)


def cells(pts):
    i = np.floor((pts.real - X0) / (X1 - X0) * NX).astype(int)
    j = np.floor((pts.imag - Y0) / (Y1 - Y0) * NY).astype(int)
    assert np.all((0 <= i) & (i < NX) & (0 <= j) & (j < NY))
    return sorted(set(zip(i.tolist(), j.tolist())))


CELLS = [cells(PTS[:n]) for n in COUNTS]
# The filled Julia set at the centres of the cells, and its boundary cells.
ZC = X0 + (np.arange(NX) + 0.5) * (X1 - X0) / NX + 1j * (Y0 + (np.arange(NY) + 0.5) * (Y1 - Y0) / NY)[:, None]
INSIDE = modulus_field(RABBIT, ZC, 60) <= 2
EDGE = np.zeros_like(INSIDE)
EDGE[:-1, :] |= INSIDE[:-1, :] != INSIDE[1:, :]
EDGE[1:, :] |= INSIDE[:-1, :] != INSIDE[1:, :]
EDGE[:, :-1] |= INSIDE[:, :-1] != INSIDE[:, 1:]
EDGE[:, 1:] |= INSIDE[:, :-1] != INSIDE[:, 1:]
NEAR = EDGE.copy()
for _ in range(2):
    N2 = NEAR.copy()
    N2[1:, :] |= NEAR[:-1, :]
    N2[:-1, :] |= NEAR[1:, :]
    N2[:, 1:] |= NEAR[:, :-1]
    N2[:, :-1] |= NEAR[:, 1:]
    NEAR = N2
assert all(NEAR[j, i] for i, j in CELLS[-1])
SHARE = [sum(EDGE[j, i] for i, j in cs) / EDGE.sum() for cs in CELLS]
assert SHARE[0] < SHARE[1] < SHARE[2]
Z = plane(X0, X1, Y0, Y1, 400, 340)
FILLED = outlines(modulus_field(RABBIT, Z, 40), 2.0, X0, X1, Y0, Y1)

ALT = ("Three panels, each a light rabbit shape with dark specks along its outline. With a thousand points the "
       "specks sit at the tips of the ears; with ten thousand they trace most of the outline; with a hundred thousand "
       "they cover it, the narrow places where the parts meet last.")


@figure("n10-jul-inverse", size=(FULL, 1.75), panels=3, share=True, aspect="equal", alt=ALT)
def inverse(*cs):
    for c, marked, n in zip(cs, CELLS, (3, 4, 5)):
        c.view(X0, X1, Y0, Y1)
        for s in FILLED:
            c.path(s, color=None, closed=True, fill=tint("ink", 0.85))
        draw_cells(c, marked, X0, X1, Y0, Y1, NX, NY, color="ink", k=0.0)
        c.caption = f"$10^{n}$"
