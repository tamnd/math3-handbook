"""C1, Chapter 5, fig:tgi-spectral. The error of spectral and finite difference derivatives against N.

f(x) = exp(sin x) on N equispaced points, N = 4, 6, ..., 64. The program computes the largest error of the spectral
derivative and of the central differences of orders 2 and 4 against f'(x) = cos x exp(sin x). It checks the numbers
of the Go example (spectral 4.3e-3 and 1.8e-7 for N = 8 and 16 and below 1e-14 at N = 32, and central 3.4e-1, 9.4e-2, 2.6e-2, 6.5e-3 for N = 8, 16, 32,
64) and the slopes -2 and -4 of the differences between N = 32 and 64 within 0.15.
"""

import math

import numpy as np

from _c1 import logaxes
from _tgi import spectral_derivative
from mhb.figlib import FULL, figure, style

NS = list(range(4, 65, 2))


def errors(n):
    h = 2 * math.pi / n
    x = h * np.arange(n)
    v, d = np.exp(np.sin(x)), np.cos(x) * np.exp(np.sin(x))
    c2 = (np.roll(v, -1) - np.roll(v, 1)) / (2 * h)
    c4 = (-np.roll(v, -2) + 8 * np.roll(v, -1) - 8 * np.roll(v, 1) + np.roll(v, 2)) / (12 * h)
    return [float(np.abs(e - d).max()) for e in (spectral_derivative(v), c2, c4)]


E = {n: errors(n) for n in NS}
for n, s, c in ((8, 4.3e-3, 3.4e-1), (16, 1.8e-7, 9.4e-2), (32, None, 2.6e-2), (64, None, 6.5e-3)):
    if s is not None:
        assert abs(E[n][0] / s - 1) < 0.06, (n, E[n][0])
    assert abs(E[n][1] / c - 1) < 0.06, (n, E[n][1])
assert E[32][0] < 1e-14 and E[64][0] < 1e-13
assert abs(math.log2(E[32][1] / E[64][1]) - 2) < 0.1 and abs(math.log2(E[32][2] / E[64][2]) - 4) < 0.15

ALT = ("A plot of the largest error of the derivative against N from 4 to 64, both on scales of powers of ten. The "
       "two finite difference errors fall along straight lines, of slope -2 (black) and -4 (black, dashed). The "
       "accent dots of the spectral derivative fall faster and faster and reach the rounding level of 10^-14 at "
       "N = 32, where the second-order difference still has an error of 0.03.")


@figure("c1-tgi-spectral", size=(FULL, 2.2), aspect="auto", alt=ALT)
def spectral(c):
    logaxes(c, math.log10(4), math.log10(64), -16, 1, xlabel="N", xticks=[math.log10(n) for n in (4, 8, 16, 32, 64)],
            yticks=[-16, -12, -8, -4, 0], xticklabels=["4", "8", "16", "32", "64"], over=0.05)
    xs = [math.log10(n) for n in NS]
    for i, (col, dash) in enumerate((("accent", "solid"), ("ink", "solid"), ("ink", "dashed"))):
        c.polyline([(x, math.log10(E[n][i])) for x, n in zip(xs, NS)], color=col, width=style.VECTOR, dash=dash)
        for x, n in zip(xs, NS):
            c.point((x, math.log10(E[n][i])), r=1.3, color=col, hollow=(i == 2))
    c.label((math.log10(40), math.log10(E[40][1])), "O(h^2)", pos="above", size="footnotesize", gap=4)
    c.label((math.log10(40), math.log10(E[40][2])), "O(h^4)", pos="below left", size="footnotesize", gap=4)
    c.label((math.log10(14), math.log10(E[14][0])), r"\text{spectral}", pos="below left", size="footnotesize",
            color="accent", gap=4)
