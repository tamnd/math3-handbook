"""T3, Chapter 7, fig:anxf-perron-kernel. The kernel I(y, T) with b = 1 against log y for T = 5, 20 and 80.

The program checks the values of the table in Section 7.2 and the bound of the lemma."""

from math import atan, log, pi

import numpy as np

from mhb.figlib import FULL, figure


def kernel(y, T, n=20000):
    t = np.linspace(0, T, n + 1)
    f = (np.exp((1 + 1j * t) * log(y)) / (1 + 1j * t)).real
    return float((f[0] + f[-1] + 4 * f[1::2].sum() + 2 * f[2:-1:2].sum()) * T / n / 3 / pi)


for T, row in ((5, (-0.0402, 0.2804, 0.4372, 0.5943, 1.1671)), (20, (0.0044, -0.0183, 0.4841, 1.0027, 0.9867)),
               (80, (0.0012, -0.0145, 0.4960, 0.9850, 0.9948))):
    assert all(abs(kernel(y, T) - v) < 6e-5 for y, v in zip((0.5, 0.9, 1, 1.1, 2), row))
    assert abs(kernel(1, T) - atan(T) / pi) < 1e-9
U = np.linspace(-1, 1, 501)
C = {T: [kernel(float(np.exp(u)), T, 2000) for u in U] for T in (5, 20, 80)}
for T, v in C.items():
    for u, k in zip(U, v):
        if abs(u) > 1e-9:
            assert abs(k - (u > 0)) <= np.exp(u) * min(1, 1 / (pi * T * abs(u))) + 1e-6
TOP = max(max(v) for v in C.values())
print(TOP)
ALT = ("Three curves over log y from minus 1 to 1, near a gray step from 0 to 1 at log y = 0. The dotted curve is a slow wide wave. "
       "The dashed and the solid curve are steeper at the step, with short waves on both sides that become smaller away from it.")


@figure("t3-anxf-perron-kernel", size=(FULL, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1, 1.12, -0.3, 1.4, xlabel=r"\log y", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[0.5, 1], over=0.06, zero="")
    c.segment((-1, 0), (0, 0), color="muted", width=2.0)
    c.segment((0, 1), (1, 1), color="muted", width=2.0)
    for T, color, dash in ((5, "series3", "dotted"), (20, "series2", "dashed"), (80, "series1", "solid")):
        c.curve(list(zip(U, C[T])), color=color, dash=dash, width=1.0)
