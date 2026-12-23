"""N12, Chapter 9, fig:mmax-opening. Gaussian trial functions give upper bounds for two ground states.

(a) The Rayleigh quotient E(a) = a/2 + 3/(4a^2) of exp(-a x^2/2) for -d^2/dx^2 + x^4, with its minimum
(3/4) 3^(1/3) at a = 3^(1/3), above the ground state 1.0603620905 (dashed), which is the lowest eigenvalue of the
60 x 60 Hermite matrix. (b) The Rayleigh quotient 3a/2 - 2 sqrt(a/pi) of exp(-a|x|^2/2) for -Delta - 1/|x| in R^3,
with its minimum -2/(3 pi) at a = 4/(9 pi), above the ground state -1/4 (dashed). The program checks both
quotients against numerical integrals and the minima against a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def quartic_ground(n):
    m = n + 4
    x = np.zeros((m, m))
    for k in range(1, m):
        x[k - 1, k] = x[k, k - 1] = math.sqrt(k / 2)
    x2 = x @ x
    h = -x2[:n, :n] + (x2 @ x2)[:n, :n] + np.diag(2 * np.arange(n) + 1.0)
    return np.linalg.eigvalsh(h)[0]


MU1 = quartic_ground(60)
assert abs(MU1 - 1.0603620905) < 1e-9


def eq(a):
    return a / 2 + 3 / (4 * a * a)


def eh(a):
    return 1.5 * a - 2 * math.sqrt(a / math.pi)


X = np.linspace(-12, 12, 24001)
DX = X[1] - X[0]
R = np.linspace(0, 30, 30001)[1:]
DR = R[1] - R[0]
for a in (0.5, 1.0, 2.0):
    u = np.exp(-a * X * X / 2)
    du = -a * X * u
    num = np.sum(du * du + X ** 4 * u * u) * DX
    assert abs(num / (np.sum(u * u) * DX) - eq(a)) < 1e-9
    v = np.exp(-a * R * R / 2)
    dv = -a * R * v
    num = np.sum((dv * dv - v * v / R) * R * R) * DR
    assert abs(num / (np.sum(v * v * R * R) * DR) - eh(a)) < 1e-5
AQ = 3 ** (1 / 3)
AH = 4 / (9 * math.pi)
assert abs(eq(AQ) - 0.75 * AQ) < 1e-14 and abs(eh(AH) + 2 / (3 * math.pi)) < 1e-14
GRID = np.linspace(0.05, 3, 5901)
assert min(eq(a) for a in GRID) >= eq(AQ) - 1e-12 and min(eh(a) for a in GRID) >= eh(AH) - 1e-12
assert eq(AQ) > MU1 and eh(AH) > -0.25

ALT = ("Two panels. Left: against a from 0.6 to 3, the curve a/2 + 3/(4a^2) falls to its minimum 1.08 at "
       "a = 1.44 and rises again, always above a dashed line at 1.06, the true ground state. Right: against a "
       "from 0 to 0.6, the curve 3a/2 - 2 sqrt(a/pi) falls from 0 to its minimum -0.21 at a = 0.14 and rises, "
       "above a dashed line at -0.25, the ground state of hydrogen.")


@figure("n12-mmax-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(0.6, 3, 0.9, 2.2, xlabel="a", ylabel="", xticks=[1, 2, 3], yticks=[1, 1.5, 2],
           origin=(0.6, 0.9), over=0.12)
    a.function(eq, 0.66, 3, n=200, color="series1", width=0.9)
    a.segment((0.6, MU1), (3, MU1), color="muted", width=0.6, dash="dashed")
    a.point((AQ, eq(AQ)), color="series1", r=1.4)
    a.label((AQ, eq(AQ)), "\\tfrac34 \\cdot 3^{1/3}", pos="above", size="scriptsize", color="series1", gap=3)
    a.label((3, MU1), "1.0604", pos="below left", size="scriptsize", color="muted")
    b.axes(0, 0.6, -0.3, 0.05, xlabel="a", ylabel="", xticks=[0.2, 0.4, 0.6], yticks=[-0.2, -0.1, 0],
           origin=(0, -0.3), over=0.03)
    b.function(eh, 0, 0.6, n=300, color="series1", width=0.9)
    b.segment((0, -0.25), (0.6, -0.25), color="muted", width=0.6, dash="dashed")
    b.point((AH, eh(AH)), color="series1", r=1.4)
    b.label((AH, eh(AH)), "-\\tfrac{2}{3\\pi}", pos="above right", size="scriptsize", color="series1", gap=2)
    b.label((0.6, -0.25), "-\\tfrac14", pos="above left", size="scriptsize", color="muted")
    a.caption = r"$-\frac{d^2}{dx^2} + x^4$"
    b.caption = r"$-\Delta - 1/|x|$"
