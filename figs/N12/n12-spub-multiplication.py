"""N12, Chapter 4, fig:spub-multiplication. The operator -d^2/dx^2 in position space and in frequency space.

For u(x) = exp(-pi x^2): (a) u and -u'' = (2 pi - 4 pi^2 x^2) exp(-pi x^2) on [-2, 2]. (b) The transforms
u^(xi) = exp(-pi xi^2) and 4 pi^2 xi^2 exp(-pi xi^2), with the transform int f(x) exp(-2 pi i x xi) dx. The program
checks -u'' by a difference quotient and both transforms by a Riemann sum on [-8, 8].
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi


def u(x):
    return np.exp(-PI * x * x)


def minus_u2(x):
    return (2 * PI - 4 * PI * PI * x * x) * np.exp(-PI * x * x)


def mult(xi):
    return 4 * PI * PI * xi * xi * np.exp(-PI * xi * xi)


H = 1e-4
for x in (0.0, 0.3, 0.8, 1.5):
    fd = -(u(x + H) - 2 * u(x) + u(x - H)) / (H * H)
    assert abs(fd - minus_u2(x)) < 1e-5, x
XQ = np.linspace(-8, 8, 16001)
DX = XQ[1] - XQ[0]
for xi in (0.0, 0.4, 1.0, 1.7):
    ker = np.exp(-2j * PI * XQ * xi)
    assert abs(np.sum(u(XQ) * ker) * DX - u(xi)) < 1e-12
    assert abs(np.sum(minus_u2(XQ) * ker) * DX - mult(xi)) < 1e-10
YLO, YHI = -3.2, 6.8
assert minus_u2(0.0) < YHI and minus_u2(math.sqrt(1.5 / PI)) > YLO and mult(1 / math.sqrt(PI)) < YHI

ALT = ("Two panels drawn at the same scale. Left: the Gaussian bump u, of height 1, and the curve -u'', which is 2 pi "
       "at 0, crosses zero near plus and minus 0.4 and dips below zero on both sides before returning to 0. Right: the "
       "transform of u, the same bump, and the transform of -u'', a curve that is 0 at the origin and has two humps "
       "of height about 4.6 near plus and minus 0.56.")


@figure("n12-spub-multiplication", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def multiplication(a, b):
    a.axes(-2, 2, YLO, YHI, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[-2, 0, 2, 4, 6],
           origin=(-2, 0))
    b.axes(-2, 2, YLO, YHI, xlabel=r"\xi", ylabel="", xticks=[-1, 0, 1], yticks=[-2, 0, 2, 4, 6],
           origin=(-2, 0))
    a.function(u, -2, 2, n=200, color="ink", width=0.8)
    a.function(minus_u2, -2, 2, n=300, color="accent")
    b.function(u, -2, 2, n=200, color="ink", width=0.8)
    b.function(mult, -2, 2, n=300, color="accent")
    a.label((0.5, float(u(0.5))), "u", pos="above right", size="footnotesize")
    a.label((0.15, float(minus_u2(0.15))), "-u''", pos="right", size="footnotesize", color="accent")
    b.label((0.5, float(u(0.5))), r"\hat u", pos="above right", size="footnotesize")
    b.label((0.9, float(mult(0.9))), r"4\pi^2\xi^2 \hat u", pos="right", size="footnotesize", color="accent")
    a.caption = "position"
    b.caption = "frequency"
