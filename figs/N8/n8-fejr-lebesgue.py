"""N8, Chapter 2, fig:fejr-lebesgue. The Lebesgue constants L_N for N = 1, ..., 100 against (4/pi^2) log N.

L_N = (1/pi) int_0^pi |sin((N + 1/2) t)| / sin(t/2) dt. The program integrates it by 12-point Gauss-Legendre rules on
the intervals between the zeros j pi/(N + 1/2), and checks L_10 = 2.2234, L_100 = 3.1388, the bounds of
eq:fejr-lebesgue-bounds, and that L_N - (4/pi^2) log N is 1.27 to two places at N = 100 and N = 1000.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
X, W = np.polynomial.legendre.leggauss(12)


def lebesgue(n):
    a = n + 0.5
    cuts = [j * PI / a for j in range(int(a) + 1)] + [PI]
    tot = 0.0
    for lo, hi in zip(cuts, cuts[1:]):
        if hi <= lo:
            continue
        t = (hi - lo) / 2 * X + (hi + lo) / 2
        tot += (hi - lo) / 2 * float(np.sum(W * np.abs(np.sin(a * t)) / np.sin(t / 2)))
    return tot / PI


L = {n: lebesgue(n) for n in range(1, 101)}
assert round(L[10], 4) == 2.2234 and round(L[100], 4) == 3.1388
for n in range(1, 101):
    assert 4 / PI ** 2 * math.log(n + 1) <= L[n] <= 1 + math.log(PI * (n + 0.5))
for n, ln in ((100, L[100]), (1000, lebesgue(1000))):
    assert round(ln - 4 / PI ** 2 * math.log(n), 2) == 1.27
C = 4 / PI ** 2
assert round(L[1], 3) == 1.436 and all(abs(L[n] - C * math.log(n) - 1.27) < 0.03 for n in range(10, 101))

ALT = ("Dots for the Lebesgue constants L_N, N from 1 to 100, rising slowly from 1.436 to 3.139. A lower curve "
       "(4/pi^2) log N and an upper curve, the same plus 1.27; the dots lie on the upper curve except at the "
       "first few N. The values 2.2234 at N = 10 and 3.1388 at N = 100 are marked.")


@figure("n8-fejr-lebesgue", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def leb(c):
    c.axes(0, 104, 0, 3.6, xlabel="N", ylabel="", xticks=[10, 50, 100], yticks=[1, 2, 3], over=3)
    c.function(lambda x: C * math.log(x), 1, 100, n=300, color="series2", width=0.8, dash="dashed")
    c.function(lambda x: C * math.log(x) + 1.27, 1, 100, n=300, color="series2", width=0.8)
    for n in range(1, 101):
        c.point((n, L[n]), r=0.8, color="series1")
    c.point((10, L[10]), r=1.6, color="series1", label="2.2234", pos="above left", size="scriptsize")
    c.point((100, L[100]), r=1.6, color="series1", label="3.1388", pos="above left", size="scriptsize")
    c.label((70, C * math.log(70)), r"\tfrac{4}{\pi^2} \log N", pos="below right", size="scriptsize",
            color="series2", gap=2)
