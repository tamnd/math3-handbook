"""N24, Chapter 3, fig:hske-jentzsch. The iteration for the positive kernel e^(xy) on [0, 1]^2 from two functions.

The starts are 1 and e^(-4x). One step gives (e^x - 1)/x and (1 - e^(x - 4))/(4 - x). The positive eigenfunction u comes
from 40 steps with a Gauss rule of 30 nodes. All functions are divided by their maximum. The program checks the
eigenvalue 1.3530302 and u(0)/u(1) = .728600/1.312924.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

_y, _w = np.polynomial.legendre.leggauss(30)
_y, _w = (_y + 1) / 2, _w / 2
_k = np.exp(np.outer(_y, _y)) * _w
_u = np.ones(30)
for _ in range(40):
    _u = _k @ _u
    RHO = _u[-1]
    _u = _u / RHO
assert abs((_k @ _u)[3] / _u[3] - 1.3530302) < 1e-6
X = np.linspace(0, 1, 81)
U = np.exp(np.outer(X, _y)) @ (_w * _u)
U = U / U[-1]
assert abs(U[0] - 0.728600 / 1.312924) < 1e-5


def one(x):
    return 1 / (math.e - 1) if x == 0 else math.expm1(x) / x / (math.e - 1)


def two(x):
    return (1 - math.exp(x - 4)) / (4 - x) / ((1 - math.exp(-3)) / 3)


assert abs(sum(_w * np.exp(0.5 * _y - 4 * _y)) / ((1 - math.exp(-3)) / 3) - two(0.5)) < 1e-9
assert max(abs(one(x) - v) for x, v in zip(X, U)) < 0.03 and 0.2 < two(0) - U[0] < 0.23

ALT = ("Five curves on the interval from 0 to 1, each with the maximum 1. The first start is a horizontal line at 1. The "
       "second start falls from 1 to almost 0. The positive eigenfunction u is a thick curve that rises from 0.56 at 0 to "
       "1 at 1. The dashed curve after one step from the constant start is very close to u. The dashed curve after one "
       "step from the falling start rises from 0.77 to 1.")


@figure("n24-hske-jentzsch", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def jentzsch(c):
    c.axes(0, 1.0, 0, 1.05, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.07)
    c.segment((0, 1), (1, 1), color="series1", width=1.0)
    c.function(lambda x: math.exp(-4 * x), 0, 1, n=120, color="series2", width=1.0)
    c.curve(list(zip(X, U)), color="ink", width=1.8)
    c.function(one, 0, 1, n=120, color="series1", width=1.1, dash="dashed")
    c.function(two, 0, 1, n=120, color="series2", width=1.1, dash="dashed")
    c.label((0.45, U[36]), "u", pos="below right", size="footnotesize", gap=4)
    c.label((0.35, 1), "1", pos="above", size="footnotesize", color="series1", gap=2)
    c.label((0.45, math.exp(-1.8)), "e^{-4x}", pos="above right", size="footnotesize", color="series2", gap=3)
    c.label((0.2, two(0.2)), "K e^{-4x}", pos="above", size="footnotesize", color="series2", gap=3)
