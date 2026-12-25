"""N10, Chapter 3, fig:stm-perron. Perron's method for f(x, y) = (x/2, 2y - x^2 + y^2).

Here A = diag(1/2, 2) and F = (0, y^2 - x^2), so the stable part of an orbit is x_k = xi / 2^k, and eq:stm-sum for the
unstable part reads y_k = sum_j 2^-(j+1) (x_{k+j}^2 - y_{k+j}^2). The program truncates the sequences at k = 90,
applies T_xi 100 times to the zero sequence, checks that the last step moves it by less than 1e-15 (the error falls by
a factor of 2 or more in each step), and checks that the fixed point is an orbit (the forward
recursion holds to 1e-14 for k < 20), that psi(0.8) = 0.314333 and psi(1) = 0.460689, that psi is even, that the
first iterate is (4/7) xi^2 / 4^k exactly, and that 4^k y_k tends to (4/7) xi^2 = 0.365714 for xi = 0.8.
Panel (a) draws psi on [-1, 1] and the orbit of xi = 0.8. Panel (b) draws 4^k y_k for T^m(0), m = 1, ..., 4, and
for the fixed point, for k = 0, ..., 7.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

N = 90
W = 0.5 ** np.arange(1, N + 1)


def T(xi, y):
    x = xi * 0.5 ** np.arange(N)
    g = x * x - y * y
    return np.array([np.dot(W[:N - k], g[k:]) for k in range(N)])


def fixed(xi):
    y = np.zeros(N)
    for _ in range(100):
        last, y = y, T(xi, y)
    # The last bits can go on to change on some machines, so the test allows a few units of rounding.
    assert np.abs(y - last).max() < 1e-15
    return y


XI = 0.8
Y = fixed(XI)
X = XI * 0.5 ** np.arange(N)
assert max(abs(Y[k + 1] - (2 * Y[k] - X[k] ** 2 + Y[k] ** 2)) for k in range(20)) < 1e-14
assert abs(Y[0] - 0.314333) < 1e-6 and abs(fixed(1.0)[0] - 0.460689) < 1e-6
assert abs(fixed(-0.6)[0] - fixed(0.6)[0]) < 1e-15
ITS = [np.zeros(N)]
for _ in range(4):
    ITS.append(T(XI, ITS[-1]))
ITS = ITS[1:]
K = np.arange(8)
assert np.allclose(ITS[0][:8], 4 / 7 * XI ** 2 / 4.0 ** K, rtol=1e-12)
assert abs(4.0 ** 30 * Y[30] - 4 / 7 * XI ** 2) < 1e-9
SCALED = [4.0 ** K * y[:8] for y in ITS] + [4.0 ** K * Y[:8]]
assert all(0.28 < v < 0.38 for s in SCALED for v in s)
XS = np.linspace(-1, 1, 81)
PSI = [fixed(x)[0] for x in XS]

ALT = ("Two panels. Left: a curve shaped like a parabola, the stable manifold, with dots of an orbit that start on "
       "it at x = 0.8 and step down along it into the origin. Right: five broken lines of the scaled values 4^k y_k "
       "against k from 0 to 7: four grey lines from light to dark and an accent line. The lightest is level at "
       "0.366; the others start lower at k = 0 and rise to the same level by k = 4.")


@figure("n10-stm-perron", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def perron(a, b):
    a.axes(-1.1, 1.1, -0.05, 0.55, xticks=[-1, 1], yticks=[0.2, 0.4], over=0.08)
    a.path(list(zip(XS, PSI)), color="accent", width=style.CURVE)
    for k in range(8):
        a.point((X[k], Y[k]), r=1.3)
    a.label((X[0], Y[0]), r"x(\xi)_0", pos="right")
    a.caption = r"$W^s(0)$ and the orbit of $\xi = 0.8$"
    b.axes(0, 7.4, 0.28, 0.38, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[0.3, 0.35], xlabel="k", ylabel="4^k y_k",
           origin=(0, 0.28), zero="", over=0.012)
    for m, s in enumerate(SCALED):
        col = "accent" if m == 4 else tint("ink", 0.75 - 0.2 * m)
        b.path(list(zip(K, s)), color=col, width=style.CURVE if m == 4 else style.VECTOR)
        for k in K:
            b.point((k, s[k]), r=1.1, color=col)
    b.caption = r"$4^k y_k$ for $T_\xi^m(0)$ and $x(\xi)$"
