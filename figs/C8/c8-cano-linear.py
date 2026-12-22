"""C8, Chapter 8, fig:cano-linear. The unit square under three linear canonical maps of the plane.

The shear (q + 3p/5, p), the rotation by 35 degrees and the squeeze (3q/2, 2p/3). The program asserts P^T J P = J
and det P = 1 to 1e-12 for each.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A = math.radians(35)
MAPS = (np.array([[1, 0.6], [0, 1]]), np.array([[math.cos(A), -math.sin(A)], [math.sin(A), math.cos(A)]]),
        np.array([[1.5, 0], [0, 2 / 3]]))
J = np.array([[0.0, 1.0], [-1.0, 0.0]])
for P in MAPS:
    assert np.max(abs(P.T @ J @ P - J)) < 1e-12 and abs(np.linalg.det(P) - 1) < 1e-12
SQ = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)

ALT = ("Three panels with axes q and p. Each has a dashed unit square at the origin and a shaded image of it: a slanted "
       "parallelogram of the same height, a turned square, and a wide low rectangle.")


@figure("c8-cano-linear", size=(5.2, 1.9), panels=3, alt=ALT)
def linear(*cs):
    for c, P in zip(cs, MAPS):
        c.view(-0.75, 2.0, -0.25, 1.75)
        c.region([tuple(P @ v) for v in SQ], color="accent", k=0.75)
        c.axes(-0.65, 1.7, 0, 1.45, xlabel="q", ylabel="p", xticks=(1,), yticks=(1,), over=0.12, bare=("x1", "y1"),
               zero="")
        c.path([tuple(v) for v in SQ], color="ink", width=style.VECTOR, dash="dashed", closed=True)
