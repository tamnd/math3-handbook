"""N4, Chapter 7, fig:bvp-fd-error. The error of the finite difference method against the step h.

The problem is -y'' + (1 + t) y = g on [0, 1] with the exact solution y = sin(pi t) + t, solved with h = 1/4, ...,
1/1024 by alg:bvp-tridiagonal. The program checks that the largest error at the grid points stays below the bound
h^2 pi^4 / 96 of thm:bvp-finite-difference and that the slope of the error in the log-log plot is 2 to 0.02 for the
small steps.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style


def thomas(l, d, u, r):
    n = len(d)
    c, x = np.zeros(n), np.zeros(n)
    m = d[0]
    x[0] = r[0] / m
    for i in range(1, n):
        c[i - 1] = u[i - 1] / m
        m = d[i] - l[i] * c[i - 1]
        x[i] = (r[i] - l[i] * x[i - 1]) / m
    for i in range(n - 2, -1, -1):
        x[i] -= c[i] * x[i + 1]
    return x


def exact(t):
    return np.sin(math.pi * t) + t


def error(n):
    h = 1.0 / n
    ts = np.linspace(0.0, 1.0, n + 1)
    t = ts[1:-1]
    q = 1 + t
    g = math.pi ** 2 * np.sin(math.pi * t) + q * exact(t)
    r = h * h * g
    r[-1] += 1.0
    y = thomas(-np.ones(n - 1), 2 + h * h * q, -np.ones(n - 1), r)
    return float(np.max(np.abs(y - exact(t))))


NS = [4, 8, 16, 32, 64, 128, 256, 512, 1024]
HS = [1.0 / n for n in NS]
ES = [error(n) for n in NS]
for h, e in zip(HS, ES):
    assert e <= h * h * math.pi ** 4 / 96, (h, e)
for k in range(3, len(NS)):
    slope = math.log(ES[k - 1] / ES[k]) / math.log(2)
    assert abs(slope - 2) < 0.02, (NS[k], slope)

ALT = ("A log-log plot of the error against the step h from 1/4 down to 1/1024. The dots lie on a straight line of "
       "slope 2, just below a dashed line that shows the bound h squared times pi to the fourth over 96.")
H_IN = 2.2


@figure("n4-bvp-fd-error", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def fderror(c):
    lx = [math.log10(h) for h in HS]
    ly = [math.log10(e) for e in ES]
    c.view(-3.6, 0.0, -7.9, -0.1)
    c.axes(-3.25, -0.4, -7.5, -0.5, xlabel=r"\log_{10} h", ylabel=r"\log_{10} e", xticks=[-3, -2, -1],
           yticks=[-7, -5, -3, -1], origin=(-3.25, -7.5), zero="", over=0.2)
    bx = [-3.1, -0.5]
    c.path([(x, math.log10(10 ** (2 * x) * math.pi ** 4 / 96)) for x in bx], color="muted", width=style.CTRL,
           dash="dashed")
    c.path(list(zip(lx, ly)), color="series1", width=style.VECTOR)
    for p in zip(lx, ly):
        c.point(p, color="series1")
    c.label((-1.3, math.log10(10 ** (-2.6) * math.pi ** 4 / 96)), "h^2 \\pi^4 / 96", pos="above left", color="muted",
            size="footnotesize")
