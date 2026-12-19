"""A2, Chapter 5, fig:minp-functional-calculus. A matrix and a polynomial in it share their eigenvectors.

A = [[2, 1], [1, 2]] has the eigenvectors u = (1, 1) and w = (1, -1), with eigenvalues 3 and 1. For
p(x) = x^2 - 3x + 1, p(A) = A^2 - 3A + I = [[0, 1], [1, 0]], with p(A)u = p(3)u = u and p(A)w = p(1)w = -w. The
left panel draws the unit circle and its image under A, an ellipse; the right panel draws the circle and its image
under p(A), the same circle. The method: the program computes p(A) with fractions and checks the eigenvalues.
"""

import math
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure, style


def mul(p, q):
    return [[sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def apply(m, v):
    return [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]]


A = [[Fr(2), Fr(1)], [Fr(1), Fr(2)]]
A2 = mul(A, A)
P = [[A2[i][j] - 3 * A[i][j] + (1 if i == j else 0) for j in range(2)] for i in range(2)]
U, W = [1, 1], [1, -1]
assert P == [[0, 1], [1, 0]]
assert apply(A, U) == [3, 3] and apply(A, W) == [1, -1]     # eigenvalues 3 and 1
assert apply(P, U) == U and apply(P, W) == [-1, 1]          # p(3) = 1, p(1) = -1
p = (lambda x: x * x - 3 * x + 1)
assert p(3) == 1 and p(1) == -1

AF, PF = np.array(A, float), np.array(P, float)
T = np.linspace(0, 2 * math.pi, 200)
CIRC = np.stack([np.cos(T), np.sin(T)], axis=1)
u, w = np.array(U) / math.sqrt(2), np.array(W) / math.sqrt(2)

ALT = ("Two panels. Left: the unit circle, its image under A, an ellipse with half-axis 3 along the line y = x and "
       "half-axis 1 along y = -x, and the unit eigenvectors u and w with Au = 3u and Aw = w. Right: the unit circle, "
       "which p(A) maps onto itself, with p(A)u = u and p(A)w = -w.")


@figure("a2-minp-functional-calculus", size=(FULL, 2.6), panels=2, alt=ALT)
def functional_calculus(a, b):
    for c, M, lu, lw in ((a, AF, "Au = 3u", "Aw = w"), (b, PF, "p(A)u = u", "p(A)w = -w")):
        c.view(-2.5, 2.5, -2.4, 2.4)
        c.line((0, 0), u, color="muted", dash="dashed")
        c.line((0, 0), w, color="muted", dash="dashed")
        c.path(CIRC, color="muted", width=style.CTRL, closed=True)
        c.path(CIRC @ M.T, color="accent", width=style.CURVE, closed=True)
        # The tips lie on the image curve, so their labels go to the outer side of it, and the labels u and w
        # go at the middle of the unit vectors, inside the unit circle.
        c.arrow((0, 0), M @ u, color="accent")
        c.arrow((0, 0), M @ w, color="accent")
        # Separate labels, so that the two that sit close to the curve can have a larger gap.
        c.label(tuple(M @ u), lu, pos="right" if c is a else 12, color="accent", gap=3 if c is a else 6)
        c.label(tuple(M @ w), lw, pos=168 if c is b else -15, color="accent", gap=3 if c is b else 6)
        c.arrow((0, 0), u, label="u", pos="above left", at=0.5)
        if c is b:
            c.arrow((0, 0), w, label="w", pos="below left", at=0.5)
    a.caption = "$A$"
    b.caption = "$p(A) = A^2 - 3A + I$"
