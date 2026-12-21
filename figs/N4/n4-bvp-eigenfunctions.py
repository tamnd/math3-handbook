"""N4, Chapter 7, fig:bvp-eigenfunctions. The eigenfunctions sin(n pi t), n = 1 to 4, of -y'' = lambda y on [0, 1]
with y(0) = y(1) = 0 (prop:bvp-dirichlet-eigen).

The program checks that each function solves the equation with lambda = (n pi)^2 by second differences, that it has
n - 1 zeros inside (0, 1), and that the four functions are orthogonal with the norm 1/2 by the trapezoidal rule.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

TS = np.linspace(0.0, 1.0, 401)
for n in range(1, 5):
    lam = (n * math.pi) ** 2
    for t in TS[1:-1:7]:
        e = 1e-4
        d2 = (math.sin(n * math.pi * (t + e)) - 2 * math.sin(n * math.pi * t) + math.sin(n * math.pi * (t - e))) / e ** 2
        assert abs(-d2 - lam * math.sin(n * math.pi * t)) < 1e-3 * lam
    v = np.sin(n * math.pi * TS[1:-1])
    assert int(np.sum(v[1:] * v[:-1] < 0)) == n - 1
S = np.linspace(0.0, 1.0, 20001)
for m in range(1, 5):
    for n in range(1, 5):
        ip = float(np.trapezoid(np.sin(m * math.pi * S) * np.sin(n * math.pi * S), S))
        assert abs(ip - (0.5 if m == n else 0.0)) < 1e-9

ALT = ("Four sine curves on the interval from 0 to 1, all zero at both ends: one hump for n = 1, two for n = 2, three "
       "for n = 3 and four for n = 4, so the n-th curve has n - 1 zeros inside the interval.")
H_IN = 2.0
COL = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]
LAB = [(0.5, 1.0, "above"), (0.25, 1.0, "above"), (0.833, 1.0, "above"), (0.375, -1.0, "below")]


@figure("n4-bvp-eigenfunctions", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def eigenfunctions(c):
    c.view(-0.08, 1.12, -1.35, 1.4)
    c.axes(0, 1.06, -1.2, 1.25, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-1, 1], over=0.06, halo=True)
    for n in range(1, 5):
        c.path([(float(t), math.sin(n * math.pi * t)) for t in TS], color=COL[n - 1],
               width=style.CURVE if n == 1 else style.VECTOR, dash=DASH[n - 1])
        x, y, pos = LAB[n - 1]
        c.label((x, y), f"n = {n}", pos=pos, color=COL[n - 1], size="footnotesize")
