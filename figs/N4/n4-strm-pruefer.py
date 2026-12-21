"""N4, Chapter 8, fig:strm-pruefer. The Pruefer angle theta(1, lambda) of the string -y'' = lambda w y with the
density w(t) = 1/(1+t)^2 and y(0) = 0, against lambda (prop:strm-pruefer-monotone, thm:strm-oscillation).

The angle solves theta' = cos^2 theta + lambda w sin^2 theta with theta(0) = 0. The program checks that theta(1, lambda)
increases with lambda, that it tends to 0 for very negative lambda, and that it crosses the levels k pi exactly at the
eigenvalues 1/4 + (k pi / ln 2)^2.
"""

import math

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style

L2 = math.log(2.0)
EIG = [0.25 + (k * math.pi / L2) ** 2 for k in range(1, 5)]


def theta1(lam, n=1500):
    f = lambda t, x: np.array([math.cos(x[0]) ** 2 + lam / (1 + t) ** 2 * math.sin(x[0]) ** 2])  # noqa: E731
    return float(rk4(f, [0.0], 0.0, 1.0, n)[1][-1][0])


LS = np.linspace(-40.0, 380.0, 211)
TH = [theta1(lam) for lam in LS]
assert all(b > a for a, b in zip(TH, TH[1:]))
assert 0 < theta1(-2000.0, 6000) < 0.05
for k, lam in enumerate(EIG, 1):
    assert abs(theta1(lam, 6000) - k * math.pi) < 1e-6

ALT = ("A rising curve of the angle theta at t = 1 against lambda from minus 40 to 380. It starts just above 0 and "
       "increases. Dashed horizontal lines at pi, 2 pi, 3 pi and 4 pi meet the curve at lambda about 20.8, 82.4, "
       "185.1 and 328.9, the first four eigenvalues, marked by dots.")
H_IN = 2.2


@figure("n4-strm-pruefer", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def pruefer(c):
    c.view(-70, 410, -1.3, 15.0)
    c.axes(-50, 395, 0, 14.4, xlabel=r"\lambda", ylabel=r"\theta(1, \lambda)", xticks=[100, 200, 300],
           yticks=[math.pi, 2 * math.pi, 3 * math.pi, 4 * math.pi],
           yticklabels=[r"\pi", r"2\pi", r"3\pi", r"4\pi"], origin=(0, 0), over=0.3, halo=True)
    for k in range(1, 5):
        c.path([(0.0, k * math.pi), (390.0, k * math.pi)], color="muted", width=style.CTRL, dash="dashed")
    c.path(list(zip(LS.tolist(), TH)), color="series1", width=style.CURVE)
    for k, lam in enumerate(EIG, 1):
        c.point((lam, k * math.pi), color="series1")
        c.label((lam, k * math.pi), rf"\lambda_{k}", pos="below right", size="footnotesize")
