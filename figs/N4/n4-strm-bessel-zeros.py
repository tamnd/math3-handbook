"""N4, Chapter 8, fig:strm-bessel-zeros. The functions u_0 = sqrt(x) J_0(x) and u_1 = sqrt(x) J_1(x) on [0, 20], which
solve u'' + (1 + (1/4 - nu^2) / x^2) u = 0, with their zeros (thm:strm-comparison, thm:strm-separation).

J_n is computed from Bessel's integral J_n(x) = (1/pi) int_0^pi cos(n s - x sin s) ds by the trapezoidal rule. The
program checks the first zeros against 2.40483 and 3.83171, that the zeros of J_0 and J_1 alternate, that the gaps
between zeros of J_0 are less than pi and the gaps between zeros of J_1 are greater than pi.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

SS = np.linspace(0.0, math.pi, 201)


def bessel(n, x):
    return float(np.trapezoid(np.cos(n * SS - x * np.sin(SS)), SS)) / math.pi


def zero(n, a, b):
    fa = bessel(n, a)
    for _ in range(60):
        m = (a + b) / 2
        if fa * bessel(n, m) <= 0:
            b = m
        else:
            a, fa = m, bessel(n, m)
    return (a + b) / 2


XS = np.linspace(0.0, 20.0, 801)
J0 = [bessel(0, x) for x in XS]
J1 = [bessel(1, x) for x in XS]


def zeros(n, ys):
    return [zero(n, float(XS[i - 1]), float(XS[i])) for i in range(2, len(XS)) if ys[i - 1] * ys[i] < 0]


Z0, Z1 = zeros(0, J0), zeros(1, J1)
assert abs(Z0[0] - 2.40483) < 1e-5 and abs(Z1[0] - 3.83171) < 1e-5
ALL = sorted([(z, 0) for z in Z0] + [(z, 1) for z in Z1])
assert all(ALL[i][1] != ALL[i + 1][1] for i in range(len(ALL) - 1))
assert all(b - a < math.pi for a, b in zip(Z0, Z0[1:]))
assert all(b - a > math.pi for a, b in zip(Z1, Z1[1:]))

ALT = ("Two oscillating curves on the interval from 0 to 20, the functions square root of x times J zero and "
       "square root of x times J one, with almost constant heights near 0.8. Their zeros, marked on the axis, "
       "alternate. The zeros of the first curve are a little less than pi apart, and those of the second a "
       "little more than pi apart.")
H_IN = 2.0


@figure("n4-strm-bessel-zeros", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def besselzeros(c):
    c.view(-1.2, 22.2, -1.0, 1.02)
    c.axes(0, 21.6, -0.92, 0.95, xlabel="x", ylabel="u", xticks=[5, 10, 15, 20], yticks=[-0.5, 0.5],
           over=0.05, halo=True)
    c.path([(float(x), math.sqrt(x) * y) for x, y in zip(XS, J0)], color="series1", width=style.CURVE)
    c.path([(float(x), math.sqrt(x) * y) for x, y in zip(XS, J1)], color="series2", width=style.VECTOR, dash="dashed")
    for z in Z0:
        c.point((z, 0.0), color="series1")
    for z in Z1:
        c.point((z, 0.0), color="series2", hollow=True)
    c.label((1.9, 0.8), r"\sqrt{x}\, J_0", pos="above", color="series1", size="footnotesize")
