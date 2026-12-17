"""C3, Chapter 1, fig:cond-distance. The distance from A to the singular matrices, seen in a plane through A.

A = diag(sigma_1, sigma_2) with sigma_1 = 2 and sigma_2 = 0.5. The plane is A + s E1 + t E2 with
E1 = e2 e2^T and E2 = (e1 e2^T + e2 e1^T)/sqrt 2, two matrices that are orthonormal in the Frobenius inner product,
so that distances in the plane are Frobenius distances. det(A + s E1 + t E2) = sigma_1 (sigma_2 + s) - t^2/2, so
the singular matrices of the plane form the parabola s = t^2/(2 sigma_1) - sigma_2. The program checks that every
point of the parabola is at distance >= sigma_2 from A, with equality only at the vertex (s, t) = (-sigma_2, 0),
the matrix A - sigma_2 e2 e2^T of thm:cond-gastinel-kahan."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

S1, S2 = 2.0, 0.5
E1 = np.array([[0, 0], [0, 1.0]])
E2 = np.array([[0, 1.0], [1.0, 0]]) / math.sqrt(2)
A = np.diag([S1, S2])
assert abs(np.sum(E1 * E2)) < 1e-15 and abs(np.sum(E2 * E2) - 1) < 1e-15


def s_of(t):
    return t * t / (2 * S1) - S2


for t in np.linspace(-3, 3, 601):
    M = A + s_of(t) * E1 + t * E2
    assert abs(np.linalg.det(M)) < 1e-12
    d = math.hypot(s_of(t), t)
    assert d >= S2 - 1e-15 and (abs(t) < 1e-12 or d > S2 + 1e-6)
assert np.linalg.norm(A - (A + s_of(0) * E1), 2) == S2

T = np.linspace(-2.3, 2.3, 200)

ALT = ("A plane with axes t (across) and s (up), and the matrix A at the origin. An accent parabola with its "
       "vertex at s = -0.5 below A marks the singular matrices of the plane. A grey disc of radius 0.5 around A "
       "touches the parabola only at its vertex, the nearest singular matrix, and a segment of length sigma 2 joins "
       "A to that point.")


@figure("c3-cond-distance", size=(WIDE, 2.3), alt=ALT)
def distance(c):
    c.axes(-2.4, 2.4, -0.9, 1.0, xlabel="t", ylabel="s", xticks=[-2, -1, 1, 2], yticks=[], zero="")
    c.region([(math.cos(a) * S2, math.sin(a) * S2) for a in np.linspace(0, 2 * math.pi, 120)], color="muted",
             k=0.8)
    c.circle((0, 0), S2, color="muted", width=0.5)
    c.curve([(t, s_of(t)) for t in T], color="accent")
    c.point((0, 0), label="A", pos="above right")
    c.point((0, -S2), r=2.0, color="accent")
    c.segment((0, 0), (0, -S2), color="ink", width=0.7)
    c.label((0, -S2 / 2), r"\sigma_2", pos="right", size="footnotesize", gap=3)
    c.label((1.9, s_of(1.9)), r"\det = 0", pos="right", size="footnotesize", color="accent", gap=3)
    c.label((0, -S2), r"A - \sigma_2 u_2 v_2^{\mathsf T}", pos="below right", size="footnotesize", gap=3)
