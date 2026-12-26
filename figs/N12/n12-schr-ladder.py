"""N12, Chapter 10, fig:schr-ladder. The ladder of the oscillator -d^2/dx^2 + x^2.

The potential x^2, the levels 2n + 1 for n = 0, ..., 4 between the turning points, and on each level the Hermite
function phi_n, scaled by 0.9 and drawn with the level as its axis. The arrows on the right are a^*, up by one level,
and a, down by one; a sends phi_0 to 0. The program computes the phi_n by the recurrence of alg:schr-hermite and
checks that they are orthonormal and that -phi_n'' + x^2 phi_n = (2n + 1) phi_n by finite differences.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def hermite_functions(n, x):
    out = [math.pi ** -0.25 * np.exp(-x * x / 2)]
    if n > 0:
        out.append(math.sqrt(2) * x * out[0])
    for k in range(1, n):
        out.append(math.sqrt(2 / (k + 1)) * x * out[k] - math.sqrt(k / (k + 1)) * out[k - 1])
    return out


X = np.linspace(-10, 10, 20001)
DX = X[1] - X[0]
PHI = hermite_functions(5, X)
for i in range(5):
    for j in range(5):
        assert abs(np.sum(PHI[i] * PHI[j]) * DX - (i == j)) < 1e-10
    d2 = (PHI[i][2:] - 2 * PHI[i][1:-1] + PHI[i][:-2]) / DX ** 2
    res = -d2 + X[1:-1] ** 2 * PHI[i][1:-1] - (2 * i + 1) * PHI[i][1:-1]
    assert np.max(np.abs(res)) < 1e-4

ALT = ("The parabola y = x^2 from x = -3.3 to 3.3, with horizontal levels at y = 1, 3, 5, 7, 9 between the two "
       "branches. On each level n a wave is drawn with the level as axis: the bump phi_0 on the lowest, and on the "
       "level n a wave with n zeros. On the right, upward arrows labelled a^* and downward arrows labelled a join "
       "neighbouring levels, and a short note says that a phi_0 = 0.")


@figure("n12-schr-ladder", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def ladder(a):
    a.axes(-3.6, 3.6, 0, 10.6, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[1, 3, 5, 7, 9],
           over=0.3, origin=(-3.6, 0))
    a.function(lambda x: x * x, -3.3, 3.3, color="muted", width=0.7)
    xs = np.linspace(-3.4, 3.4, 241)
    for n in range(5):
        e = 2 * n + 1
        t = math.sqrt(e)
        a.segment((-t, e), (t, e), color="light", width=0.6)
        ys = e + 0.9 * hermite_functions(n, xs)[n]
        a.curve(list(zip(xs.tolist(), ys.tolist())), color="series1", width=0.8)
        a.label((3.4, e), f"\\varphi_{n}", pos="right", size="scriptsize", color="series1")
    for n in range(4):
        a.arrow((4.6, 2 * n + 1.25), (4.6, 2 * n + 2.75), color="series2", width=0.6)
        a.arrow((5.3, 2 * n + 2.75), (5.3, 2 * n + 1.25), color="series3", width=0.6)
    a.label((4.6, 9), "a^*", pos="above", size="scriptsize", color="series2")
    a.label((5.3, 9), "a", pos="above", size="scriptsize", color="series3")
    a.label((4.95, 0.4), "a\\varphi_0 = 0", pos="center", size="scriptsize", color="series3")
