"""C3, Chapter 6, fig:ept-angles. Two planes through 0 in R^3: X = span(e_1, e_2) and Y = span(e_1, cos(35) e_2 +
sin(35) e_3), with angles in degrees. The program gives each plane an orthonormal basis turned inside the plane by
30 and by 70 degrees, so that no basis vector of one lies in the other, and checks that the singular values of
X^T Y are 1 and cos 35 degrees: the canonical angles are 0 and 35 degrees. The singular vectors give the pairs of
principal vectors, e_1 with e_1 and e_2 with the tilted vector."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

T = math.radians(35)
E1, E2, E3 = np.eye(3)
W = math.cos(T) * E2 + math.sin(T) * E3


def turned(u, v, deg):
    a = math.radians(deg)
    return np.column_stack([math.cos(a) * u + math.sin(a) * v, -math.sin(a) * u + math.cos(a) * v])


X = turned(E1, E2, 30)
Y = turned(E1, W, 70)
U, S, Vt = np.linalg.svd(X.T @ Y)
assert abs(S[0] - 1) < 1e-12 and abs(S[1] - math.cos(T)) < 1e-12
P1, Q1 = X @ U[:, 0], Y @ Vt[0]
P2, Q2 = X @ U[:, 1], Y @ Vt[1]
assert abs(abs(P1 @ E1) - 1) < 1e-12 and abs(abs(P2 @ E2) - 1) < 1e-12 and abs(abs(Q2 @ W) - 1) < 1e-12

ALT = ("A picture in space. A horizontal square, the plane X, and a second square tilted up from it by 35 degrees, "
       "the plane Y. They meet along a common line drawn in black, the direction e_1 shared by both planes. From the "
       "origin an arrow in X and an arrow in Y run at right angles to the common line, and an arc between them "
       "marks the canonical angle theta_2 = 35 degrees. Along the common line the angle theta_1 is 0.")

S1 = 1.2


def square(u, v):
    return [S1 * (a * u + b * v) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))]


@figure("c3-ept-angles", size=(WIDE, 2.2), view=(-25, 18), alt=ALT)
def angles(c):
    c.polygon3(square(E1, E2), fill="muted", k=0.85, edge="muted")
    c.polygon3(square(E1, W), fill="accent", k=0.85, edge="muted")
    O = np.zeros(3)
    c.segment3(-S1 * E1, S1 * E1, color="ink", width=1.0)
    c.arrow3(O, 0.95 * S1 * E2, color="ink")
    c.arrow3(O, 0.95 * S1 * W, color="accent")
    arc = [0.55 * (math.cos(a) * E2 + math.sin(a) * E3) for a in np.linspace(0, T, 20)]
    for p, q in zip(arc[:-1], arc[1:]):
        c.segment3(p, q, color="ink", width=0.5)
    c.label(0.62 * (math.cos(T / 2) * E2 + math.sin(T / 2) * E3), r"\theta_2", pos="right", size="footnotesize")
    c.label(S1 * E1, r"\theta_1 = 0", pos="below right", size="footnotesize")
    c.label(S1 * (E1 + E2), "X", pos="right", size="footnotesize")
    c.label(S1 * (-E1 + W), "Y", pos="left", size="footnotesize")
