"""N12, Chapter 7, fig:krel-anharmonic. The divergent series of the anharmonic oscillator.

E(beta) is the ground state of -d^2/dx^2 + x^2 + beta x^4, computed as the lowest eigenvalue of the 60 x 60 Hermite
matrix of alg:krel-hermite-matrix. The coefficients E_k come from the Bender-Wu recursion in exact rationals.
(a) E(beta) and the partial sums of orders 1 to 4 on 0 <= beta <= 0.5, each cut off where it leaves the frame.
(b) log10 of the error of the partial sum of order K, for beta = 0.01 (K <= 10, above the rounding floor near
1e-14) and beta = 0.1 (K <= 12). The program checks E_1, E_2, E_3, the values of E(beta) quoted in the chapter,
the claims of the text about orders 6 and 8, and that the error for beta = 0.1 is least at K = 6.
"""

import math
from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure


def hermite_ground(n, c2, c4):
    m = n + 4
    x = np.zeros((m, m))
    for k in range(1, m):
        x[k - 1, k] = x[k, k - 1] = math.sqrt(k / 2)
    x2 = x @ x
    x4 = x2 @ x2
    h = (c2 - 1) * x2[:n, :n] + c4 * x4[:n, :n] + np.diag(2 * np.arange(n) + 1.0)
    return np.linalg.eigvalsh(h)[0]


def bender_wu(kmax):
    p, e = [[F(1)]], [F(1)]
    for k in range(1, kmax + 1):
        top = 2 * k
        rhs = [F(0)] * (top + 1)
        for m, c in enumerate(p[k - 1]):
            rhs[m + 2] -= c
        for j in range(1, k):
            for m, c in enumerate(p[k - j]):
                rhs[m] += e[j] * c
        c = [F(0)] * (top + 2)
        for m in range(top, 0, -1):
            c[m] = (rhs[m] + (2 * m + 2) * (2 * m + 1) * c[m + 1]) / (4 * m)
        e.append(-2 * c[1] - rhs[0])
        p.append(c[:top + 1])
    return e


EK = bender_wu(12)
assert EK[1] == F(3, 4) and EK[2] == F(-21, 16) and EK[3] == F(333, 64)
EKF = [float(v) for v in EK]


def E(b):
    return hermite_ground(60, 1, b)


for b, v in ((0.1, 1.0652855095437), (0.2, 1.1182926543670), (0.5, 1.2418540596515), (1, 1.3923516415303)):
    assert abs(E(b) - v) < 2e-13
    assert abs(hermite_ground(80, 1, b) - E(b)) < 1e-13


def partial(b, k):
    return sum(EKF[j] * b ** j for j in range(k + 1))


ERR01 = [abs(E(0.01) - partial(0.01, k)) for k in range(11)]
ERR1 = [abs(E(0.1) - partial(0.1, k)) for k in range(13)]
assert ERR01[8] < 3e-12 and min(ERR01) > 1e-14
assert int(np.argmin(ERR1)) == 6 and 9e-4 <= ERR1[6] < 1e-3

BS = np.linspace(0, 0.5, 101)
EB = [E(b) for b in BS]
Y0, Y1 = 0.95, 1.45


def cut(order):
    pts = []
    for b in BS:
        y = partial(b, order)
        if not Y0 <= y <= Y1:
            break
        pts.append((float(b), y))
    return pts


ALT = ("Two panels. Left: against beta from 0 to 0.5, the exact ground state energy rising from 1 to 1.24, and four "
       "partial sums that agree with it near 0 and then part from it: the first order runs above it and the second "
       "below it as far as beta = 0.5, the third leaves upwards near 0.4 and the fourth downwards near 0.32. Right: "
       "the error on a log scale against the order K; for beta = 0.01 it falls steadily to about 1e-13 at K = 10; "
       "for beta = 0.1 it falls to about 1e-3 at K = 6 and then rises again.")


@figure("n12-krel-anharmonic", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def anharmonic(a, b):
    a.axes(0, 0.5, Y0, Y1, xlabel="\\beta", ylabel="", xticks=[0.25, 0.5], yticks=[1, 1.2, 1.4], origin=(0, Y0))
    cols = ["series2", "series3", "series4", "series5"]
    for order, col in zip(range(1, 5), cols):
        a.curve(cut(order), color=col, width=0.8)
    a.curve(list(zip(BS.tolist(), EB)), color="series1", width=1.4)
    a.label((0.5, EB[-1]), "E(\\beta)", pos="right", size="scriptsize", color="series1")
    b.axes(0, 12, -14, 1, xlabel="K", ylabel="\\log_{10} \\text{error}", xticks=[2, 4, 6, 8, 10, 12],
           yticks=[-12, -8, -4, 0], origin=(0, -14))
    for errs, col, name, pos in ((ERR01, "series1", "\\beta = 0.01", "right"),
                                 (ERR1, "series2", "\\beta = 0.1", "above left")):
        pts = [(k, math.log10(v)) for k, v in enumerate(errs)]
        b.curve(pts, color=col, width=0.8)
        for p in pts:
            b.point(p, color=col, r=1.2)
        b.label(pts[-1], name, pos=pos, size="scriptsize", color=col)
    a.caption = r"$E(\beta)$ and the partial sums"
    b.caption = r"the error of order $K$"
