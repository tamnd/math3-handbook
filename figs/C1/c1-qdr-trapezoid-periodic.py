"""C1, Chapter 6, fig:qdr-trapezoid-periodic. The trapezoidal rule for a periodic and for a non-periodic integral.

The same function f(x) = e^(cos x) is integrated over a full period [0, 2 pi] and over [0, pi/2] with n panels,
n = 2, 4, ..., 64. The reference values come from Gauss-Legendre with 60 and 40 nodes. The program checks that the
periodic error is below 1e-14 from n = 16 on and falls by more than a factor 100 per step of 2 in n from n = 4 to 12, and
that n^2 times the other error tends to (pi/2)^2/12 |f'(pi/2) - f'(0)| = 0.2056.
"""

import math

from _c1 import logaxes
from _qdr import gauss
from mhb.figlib import FULL, figure, style


def f(x):
    return math.exp(math.cos(x))


def trap(a, b, n):
    h = (b - a) / n
    return h * (sum(f(a + j * h) for j in range(1, n)) + (f(a) + f(b)) / 2)


IP, INP = gauss(f, 0, 2 * math.pi, 60), gauss(f, 0, math.pi / 2, 40)
NS = list(range(2, 65, 2))
PER = {n: abs(trap(0, 2 * math.pi, n) - IP) for n in NS}
NON = {n: abs(trap(0, math.pi / 2, n) - INP) for n in NS}
assert all(PER[n] < 1e-14 for n in NS if n >= 16)
assert all(PER[n] / PER[n + 2] > 100 for n in range(4, 12, 2))
LEAD = (math.pi / 2) ** 2 / 12 * abs(-math.sin(math.pi / 2) * f(math.pi / 2))
assert abs(64 ** 2 * NON[64] - LEAD) < 1e-3 and abs(LEAD - 0.2056) < 1e-4


def y(v):
    return max(math.log10(v), -16) if v > 0 else -16


ALT = ("A plot of the error against the number of panels n from 0 to 64, on a scale of powers of ten from 10^-16 to "
       "1. The accent dots for the full period fall steeply, reach the rounding level near 10^-15 at n = 16 and stay "
       "there. The black dots for the interval [0, pi/2] fall slowly along a gentle curve, from 5 times 10^-2 to "
       "about 5 times 10^-5.")


@figure("c1-qdr-trapezoid-periodic", size=(FULL, 2.2), aspect="auto", alt=ALT)
def periodic(c):
    logaxes(c, 0, 64, -16, 1, xlabel="n", xticks=[0, 16, 32, 48, 64], yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=["0", "16", "32", "48", "64"], over=1)
    for n in NS:
        c.point((n, y(PER[n])), r=1.5, color="accent")
        c.point((n, y(NON[n])), r=1.5)
    c.label((10, y(PER[10])), r"[0, 2\pi]", pos="right", size="footnotesize", color="accent", gap=5)
    c.label((40, y(NON[40])), r"[0, \pi/2]", pos="above", size="footnotesize", gap=4)
