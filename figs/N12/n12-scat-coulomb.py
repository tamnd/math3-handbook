"""N12, Chapter 12, fig:scat-coulomb. The phase along a classical path, for the Coulomb and the Yukawa potential.

The classical motion of the symbol p^2 + V(x) on a line is x' = 2p, p' = -V'(x), and the phase is the integral of
V(x(s)) from 0 to t. From x = 1, p = 1 it is integrated by the classical Runge-Kutta method, first in t on [0, 0.01]
with 1000 steps and then in u = ln t up to t = 10^4 with 60000 steps. The curves show the phase against log10 t for
V = 1/x (solid) and V = exp(-x)/x (dashed). The program checks that the energy p^2 + V(x) is kept to 1e-9, that the
Coulomb phase grows between t = 10^3 and 10^4 by ln(10)/(2 p_inf) with p_inf = sqrt 2 to 1 percent, and that the
Yukawa phase changes by less than 1e-6 there.
"""

import numpy as np

from mhb.figlib import FULL, figure


def field(v, dv):
    def f(y):
        x, p, _ = y
        return np.array([2 * p, -dv(x), v(x)])
    return f


def run(v, dv):
    f = field(v, dv)
    y = np.array([1.0, 1.0, 0.0])
    h = 0.01 / 1000
    for _ in range(1000):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    u0, u1, n = np.log(0.01), np.log(1e4), 60000
    h = (u1 - u0) / n

    def g(u, y):
        return np.exp(u) * f(y)

    out = [(-2.0, float(y[2]))]
    energy = [float(y[1] ** 2 + v(y[0]))]
    for i in range(n):
        u = u0 + i * h
        k1 = g(u, y)
        k2 = g(u + h / 2, y + h / 2 * k1)
        k3 = g(u + h / 2, y + h / 2 * k2)
        k4 = g(u + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if (i + 1) % 100 == 0:
            out.append((float((u + h) / np.log(10)), float(y[2])))
            energy.append(float(y[1] ** 2 + v(y[0])))
    return out, energy


COUL, EC = run(lambda x: 1 / x, lambda x: -1 / x ** 2)
YUK, EY = run(lambda x: np.exp(-x) / x, lambda x: -np.exp(-x) * (1 / x + 1 / x ** 2))
assert max(abs(e - 2) for e in EC) < 1e-9, max(abs(e - 2) for e in EC)
assert max(abs(e - 1 - np.exp(-1)) for e in EY) < 1e-9
assert abs(COUL[-1][0] - 4) < 1e-9 and abs(COUL[-101][0] - 3) < 1e-9
GROW = COUL[-1][1] - COUL[-101][1]
assert abs(GROW / (np.log(10) / (2 * np.sqrt(2))) - 1) < 0.01, GROW
assert abs(YUK[-1][1] - YUK[-101][1]) < 1e-6
TOP = max(p[1] for p in COUL)

ALT = ("Against log10 t from -2 to 4, two curves of the phase, both starting at 0. The solid curve, labelled "
       "V = 1/x, rises and becomes a straight line that reaches about %.1f at t = 10^4. The dashed curve, "
       "labelled V = e^(-x)/x, rises to about %.2f by t = 1 and stays flat." % (TOP, YUK[-1][1]))


@figure("n12-scat-coulomb", size=(FULL, 2.3), aspect="auto", alt=ALT)
def coulomb(a):
    a.axes(-2, 4, 0, float(np.ceil(TOP)) + 0.3, xlabel="\\log_{10} t", ylabel="\\Phi", xticks=[-1, 0, 1, 2, 3, 4],
           yticks=list(range(1, int(np.ceil(TOP)) + 1)), origin=(-2, 0), zero="", over=0.15)
    a.curve(COUL, color="series1")
    a.curve(YUK, color="series2", dash="dashed")
    a.label(COUL[-1], "V = 1/x", pos="above left", size="scriptsize", color="series1")
    a.label(YUK[-1], "V = e^{-x}/x", pos="above left", size="scriptsize", color="series2")
