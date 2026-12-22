"""N11, Chapter 8, fig:eei-hadamard. The disc moved by t V with V = ((1 + x)^2 / 4, 0), and its first eigenvalue.

The eigenvalue is computed on the fixed disc with the matrix A_t and the density J_t, by Ritz's method with the
functions (1 - r^2) x^i y^j.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R, WR = np.polynomial.legendre.leggauss(24)
R, WR = (R + 1) / 2, WR / 2
M = 64
TH = 2 * math.pi * np.arange(M) / M
X = np.outer(R, np.cos(TH)).ravel()
Y = np.outer(R, np.sin(TH)).ravel()
W = np.outer(WR * R, np.full(M, 2 * math.pi / M)).ravel()
F, GX, GY = [], [], []
for I in range(9):
    for J in range(0, 9 - I, 2):
        BALL, P = 1 - X * X - Y * Y, X ** I * Y ** J
        PX = I * X ** max(I - 1, 0) * Y ** J
        PY = J * X ** I * Y ** max(J - 1, 0)
        F.append(BALL * P)
        GX.append(-2 * X * P + BALL * PX)
        GY.append(-2 * Y * P + BALL * PY)
F, GX, GY = np.array(F), np.array(GX), np.array(GY)


def first(t):
    j = 1 + t * (1 + X) / 2
    k = (GX * (W / j)) @ GX.T + (GY * (W * j)) @ GY.T
    s = (F * (W * j)) @ F.T
    low = np.linalg.inv(np.linalg.cholesky(s))
    return float(np.linalg.eigvalsh(low @ k @ low.T)[0])


J01 = 2.404825557695773
SLOPE = -J01 ** 2 / 2
assert abs(first(0) - J01 ** 2) < 1e-6
assert abs((first(1e-3) - first(-1e-3)) / 2e-3 - SLOPE) < 1e-3
TS = [-0.4 + i / 50 for i in range(41)]
VALUES = [first(t) for t in TS]
assert all(v >= J01 ** 2 + SLOPE * t - 1e-9 for t, v in zip(TS, VALUES))


def rim(t, n=120):
    return [(math.cos(a) + t * (1 + math.cos(a)) ** 2 / 4, math.sin(a)) for a in (2 * math.pi * i / n for i in range(n))]


ALT = ("(a) A disc and two larger closed curves that agree with it at the left end and bulge out to the right. Arrows "
       "point to the right, longest at the right end. (b) A falling curve for t from -0.4 to 0.4 and its dashed tangent "
       "at t = 0, which lies below the curve.")


@figure("n11-eei-hadamard", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.polygon(rim(0), fill=tint("accent", 0.88), color="accent", width=1.3)
    for t in (0.2, 0.4):
        one.path(rim(t), color="ink", width=0.9, closed=True)
    for a in (-70, -35, 0, 35, 70):
        x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        one.arrow((x, y), (x + 0.4 * (1 + x) ** 2 / 4, y), color="muted", width=0.9)
    two.axes(-0.4, 0.4, 4, 8, xlabel="t", ylabel=r"\lambda_1", origin=(-0.4, 4), xticks=[-0.4, -0.2, 0, 0.2, 0.4],
             yticks=[4, 5, 6, 7, 8], over=0.06)
    two.path([(t, J01 ** 2 + SLOPE * t) for t in (-0.4, 0.4)], color="ink", width=0.9, dash="dashed")
    two.path(list(zip(TS, VALUES)), color="accent", width=1.3)
    two.point((0, J01 ** 2), color="ink", r=2)
