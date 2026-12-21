"""N4, Chapter 5, fig:lvar-monodromy. The monodromy matrix of y'' + (1 - 0.6 cos 2t) y = 0 acting on a circle.

The Mathieu equation with a = 1 and q = 0.3 has the period pi. The program computes M by rk4 (2000 steps) from the
columns (1, 0) and (0, 1), and checks trace -2.2215, det 1 to 1e-9, and the multipliers -1.594 and -0.627 with
eigenvectors close to the diagonals. The dashed curve is the unit circle, the solid one its image under M, and the
area of the image (pi det M) is checked by the shoelace formula.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style
from n4kit import rk4

A, Q = 1.0, 0.3


def f(t, x):
    k = A - 2 * Q * math.cos(2 * t)
    return np.array([x[1], -k * x[0], x[3], -k * x[2]])


_, XS = rk4(f, [1.0, 0.0, 0.0, 1.0], 0.0, math.pi, 2000)
M = np.array([[XS[-1, 0], XS[-1, 2]], [XS[-1, 1], XS[-1, 3]]])
assert abs(np.trace(M) + 2.2215) < 1e-3 and abs(np.linalg.det(M) - 1) < 1e-9
W, V = np.linalg.eig(M)
assert np.max(np.abs(W.imag)) == 0
W, V = W.real, V.real
order = np.argsort(W)
W, V = W[order], V[:, order]
assert abs(W[0] + 1.594) < 1e-3 and abs(W[1] + 0.627) < 1e-3, W
for k in range(2):
    assert abs(abs(V[0, k]) - abs(V[1, k])) < 0.01
TH = np.linspace(0, 2 * math.pi, 241)
CIRC = np.column_stack([np.cos(TH), np.sin(TH)])
IMG = CIRC @ M.T
x, y = IMG[:, 0], IMG[:, 1]
AREA = 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))
assert abs(AREA - math.pi) < 1e-3

ALT = ("The plane of y and y'. A dashed unit circle and a solid ellipse of the same area, which is long along the "
       "diagonal from lower left to upper right and thin along the other diagonal. Two lines through the origin "
       "near the diagonals mark the eigenvectors, labelled with the multipliers minus 1.594 and minus 0.627.")
H_IN = 2.6
B = 1.9


@figure("n4-lvar-monodromy", size=(HALF, H_IN), aspect="equal", alt=ALT)
def monodromy(c):
    c.view(-B, B, -B, B)
    c.axes(-1.7, 1.7, -1.7, 1.7, xlabel="y", ylabel="y'", xticks=(), yticks=(), zero="", halo=True)
    for k, lab, pos in ((0, r"\rho_1 = -1.594", "below right"), (1, r"\rho_2 = -0.627", "above right")):
        v = V[:, k] / np.linalg.norm(V[:, k])
        if v[0] < 0:
            v = -v
        c.segment(tuple(map(float, -1.75 * v)), tuple(map(float, 1.75 * v)), color="muted", width=style.CTRL)
        c.label(tuple(map(float, 1.55 * v)), lab, pos=pos, size="scriptsize", halo=True)
    c.path([tuple(map(float, p)) for p in CIRC], color="ink", width=style.CTRL, dash="dashed", closed=True)
    c.path([tuple(map(float, p)) for p in IMG], color="accent", width=style.CURVE, closed=True)
