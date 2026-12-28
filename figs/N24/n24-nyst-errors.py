"""N24, Chapter 12, fig:nyst-errors. The largest error of the method of Nystroem for u(x) - (1/2) int_0^1 e^(xy) u(y) dy = g.

The solution is u = e^x. The three rules are the trapezoid rule and the rule of Simpson with 2, 4, ..., 16 steps, and the
rules of Gauss with 1 to 9 nodes. The program solves each system, computes u_n with the interpolation formula at 2001 points
and checks the values of the table in Section 12.1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

XX = np.linspace(0, 1, 2001)


def g(x):
    return np.exp(x) - (np.exp(x + 1) - 1) / (2 * (x + 1))


def error(x, w):
    z = np.linalg.solve(np.eye(len(x)) - 0.5 * np.exp(np.outer(x, x)) * w, g(x))
    return np.abs(g(XX) + 0.5 * np.exp(np.outer(XX, x)) @ (w * z) - np.exp(XX)).max()


def equal(n, simpson):
    w = np.full(n + 1, 1 / n)
    w[0] = w[-1] = 0.5 / n
    if simpson:
        w = np.where(np.arange(n + 1) % 2, 4.0, 2.0) / (3 * n)
        w[0] = w[-1] = 1 / (3 * n)
    return np.linspace(0, 1, n + 1), w


def gauss(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (x + 1) / 2, w / 2


STEPS = range(2, 17, 2)
TRAP = [(n + 1, error(*equal(n, False))) for n in STEPS]
SIMP = [(n + 1, error(*equal(n, True))) for n in STEPS]
GAUSS = [(n, error(*gauss(n))) for n in range(1, 10)]
for _n, _v in ((2, 0.355), (4, 0.0814), (8, 0.0199), (16, 0.00495)):
    assert abs(dict(TRAP)[_n + 1] / _v - 1) < 2e-3
for _n, _v in ((2, 0.0164), (4, 1.089e-3), (8, 6.935e-5), (16, 4.356e-6)):
    assert abs(dict(SIMP)[_n + 1] / _v - 1) < 4e-3
for _n, _v in ((1, 0.4732), (2, 0.01057), (3, 8.075e-5), (4, 3.351e-7), (5, 8.797e-10), (6, 1.592e-12)):
    assert abs(dict(GAUSS)[_n] / _v - 1) < 1e-2
assert all(v < 1e-13 for n, v in GAUSS if n >= 7)

ALT = ("Three sequences of dots on a logarithmic scale against the number of nodes. The trapezoid rule falls slowly from 0.4 "
       "with 3 nodes to 0.005 with 17 nodes. Simpson's rule falls from 0.02 to 4 times 10 to the power -6. The rules of "
       "Gauss fall on a steep line that bends down, from 0.5 with 1 node to 10 to the power -12 with 6 nodes, and from 7 "
       "nodes on they stay below 10 to the power -14.")


@figure("n24-nyst-errors", size=(FULL * 0.75, 2.7), aspect="auto", alt=ALT)
def errors(c):
    c.axes(0, 17.5, -16, 0, xlabel=r"\text{nodes}", ylabel="", xticks=[1, 5, 9, 13, 17], yticks=[-16, -12, -8, -4, 0],
           yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"], over=0.6, zero="", origin=(0, -16))
    for seq, col in ((TRAP, "series1"), (SIMP, "series2"), (GAUSS, "series3")):
        pts = [(n, max(math.log10(v), -15.6)) for n, v in seq]
        c.polyline(pts, color=col, width=0.6)
        c.points(pts, color=col, r=1.9)
    c.text((13, math.log10(dict(TRAP)[13])), "trapezoid rule", pos="above", size="footnotesize", color="series1", gap=5)
    c.text((13, math.log10(dict(SIMP)[13])), "Simpson's rule", pos="below", size="footnotesize", color="series2", gap=6)
    c.text((5, math.log10(dict(GAUSS)[5])), "rules of Gauss", pos="right", size="footnotesize", color="series3", gap=7)
