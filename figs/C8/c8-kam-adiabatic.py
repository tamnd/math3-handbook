"""C8, Chapter 11, fig:kam-adiabatic. The pendulum with the length l = 1 + eps t, eps = 0.01, g = 1, from q = 1 at rest.

q' = p/l^2, p' = -l sin q. The action is the area of the frozen level curve divided by 2 pi (midpoint rule). The program
asserts that the action changes by less than 1 percent for 0 <= t <= 100 while the energy above the lowest point falls
by 28 percent.
"""

import math

import numpy as np
from kamkit import runge

from mhb.figlib import FULL, figure, style

E, H = 0.01, 0.01
L = lambda t: 1 + E * t
Y = runge(lambda t, y: (y[1] / L(t) ** 2, -L(t) * math.sin(y[0])), (1.0, 0.0), 0.0, H, 10000)
T = H * np.arange(10001)
q, p, l = Y[:, 0], Y[:, 1], L(T)
A = p * p / (2 * l * l) + l * (1 - np.cos(q))
u = (np.arange(400) + 0.5) / 400 * 2 * math.pi


def action(e, ln):
    """Area/(2 pi) of p^2/(2 l^2) + l(1 - cos q) = e. With sin(q/2) = k sin u, k^2 = e/(2 l), the area is the integral
    of p dq = 4 l^(3/2) k^2 cos^2 u / sqrt(1 - k^2 sin^2 u) over 0 <= u <= 2 pi."""
    k2 = e / (2 * ln)
    return 4 * ln ** 1.5 * k2 * float(np.mean(np.cos(u) ** 2 / np.sqrt(1 - k2 * np.sin(u) ** 2)))


J = np.array([action(A[i], l[i]) for i in range(0, 10001, 10)])
assert abs(J[0] - 0.4742) < 1e-4
assert np.abs(J / J[0] - 1).max() < 0.01
assert abs(A[0] - 0.4597) < 1e-4 and abs(A[-1] - 0.3329) < 2e-4


def swing(e, ln, n=161):
    """The frozen orbit with the energy e above the lowest point."""
    k = math.sqrt(e / (2 * ln))
    v = np.linspace(0, 2 * math.pi, n)
    return [(2 * math.asin(k * math.sin(x)), 2 * k * ln ** 1.5 * math.cos(x)) for x in v]


up = np.nonzero((q[:-1] < 0) & (q[1:] >= 0))[0]
FIRST, LAST = slice(0, up[0] + 160), slice(up[-1] - 885, up[-1])

ALT = ("Two panels. Left: the plane of q and p with two nearly closed curves around the origin. The dashed one is wide and "
       "low, the accent one is narrower and higher. Right: over epsilon t from 0 to 1 a light curve falls in small "
       "steps from 1 to 0.72, and an accent curve stays close to 1.")


@figure("c8-kam-adiabatic", size=(FULL, 2.6), panels=2, aspect="auto", alt=ALT)
def adiabatic(a, b):
    a.axes(-1.2, 1.1, -1.75, 1.7, xlabel="q", ylabel="p", xticks=(-1, 0, 1), xticklabels=("-1", "0", "1"), yticks=(-1, 0, 1),
           yticklabels=("-1", "0", "1"), origin=(-1.2, -1.75))
    a.path(list(zip(q[FIRST], p[FIRST]))[::6], color="ink", width=style.CURVE, dash="dashed")
    a.path(list(zip(q[LAST], p[LAST]))[::6], color="accent", width=style.CURVE)
    b.axes(0, 1.04, 0.6, 1.02, xlabel=r"\varepsilon t", ylabel="", xticks=(0.5, 1), xticklabels=("0.5", "1"), yticks=(0.6, 0.8, 1),
           yticklabels=("0.6", "0.8", "1"), origin=(0, 0.6), zero="0")
    b.path(list(zip(E * T, A / A[0]))[::20], color="light", width=style.CURVE)
    b.path(list(zip(E * T[::10], J / J[0]))[::4], color="accent", width=style.CURVE)
