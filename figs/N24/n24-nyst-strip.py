"""N24, Chapter 12, fig:nyst-strip. The strip of a periodic function, and the errors for the equation on the ellipse.

Left: the poles of 1/(5 - 3 cos t) are at 2 pi k + i log 3 and 2 pi k - i log 3. Right: the equation of Section 5.1 on the
ellipse with the half axes 2 and 1 and the data e^(x_1) cos x_2, by the method of Nystroem with N equal steps. The program
solves the systems and checks the errors of the table in Section 12.5, and it checks the width .370 for the point (.5, .3).
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

LOG3 = math.log(3)
for _s in (1, -1):
    assert abs(5 - 3 * cmath.cos(2 * math.pi + _s * 1j * LOG3)) < 1e-12


def solve(n):
    """The nodes and the density for (K - 1/2) phi = f, with the double layer kernel in the parameter."""
    t = 2 * math.pi * np.arange(n) / n
    return t, np.linalg.solve(kernel(t, t) * 2 * math.pi / n - np.eye(n) / 2, data(t))


def kernel(t, s):
    # (x(t) - y(s)) . n(s) |y'(s)| / (2 pi |x(t) - y(s)|^2) for the ellipse (2 cos, sin): half axes 2 and 1
    return -(1 / (2 * math.pi)) * 2 / (5 - 3 * np.cos(np.add.outer(t, s)))


def data(t):
    return np.exp(2 * np.cos(t)) * np.cos(np.sin(t))


def direct(t, s):
    x, y = (2 * np.cos(t), np.sin(t)), (2 * np.cos(s), np.sin(s))
    dx, dy = x[0] - y[0], x[1] - y[1]
    return (dx * np.cos(s) + dy * 2 * np.sin(s)) / (2 * math.pi * (dx ** 2 + dy ** 2))


SIGN = direct(0.3, 1.7) / kernel(np.array([0.3]), np.array([1.7]))[0, 0]
assert abs(SIGN - 1) < 1e-12
FINE = 2 * math.pi * np.arange(256) / 256


def density(n):
    t, z = solve(n)
    return 2 * (kernel(FINE, t) @ z * 2 * math.pi / n - data(FINE))


def value(n, p):
    t, z = solve(n)
    dx, dy = p[0] - 2 * np.cos(t), p[1] - np.sin(t)
    return float(z @ ((dx * np.cos(t) + dy * 2 * np.sin(t)) / (dx ** 2 + dy ** 2)) / n)


REF = density(64)
PHI = [(n, np.abs(density(n) - REF).max()) for n in range(4, 29, 4)]
for _n, _v in ((8, 2.8e-2), (12, 3.8e-4), (16, 4.7e-6), (20, 5.9e-8), (24, 7.3e-10), (28, 9.1e-12)):
    assert abs(dict(PHI)[_n] / _v - 1) < 0.03, (_n, dict(PHI)[_n])
P = (0.5, 0.3)
EXACT = math.exp(P[0]) * math.cos(P[1])
VAL = [(n, abs(value(n, P) - EXACT)) for n in range(8, 65, 8)]
assert abs(dict(VAL)[32] / 3.8e-6 - 1) < 0.02 and abs(dict(VAL)[64] / 1.6e-11 - 1) < 0.05
_z = complex(*P)
WIDTH = min(abs(math.log(abs(w))) for z in (_z, _z.conjugate()) for w in np.roots([1.5, -z, 0.5]))
assert abs(WIDTH - 0.370) < 5e-4

ALT = ("Two panels. Left, a shaded strip around the real axis over three periods, with the edges at plus and minus log 3. "
       "Three dots stand on the upper edge and three on the lower edge, one pair in each period. Right, two sequences of "
       "dots on a logarithmic scale against N. The errors of the density fall along a steep dashed line to 10 to the power "
       "-11 at N = 28. The errors of the value at an inner point stay near a flatter dashed line and reach this size at "
       "N = 64.")


@figure("n24-nyst-strip", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def strip(a, b):
    x0, x1 = -3 * math.pi, 3 * math.pi
    a.region([(x0, -LOG3), (x1, -LOG3), (x1, LOG3), (x0, LOG3)], color="series1")
    a.axes(x0, x1, -1.9, 1.9, xlabel="", ylabel=r"\operatorname{Im} t",
           xticks=[-2 * math.pi, 2 * math.pi], xticklabels=[r"-2\pi", r"2\pi"], yticks=(), over=0.35, zero="")
    a.label((x1, 0), r"\operatorname{Re} t", pos="above left", size="footnotesize", gap=3)
    for s in (1, -1):
        a.segment((x0, s * LOG3), (x1, s * LOG3), color="series1", width=0.8, dash="dashed")
        for k in (-1, 0, 1):
            a.point((2 * math.pi * k, s * LOG3), color="ink", r=2.0)
    a.label((0, LOG3), r"i \log 3", pos="above right", size="footnotesize", gap=4)
    a.label((0, -LOG3), r"-i \log 3", pos="below right", size="footnotesize", gap=4)
    b.axes(0, 68, -14, 1, xlabel="N", ylabel="", xticks=[16, 32, 48, 64], yticks=[-12, -8, -4, 0],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], over=2, zero="", origin=(0, -14))
    for seq, col, rate, n0 in ((PHI, "series1", LOG3, 16), (VAL, "series2", WIDTH, 32)):
        d = math.log10(dict(seq)[n0]) + n0 * rate / math.log(10)
        top, low = max(2, (d - 0.6) * math.log(10) / rate), min(66, (d + 13.4) * math.log(10) / rate)
        b.segment((top, d - top * rate / math.log(10)), (low, d - low * rate / math.log(10)), color="muted", width=0.7,
                  dash="dashed")
        b.points([(n, math.log10(v)) for n, v in seq], color=col, r=1.9)
    b.label((26, -10.2), r"\varphi_N", pos="left", size="footnotesize", color="series1", gap=9)
    b.text((46, math.log10(dict(VAL)[32]) - 14 * WIDTH / math.log(10)), "value at $(.5, .3)$", pos="above right",
           size="footnotesize", color="series2", gap=4)
