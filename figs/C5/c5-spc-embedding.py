"""C5, Chapter 9, fig:spc-embedding. The simulated rings of fig:spc-rings with the Gaussian graph, sigma = 0.5.
Left: the rows u_i of the two least eigenvectors of L_sym. Right: the embedded points t_i = u_i / |u_i| on the unit
circle. The program checks the eigenvalues 0, 0.0013, 0.0131, that each ring lies within an arc of 0.61 degrees and
the two arcs at least 89.17 degrees apart, and the adjusted Rand index 1 of spectral clustering (seed 2, 20 runs)."""

import math

import numpy as np

from _kmc import mark
from _spc import Rng, ari, gaussian, lsym, njw, rings, smallest
from mhb.figlib import FULL, figure

X, G = rings(Rng(20261223), 150, [1.0, 3.0], 0.1)
EV, U = smallest(lsym(gaussian(X, 0.5)))
assert [round(abs(EV[0]), 4), round(EV[1], 4), round(EV[2], 4)] == [0.0, 0.0013, 0.0131]
U = U[:, :2] * np.sign(U[:, :2].sum(0))           # fix the signs of the two columns
if U[G == 0, 1].mean() < 0:
    U[:, 1] = -U[:, 1]
LAB, T = njw(Rng(2), gaussian(X, 0.5), 2, 20)
assert ari(LAB, G) == 1
T = U / np.linalg.norm(U, axis=1)[:, None]
C = T @ T.T
SAME = G[:, None] == G[None, :]
assert round(math.degrees(math.acos(min(1, C[SAME].min()))), 2) == 0.61
assert round(math.degrees(math.acos(np.abs(C[~SAME]).max())), 2) == 89.17
R = 1.15 * np.abs(U).max()

ALT = ("Two panels. Left: the points of the two circles, mapped by two eigenvectors, lie on two short line segments "
       "away from the origin, one for each circle; the lines through them meet at the origin at right angles. Right: "
       "after the scaling to length 1, all points of a circle fall on one spot of the unit circle, and the two spots "
       "are a quarter turn apart.")


@figure("c5-spc-embedding", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def embedding(a, b):
    a.view(-R, R, -R, R)
    a.segment((-R, 0), (R, 0), color="light", width=0.4)
    a.segment((0, -R), (0, R), color="light", width=0.4)
    for u, g in zip(U, G):
        mark(a, u, g, s=0.004, r=1.0)
    b.view(-1.3, 1.3, -1.3, 1.3)
    b.circle((0, 0), 1, color="muted", width=0.4)
    b.segment((-1.3, 0), (1.3, 0), color="light", width=0.4)
    b.segment((0, -1.3), (0, 1.3), color="light", width=0.4)
    for t, g in zip(T, G):
        mark(b, t, g, s=0.04, r=1.6)
    a.caption = "the rows $u_i$"
    b.caption = "the points $t_i$"
