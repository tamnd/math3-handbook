"""A2, Chapter 12, fig:wedge-same-plane. Two bases of one plane with the same wedge.

In R^3 take u = (1.2, 0, 0.3), v = (0, 1, 0.5) and the second pair u' = u + 0.8 v, v' = -0.5 u + 0.7 v. The matrix of
the change of basis is [[1, -0.5], [0.8, 0.7]] with determinant 0.7 + 0.4 = 1.1. The program scales u', v' so that
the determinant is 1, checks that u' ^ v' = u ^ v (the 2 by 2 minors agree), and draws both parallelograms in the
plane: they differ in shape but have one area and one sense of turning.
"""

import itertools
import math

import numpy as np

from mhb.figlib import HALF, figure, style

U = np.array([1.2, 0.0, 0.3])
V = np.array([0.0, 1.0, 0.5])
M = np.array([[1.0, -0.5], [0.8, 0.7]])
M = M / math.sqrt(np.linalg.det(M))
assert abs(np.linalg.det(M) - 1) < 1e-12
U2 = M[0, 0] * U + M[1, 0] * V
V2 = M[0, 1] * U + M[1, 1] * V


def minors(a, b):
    return [a[i] * b[j] - a[j] * b[i] for i, j in itertools.combinations(range(3), 2)]


assert np.allclose(minors(U, V), minors(U2, V2))
N = np.cross(U, V)
E1 = U / np.linalg.norm(U)
E2 = np.cross(N, E1) / np.linalg.norm(N)
PTS = [np.zeros(3), U, V, U + V, U2, V2, U2 + V2]
S1 = [p @ E1 for p in PTS]
S2 = [p @ E2 for p in PTS]
PATCH = [s * E1 + t * E2 for s, t in ((min(S1) - 0.3, min(S2) - 0.3), (max(S1) + 0.3, min(S2) - 0.3),
                                      (max(S1) + 0.3, max(S2) + 0.3), (min(S1) - 0.3, max(S2) + 0.3))]

ALT = ("A tilted plane in space. In it two parallelograms from the origin: one on u and v, shaded, and one on u' and "
       "v', outlined with dashes. The second is longer and thinner, but both have the same area.")


@figure("a2-wedge-same-plane", size=(HALF, 2.3), view=(-55, 28), alt=ALT)
def same_plane(c):
    c.polygon3(PATCH, fill="muted", k=0.92, opacity=0.5, edge="light")
    c.polygon3([np.zeros(3), U, U + V, V], fill="accent", k=0.72, opacity=0.7, edge="ink")
    for p, q in ((np.zeros(3), U2), (U2, U2 + V2), (U2 + V2, V2), (V2, np.zeros(3))):
        c.segment3(p, q, color="accent", width=style.CTRL, dash="dashed")
    c.arrow3((0, 0, 0), U, label="u", pos="below")
    c.arrow3((0, 0, 0), V, label="v", pos="left")
    c.arrow3((0, 0, 0), U2, color="accent", label="u'", pos="right")
    c.arrow3((0, 0, 0), V2, color="accent", label="v'", pos="above")
