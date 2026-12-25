"""C8, Chapter 11, fig:kam-duffing. x'' + x + eps x^3 = 0.

1/nu is the mean of (1 + (d/2)(1 + sin^2 u))^(-1/2) over u, with d = eps A^2 (midpoint rule). The program asserts the
values of the table of the text and the bounds 1 + 3d/8 - 57d^2/256 <= nu <= 1 + 3d/8. (b) eps = 0.1, A = 3, by the
Runge-Kutta method.
"""

import math

import numpy as np
from kamkit import runge

from mhb.figlib import FULL, figure, style

u = (np.arange(400) + 0.5) / 400 * 2 * math.pi


def nu(d):
    return 1 / float(np.mean((1 + d / 2 * (1 + np.sin(u) ** 2)) ** -0.5))


for d, v in ((0.01, 1.003742), (0.1, 1.036717), (0.4, 1.138908), (0.9, 1.289811), (1.0, 1.317776)):
    assert abs(nu(d) - v) < 1e-6
D = np.linspace(0, 1, 81)
for d in D[1:]:
    assert 1 + 3 * d / 8 - 57 * d * d / 256 <= nu(d) <= 1 + 3 * d / 8
END, A = 15.0, 3.0
X = runge(lambda t, y: (y[1], -y[0] - 0.1 * y[0] ** 3), (A, 0.0), 0.0, 0.005, 3000)[:, 0]
T = np.linspace(0, END, 3001)
NU = 1 + 3 * 0.9 / 8

ALT = ("Two panels. Left: the frequency over epsilon A squared from 0 to 1. An accent curve rises from 1 and bends slightly "
       "below a dashed straight line; a light curve lies below both. Right: over the time from 0 to 15 an accent wave "
       "and a dashed wave stay close and drift apart slowly, and a light slower wave falls behind.")


@figure("c8-kam-duffing", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def duffing(a, b):
    a.axes(0, 1.04, 1, 1.4, xlabel=r"\varepsilon A^2", ylabel=r"\nu", xticks=(0.5, 1), xticklabels=("0.5", "1"),
           yticks=(1, 1.2, 1.4), yticklabels=("1", "1.2", "1.4"), origin=(0, 1), zero="0")
    a.path([(d, 1 + 3 * d / 8 - 57 * d * d / 256) for d in D], color="light", width=style.CURVE)
    a.path([(0, 1), (1, 1.375)], color="ink", width=style.CURVE, dash="dashed")
    a.path([(d, nu(d)) for d in D], color="accent", width=style.CURVE)
    b.axes(0, 15.6, -3.3, 3.5, xlabel="t", ylabel="x", xticks=(5, 10, 15), yticks=(-3, 0, 3), yticklabels=("-3", "0", "3"),
           origin=(0, -3.3), zero="0")
    b.path(list(zip(T, A * np.cos(T)))[::15], color="light", width=style.CURVE)
    b.path(list(zip(T, X))[::15], color="accent", width=style.CURVE)
    b.path(list(zip(T, A * np.cos(NU * T)))[::15], color="ink", width=style.CTRL, dash="dashed")
