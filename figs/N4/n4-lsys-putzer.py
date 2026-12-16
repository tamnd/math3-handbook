"""N4, Chapter 2, fig:lsys-putzer. The functions r1, r2, r3 of Putzer's method for the eigenvalues -1/2, -1, -2.

The system r1' = l1 r1, r1(0) = 1, r_k' = l_k r_k + r_{k-1}, r_k(0) = 0, is solved by the classical Runge-Kutta
method with the step 0.01 and checked against the closed forms r1 = e^{-t/2}, r2 = 2 e^{-t/2} - 2 e^{-t} and
r3 = (4/3) e^{-t/2} - 2 e^{-t} + (2/3) e^{-2t}, the divided differences of e^{lt}. The program also checks Putzer's
formula e^{tA} = r1 I + r2 (A - l1 I) + r3 (A - l2 I)(A - l1 I) at t = 2 for A = diag(-1/2, -1, -2) plus a
nilpotent part.
"""

import math

import numpy as np
from n4kit import expm, rk4

from mhb.figlib import WIDE, figure

L = (-0.5, -1.0, -2.0)


def field(t, r):
    return [L[0] * r[0], L[1] * r[1] + r[0], L[2] * r[2] + r[1]]


TS, RS = rk4(field, [1.0, 0.0, 0.0], 0.0, 10.0, 1000)
EX = [np.exp(-TS / 2), 2 * np.exp(-TS / 2) - 2 * np.exp(-TS),
      4 / 3 * np.exp(-TS / 2) - 2 * np.exp(-TS) + 2 / 3 * np.exp(-2 * TS)]
for k in range(3):
    assert np.max(np.abs(RS[:, k] - EX[k])) < 1e-8
A = np.array([[-0.5, 1.0, 2.0], [0.0, -1.0, 3.0], [0.0, 0.0, -2.0]])
I = np.eye(3)
i = 200
P1 = A - L[0] * I
P2 = (A - L[1] * I) @ P1
assert np.allclose(RS[i, 0] * I + RS[i, 1] * P1 + RS[i, 2] * P2, expm(A, TS[i]), atol=1e-8)
assert abs(TS[i] - 2) < 1e-12 and math.isclose(RS[0, 0], 1)

ALT = ("Three curves against t from 0 to 10. The first, r1, starts at 1 and decays. The second, r2, starts at 0, "
       "rises to a peak near 0.5 at t about 1.4 and decays. The third, r3, starts at 0, rises more slowly to a "
       "lower peak near t = 2.5 and decays.")
H_IN = 2.3


@figure("n4-lsys-putzer", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def putzer(c):
    c.view(-0.6, 10.8, -0.12, 1.15)
    c.axes(0, 10, 0, 1.05, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.5, 1])
    for k, col in enumerate(("series1", "series2", "series3")):
        c.curve(list(zip(TS, RS[:, k], strict=True)), color=col, width=1.2)
        j = (60, 140, 330)[k]
        c.label((TS[j], RS[j, k]), f"r_{k + 1}", pos="above right", color=col)
