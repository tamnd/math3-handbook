"""N5, Chapter 7, fig:argp-szego.

The zeros of the partial sums s_n(z) = 1 + z + ... + z^n/n! of e^z, divided by n, for n = 10, 20 and 40, and the
curve of Szego, the part of |z e^{1 - z}| = 1 with |z| <= 1. By Hurwitz's theorem the zeros of s_n leave every
bounded set, since e^z has no zeros; Szego showed that the zeros of s_n(nz) gather on this curve.

The method: the program finds the zeros of s_n(nz) as the roots of the polynomial with the coefficients n^k/k!, checks
that s_n vanishes there, and draws the curve by solving log r + 1 - r cos t = 0 for r in (0, 1] at each angle t
with bisection. It checks that the zeros lie within 0.18, 0.13 and 0.1 of the curve for n = 10, 20 and 40.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NS = (10, 20, 40)


def scaled_zeros(n):
    coef = [n ** k / math.factorial(k) for k in range(n, -1, -1)]
    zs = np.roots(coef)
    assert max(abs(np.polyval(coef, z)) / sum(abs(c) * abs(z) ** (n - i) for i, c in enumerate(coef))
               for z in zs) < 1e-8
    return zs


ZEROS = {n: scaled_zeros(n) for n in NS}


def radius(t):
    lo, hi = 1e-12, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        if math.log(m) + 1 - m * math.cos(t) < 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


CURVE = [(radius(t) * math.cos(t), radius(t) * math.sin(t))
         for t in [-math.pi + 2 * math.pi * k / 720 for k in range(721)]]
assert all(abs(abs(complex(*p) * np.exp(1 - complex(*p))) - 1) < 1e-9 for p in CURVE)
for n, d in ((10, 0.18), (20, 0.13), (40, 0.1)):
    assert all(min(math.dist((z.real, z.imag), p) for p in CURVE) < d for z in ZEROS[n])
ALT = ("One panel. A closed curve shaped like a rounded wedge with its point at 1 on the real axis and its left side "
       "near minus 0.28. Three sets of dots, for n equal to 10, 20 and 40, lie near the curve, the dots for larger n "
       "closer to it and closer together.")


@figure("n5-argp-szego", size=(FULL * 0.55, 2.6), alt=ALT)
def szego(c):
    c.view(-0.6, 1.25, -0.7, 0.75)
    c.axes(-0.5, 1.1, -0.6, 0.6, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[-0.5, 0.5], over=0.05)
    c.curve(CURVE, color="ink", width=0.8)
    for k, n in enumerate(NS):
        for z in ZEROS[n]:
            c.point((z.real, z.imag), color=f"series{k + 1}", r=1.3)
    c.label((0.36, 0.62), "n = 10", pos="right", size="scriptsize", color="series1")
    c.label((0.53, 0.47), "n = 20", pos="right", size="scriptsize", color="series2")
    c.label((0.68, -0.38), "n = 40", pos="right", size="scriptsize", color="series3")
