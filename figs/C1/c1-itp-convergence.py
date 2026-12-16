"""C1, Chapter 3, fig:itp-convergence. The error of interpolation against the degree n for three cases.

The largest error on 4001 points of [-1, 1] of the interpolant of degree n by the barycentric formula:
- Runge's function 1/(1 + 25 x^2) on the Chebyshev points cos(j pi/n): the error falls like rho^-n with
  rho = 1/5 + sqrt(1 + 1/25), about 1.2198, set by the poles +- i/5 (C4 proves this). The program fits the slope of
  log10 of the error for n from 20 to 120 and checks it against -log10 rho to 3%, and checks that the error stays below 10^-14,
  near the level of rounding, for n from 180 to 200.
- |x| on the Chebyshev points (even n): the error falls only like 1/n; the program checks that n times the error
  stays between 0.59 and 0.6 for n from 10 to 200.
- Runge's function on equispaced points: the error grows, for n from 2 to 60, beyond 10^8.
"""

import math

import numpy as np

from _c1 import logaxes
from _itp import bary, chebyshev, equispaced, runge
from mhb.figlib import FULL, figure, style

T = np.linspace(-1, 1, 4001)


def cheb_w(n):
    w = (-1.0) ** np.arange(n + 1)
    w[0] /= 2
    w[-1] /= 2
    return w


def equi_w(n):
    return np.array([(-1.0) ** j * math.comb(n, j) for j in range(n + 1)])


def err(f, x, w):
    return np.abs(bary(x, w, f(x), T) - f(T)).max()


RC = [(n, err(runge, chebyshev(n), cheb_w(n))) for n in range(2, 201, 2)]
AC = [(n, err(np.abs, chebyshev(n), cheb_w(n))) for n in range(2, 201, 2)]
RE = [(n, err(runge, equispaced(n), equi_w(n))) for n in range(2, 61, 2)]
RHO = 0.2 + math.sqrt(1 + 1 / 25)
d = dict(RC)
slope = (math.log10(d[120]) - math.log10(d[20])) / 100
assert abs(slope / -math.log10(RHO) - 1) < 0.03
assert all(0.59 < n * e < 0.6 for n, e in AC if n >= 10)
assert max(e for n, e in RC if n >= 180) < 1e-14
assert dict(RE)[60] > 1e8 and dict(RE)[10] > 1


def logs(v):
    return [(n, math.log10(max(e, 1e-17))) for n, e in v]


ALT = ("A plot of the largest error against n from 0 to 200 on a scale of powers of ten from 10^-16 to 10^10. "
       "The black dots, Runge's function on equally spaced points, climb from about 1 to about 4 times 10^8 at n = "
       "60. The accent dots, Runge's function on Chebyshev points, fall along a straight line to about 10^-14 near n "
       "= 160 and then level off near 10^-15. A thin dashed line beside them has the slope of 1.22 to the power -n. The hollow "
       "dots, |x| on Chebyshev points, fall slowly, from 10^-1 to about 3 times 10^-3.")


@figure("c1-itp-convergence", size=(FULL, 2.3), aspect="auto", alt=ALT)
def conv(c):
    logaxes(c, 0, 200, -16, 10, xlabel="n", ylabel="", xticks=[0, 40, 80, 120, 160, 200],
            yticks=[-16, -12, -8, -4, 0, 4, 8], xlog=False, xticklabels=["0", "40", "80", "120", "160", "200"], over=5)
    c.segment((10, math.log10(d[20]) - 10 * math.log10(RHO) + 0.8), (170, math.log10(d[20]) - 150 * math.log10(RHO) + 0.8),
              color="muted", width=style.CONSTR, dash="dashed")
    for p in logs(RE):
        c.point(p, r=1.2)
    for p in logs(RC):
        c.point(p, r=1.2, color="accent")
    for p in logs(AC)[::2]:
        c.point(p, r=1.3, hollow=True)
    c.label((60, math.log10(dict(RE)[60])), r"\text{Runge, equispaced}", pos="right", size="footnotesize")
    c.label((95, math.log10(d[90])), r"\text{Runge, Chebyshev}", pos="above right", size="footnotesize",
            color="accent")
    c.label((180, math.log10(dict(AC)[180])), r"\lvert x \rvert", pos="above", size="footnotesize", gap=4)
