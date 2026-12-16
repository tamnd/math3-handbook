"""G2, Chapter 5, fig:afg-parallel. Parallel subspaces in space.

Two horizontal planes z = 0 and z = 1. The line l in the lower plane and the line m in the upper plane have the same
direction, so they are parallel. The line n in the upper plane has another direction, so l and n are skew: they do not
meet and are not parallel. The program checks the directions and that l and n do not meet.
"""

import numpy as np

from mhb.figlib import figure

LO = [(0, 0, 0), (3, 0, 0), (3, 2.4, 0), (0, 2.4, 0)]
HI = [(x, y, 1.2) for x, y, _ in LO]
L = (np.array([0.3, 0.4, 0.0]), np.array([2.7, 1.6, 0.0]))
M = (np.array([0.3, 0.9, 1.2]), np.array([2.7, 2.1, 1.2]))
N = (np.array([0.4, 2.0, 1.2]), np.array([2.6, 0.3, 1.2]))
dl, dm, dn = L[1] - L[0], M[1] - M[0], N[1] - N[0]
assert np.allclose(np.cross(dl, dm), 0) and not np.allclose(np.cross(dl, dn), 0)
assert L[0][2] != N[0][2]

ALT = ("Two horizontal planes, one above the other. In the lower plane a line l; in the upper plane a line m with the "
       "same direction as l, and a line n that crosses m.")


@figure("g2-afg-parallel", size=(3.4, 2.3), view=(-62, 22), alt=ALT)
def parallel(c):
    c.polygon3(LO, fill="series3", k=0.85, opacity=0.8)
    c.polygon3(HI, fill="series3", k=0.9, opacity=0.7)
    c.segment3(*L, color="series1", width=1.2)
    c.segment3(*M, color="series1", width=1.2)
    c.segment3(*N, color="series2", width=1.2)
    c.label(L[1], r"\ell", pos="right", color="series1")
    c.label(M[1], "m", pos="right", color="series1")
    c.label(N[0], "n", pos="left", color="series2")
