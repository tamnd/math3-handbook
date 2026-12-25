"""C8, Chapter 11, fig:kam-kapitza. The pendulum with a shaken pivot and its average, g/l = l = 1.

(a) V = cos psi + (a^2/4) sin^2 psi for a = 1 and a = 2. (b) phi for a = 2, Omega = 20 (d = 0.1), phi(0) = 0.5 at rest,
and psi'' = -V'(psi), both by the Runge-Kutta method. The program asserts the maxima at 60 degrees with V = 1.25 and the
largest difference 0.124 for 0 <= t <= 10 as in the table.
"""

import math

import numpy as np
from kamkit import runge

from mhb.figlib import FULL, figure, style

OM, D = 20.0, 0.1


def V(a, s):
    return np.cos(s) + a * a / 4 * np.sin(s) ** 2


s = np.linspace(-math.pi, math.pi, 200001)
assert abs(abs(s[np.argmax(V(2, s))]) - math.pi / 3) < 1e-4 and abs(V(2, s).max() - 1.25) < 1e-9
n, end = 20000, 10.0
h = end / n
F = runge(lambda t, y: (y[1], (1 - D * OM * OM * math.cos(OM * t)) * math.sin(y[0])), (0.5, 0.0), 0.0, h, n)[:, 0]
G = runge(lambda t, y: (y[1], math.sin(y[0]) - 2 * math.sin(y[0]) * math.cos(y[0])), (0.5, 0.0), 0.0, h, n)[:, 0]
assert abs(np.abs(F - G).max() - 0.124) < 0.001
T = np.linspace(0, end, n + 1)
S = np.linspace(-math.pi, math.pi, 241)

ALT = ("Two panels. Left: two curves over the angle from -pi to pi. The light one has one hump at 0. The other one has two "
       "humps at plus and minus pi/3 and a shallow dip between them at 0. Right: over the time from 0 to 10 a dashed "
       "smooth oscillation between -0.5 and 0.5 and an accent curve with fast ripples around it.")


@figure("c8-kam-kapitza", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def kapitza(a, b):
    a.axes(-math.pi, math.pi + 0.2, -1.15, 1.5, xlabel=r"\psi", ylabel="V", xticks=(-math.pi / 3, 0, math.pi / 3, math.pi),
           xticklabels=(r"-\frac{\pi}{3}", "0", r"\frac{\pi}{3}", r"\pi"), yticks=(-1, 0, 1), yticklabels=("-1", "0", "1"),
           origin=(-math.pi, -1.15))
    a.path(list(zip(S, V(1, S))), color="light", width=style.CURVE)
    a.path(list(zip(S, V(2, S))), color="accent", width=style.CURVE)
    b.axes(0, 10.4, -0.6, 0.62, xlabel="t", ylabel=r"\phi", xticks=(5, 10), yticks=(-0.5, 0, 0.5),
           yticklabels=("-0.5", "0", "0.5"), origin=(0, -0.6))
    b.path(list(zip(T, F))[::20], color="accent", width=0.8 * style.CURVE)
    b.path(list(zip(T, G))[::100], color="ink", width=style.CURVE, dash="dashed")
