"""A1, Chapter 11, fig:fourier-projection. The sampled square wave as a vector of R^32, and its projection on the
plane of the sampled sin t and sin 3t.

The method: f is the square wave of fig:fourier-square-wave sampled at 32 points. The unit vectors q1 and q2 are the
samples of sin t and sin 3t divided by their length 4 = sqrt(32/2). The vectors q1, q2 and the unit vector q3 along
f - p, where p is the projection of f on the plane of q1 and q2, are orthonormal, so the coordinates (f . q1, f . q2,
|f - p|) draw f exactly in the three-dimensional space they span. The program checks that q1, q2 and q3 are
orthonormal, that p = (f . q1) q1 + (f . q2) q2, that |f|^2 is the sum of the squares of the three coordinates, and
that the coordinates are 4 b_1 and 4 b_3 with the Fourier coefficients b_j of the text.
"""

import numpy as np
from c10kit import right_angle3

from mhb.figlib import WIDE, figure

N = 32
TK = 2 * np.pi * np.arange(N) / N
F = np.sign(np.sin(TK))
F[np.abs(np.sin(TK)) < 1e-12] = 0.0
S1, S3 = np.sin(TK), np.sin(3 * TK)
assert abs(np.linalg.norm(S1) - 4) < 1e-12 and abs(np.linalg.norm(S3) - 4) < 1e-12
Q1, Q2 = S1 / 4, S3 / 4
P = (F @ Q1) * Q1 + (F @ Q2) * Q2
E = F - P
Q3 = E / np.linalg.norm(E)
G = np.array([Q1, Q2, Q3])
assert np.allclose(G @ G.T, np.eye(3))
C1, C2, C3 = float(F @ Q1), float(F @ Q2), float(np.linalg.norm(E))
assert abs(C1 * C1 + C2 * C2 + C3 * C3 - F @ F) < 1e-9
B1, B3 = 2 / N * float(F @ S1), 2 / N * float(F @ S3)
assert abs(C1 - 4 * B1) < 1e-12 and abs(C2 - 4 * B3) < 1e-12
FV = np.array([C1, C2, C3])               # f in the coordinates of q1, q2, q3
PV = np.array([C1, C2, 0.0])
O = np.zeros(3)
PATCH = [np.array(v, float) for v in ((-0.6, -1.2, 0), (6.4, -1.2, 0), (6.4, 3.0, 0), (-0.6, 3.0, 0))]
VIEW = (-70, 22)
ALT = ("A plane drawn in perspective, spanned by two directions labelled sin t and sin 3t. A long arrow f leaves "
       "the origin and ends a little above the plane. Its projection p lies in the plane, mostly along sin t and a "
       "little along sin 3t, and a short dashed segment from p up to f meets the plane at a right angle.")


@figure("a1-fourier-projection", size=(WIDE, 2.5), view=VIEW, alt=ALT)
def projection(c):
    c.polygon3(PATCH, k=0.88, edge="muted")
    c.arrow3(O, (6.2, 0, 0), color="muted")
    c.label((6.2, 0, 0), r"\sin t", pos="above", color="muted")
    c.arrow3(O, (0, 2.8, 0), color="muted")
    c.label((0, 2.8, 0), r"\sin 3t", pos="below right", color="muted")
    c.segment3((C1, 0, 0), PV, color="muted", width=0.5, dash="dashed")
    c.segment3((0, C2, 0), PV, color="muted", width=0.5, dash="dashed")
    c.arrow3(O, PV, color="accent", width=1.2, label=r"\mathbf{p}", pos="below right")
    c.arrow3(O, FV, label=r"\mathbf{f}", pos="above")
    c.segment3(PV, FV, color="accent", width=1.2, dash="densely dashed")
    right_angle3(c, PV, FV - PV, -PV, s=0.35)
    c.point(O, "0", pos="below left")
