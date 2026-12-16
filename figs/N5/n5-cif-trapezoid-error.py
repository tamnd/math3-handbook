"""N5, Chapter 4, fig:cif-trapezoid-error.

The error of the Taylor coefficient a_2 of f(z) = e^z/(1 + z^2) about 0, computed from N values of f on the circle
|z| = r by the trapezoid rule, for r = 0.5 and r = 0.8 and N = 4, 8, ..., 64. The poles of f at i and -i lie on the
unit circle, so the error falls like r^N (dashed lines) until it meets the rounding error, near 1e-16. The vertical
axis shows log10 of the error.

The method: the program computes the coefficients with the discrete Fourier sum of the chapter (the same as the Go
program of alg:cif-coefficients) and compares them with the coefficient from 1024 points.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return cmath.exp(z) / (1 + z * z)


def coeff(r, n, m):
    s = sum(f(r * cmath.exp(2j * math.pi * k / n)) * cmath.exp(-2j * math.pi * k * m / n) for k in range(n))
    return s / (n * r ** m)


EXACT = coeff(0.5, 1024, 2)
assert abs(EXACT + 0.5) < 1e-14
NS = list(range(4, 68, 4))
RS = (0.5, 0.8)
ERR = {r: [max(abs(coeff(r, n, 2) - EXACT), 1e-17) for n in NS] for r in RS}
assert 1e-6 < ERR[0.5][3] < 1e-4 and ERR[0.5][-1] < 1e-14
assert 1e-8 < ERR[0.8][-1] < 1e-6
ALT = ("A graph with N from 0 to 64 across and the logarithm of the error from minus 16 to 0 up. Two lines of dots fall "
       "from left to right: the dots for r = 0.5 fall steeply and level off near minus 16 from N = 48 on; the dots "
       "for r = 0.8 fall more slowly and reach about minus 6.5 at N = 64. Dashed lines of slope log r follow each.")


@figure("n5-cif-trapezoid-error", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def trapezoid(c):
    c.view(-8, 74, -18.5, 2.2)
    c.axes(0, 66, -17, 0, xlabel="N", ylabel="", xticks=[16, 32, 48, 64], yticks=[-16, -12, -8, -4, 0],
           grid=True, over=3, origin=(0, -17), zero="")
    for k, r in enumerate(RS):
        col = f"series{k + 1}"
        pts = [(n, math.log10(e)) for n, e in zip(NS, ERR[r])]
        c.path(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.4)
        end = min(64, -17 / math.log10(r))
        c.segment((4, 4 * math.log10(r)), (end, end * math.log10(r)), color=col, width=0.5, dash="dashed")
        c.label(pts[-1] if r == 0.8 else (40, 40 * math.log10(r)), f"r = {r}", pos="above right", size="scriptsize",
                color=col)
    c.label((0, 2), "\\log_{10} e_N", pos="above right", size="scriptsize")
