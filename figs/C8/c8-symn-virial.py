"""C8, Chapter 5, fig:symn-virial. The running averages of 2T and -U on the running Kepler orbit.

The averages up to the time t come from the trapezoidal rule. The program asserts that they differ by at most
e sqrt(a)/t = 0.588/t, the bound of ex:symn-virial-orbit, that both equal 0.56 to 1e-5 at full periods, and that
at twenty periods they agree to 1e-3.
"""

import math

import numpy as np
from symnkit import A, ECC, PERIOD, kepler, points, rk4

from mhb.figlib import figure, style

K, N = 20, 2000
S = rk4(kepler, (1, 0, 0, 1.2), K * PERIOD, K * N)
H = PERIOD / N
KIN = S[:, 2] ** 2 + S[:, 3] ** 2
POT = 1 / np.hypot(S[:, 0], S[:, 1])


def mean(g):
    s = np.concatenate([[0.0], np.cumsum((g[1:] + g[:-1]) / 2 * H)])
    return np.concatenate([[g[0]], s[1:] / (H * np.arange(1, len(g)))])


MK, MP = mean(KIN), mean(POT)
TS = H * np.arange(len(KIN))
assert abs(ECC * math.sqrt(A) - 0.588) < 1e-4
assert np.all(np.abs(MK - MP)[1:] <= ECC * math.sqrt(A) / TS[1:] + 1e-5)
for j in range(1, K + 1):
    assert abs(MK[j * N] - 0.56) < 1e-5 and abs(MP[j * N] - 0.56) < 1e-5
assert abs(MK[-1] - MP[-1]) < 1e-3
SHOW = 5 * N

ALT = ("Two curves against the number of periods from 0 to 5. One starts at 1.44 and one at 1. They fall, cross a dashed "
       "level line at 0.56 together after each full period, and their waves about it become smaller. The first curve "
       "has the larger waves.")


@figure("c8-symn-virial", size=(5.0, 2.6), aspect="auto", alt=ALT)
def virial(c):
    c.axes(0, 5.3, 0.2, 1.55, xlabel=r"\tau/T", ylabel="", xticks=(1, 2, 3, 4, 5), yticks=(0.56, 1.0, 1.44),
           origin=(0, 0.2), zero="")
    c.segment((0, 0.56), (5.1, 0.56), color="muted", width=style.CONSTR, dash="dashed")
    x = TS / PERIOD
    c.curve(points(np.column_stack([x, MK])[:SHOW + 1:10]), color="series1")
    c.curve(points(np.column_stack([x, MP])[:SHOW + 1:10]), color="series2")
    c.label((0.03, 1.44), r"\langle 2T\rangle_\tau", pos="right", color="series1", gap=6)
    j = int(0.13 * N)
    c.label((float(x[j]), float(MP[j])), r"\langle -U\rangle_\tau", pos="above right", color="series2", gap=5)
