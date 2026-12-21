"""N7, Chapter 11, fig:gelf-tauberian. The zeta function on the line Re s = 1 and on the critical line.

|zeta(1 + it)| and |zeta(1/2 + it)| for 2 <= t <= 30, computed by Euler-Maclaurin summation with N = 20 and the
Bernoulli numbers B_2, ..., B_14:
zeta(s) = sum_{n < N} n^{-s} + N^{1-s}/(s - 1) + N^{-s}/2 + sum_k B_{2k}/(2k)! s(s+1)...(s+2k-2) N^{-s-2k+1}.
The program checks zeta(2) = pi^2/6, that |zeta(1 + it)| stays above 0.3 on the range (its minimum is about 0.326), and
that |zeta(1/2 + it)| is below 1e-6 at the zeros 14.134725, 21.022040 and 25.010858.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

B = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6]


def zeta(s, n=20):
    z = sum(k ** (-s) for k in range(1, n)) + n ** (1 - s) / (s - 1) + 0.5 * n ** (-s)
    for k, b in enumerate(B, 1):
        poch = 1
        for j in range(2 * k - 1):
            poch *= s + j
        z += b / math.factorial(2 * k) * poch * n ** (-s - 2 * k + 1)
    return z


ZEROS = (14.134725, 21.022040, 25.010858)
TS = np.linspace(2, 30, 1401)
ONE = [abs(zeta(1 + 1j * t)) for t in TS]
HALF_ = [abs(zeta(0.5 + 1j * t)) for t in TS]
assert abs(zeta(2) - math.pi ** 2 / 6) < 1e-12
assert 0.3 < min(ONE) < 0.33
assert all(abs(zeta(0.5 + 1j * t)) < 1e-6 for t in ZEROS)
assert max(ONE) < 2.1 and max(HALF_) < 2.9

ALT = ("A graph over t from 2 to 30. A dark curve, |zeta(1 + it)|, wanders between about 0.33 and 2.06 and never "
       "comes near 0. A grey curve, |zeta(1/2 + it)|, rises to about 2.8 and drops to 0 at three points, near "
       "t = 14.13, 21.02 and 25.01, which are marked on the axis.")


@figure("n7-gelf-tauberian", size=(FULL, 2.0), aspect="auto", alt=ALT)
def tauberian(c):
    c.axes(2, 30, 0, 3, xlabel="t", ylabel="", xticks=[10, 20, 30], yticks=[1, 2, 3], origin=(2, 0), over=0.8,
           zero="")
    c.curve(list(zip(TS, HALF_)), color="muted", width=0.8)
    c.curve(list(zip(TS, ONE)), color="series1")
    for t in ZEROS:
        c.point((t, 0), r=1.4, color="muted")
    c.label((29, ONE[-30]), r"|\zeta(1 + i t)|", pos="above left", color="series1", size="scriptsize")
    c.label((5.5, 2.6), r"|\zeta(\tfrac12 + i t)|", pos="right", color="muted", size="scriptsize")
