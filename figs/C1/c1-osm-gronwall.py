"""C1, Chapter 10, fig:osm-gronwall. Euler's method with h = 0.01 for y' = y cos t, y(0) = 1, whose solution is
exp(sin t), on 0 <= t <= 10. The Lipschitz constant is L = 1, and |y''| <= K = e. The program plots the error
|y(t_n) - y_n| and the bound (K h / 2L)(e^(L t_n) - 1) of the convergence theorem. It checks that the bound holds at
every step, that the error stays below 0.05, and that the bound passes 100 at t = 10."""

import math

import numpy as np

from _c1 import logaxes
from _osm import euler, fcos, solve
from mhb.figlib import WIDE, figure

H, N, L = 0.01, 1000, 1.0
TS = np.arange(N + 1) * H
YS = solve(euler, fcos, 0, [1.0], H, N)[:, 0]
ERR = np.abs(YS - np.exp(np.sin(TS)))
TT = np.linspace(0, 2 * math.pi, 100001)
K = float(np.max(np.abs((np.cos(TT) ** 2 - np.sin(TT)) * np.exp(np.sin(TT)))))
assert abs(K - math.e) < 1e-9, K
BOUND = K * H / (2 * L) * (np.exp(L * TS) - 1)
assert np.all(ERR <= BOUND + 1e-15) and ERR.max() < 0.05 and BOUND[-1] > 100, (ERR.max(), BOUND[-1])

ALT = ("A plot against t from 0 to 10, with a scale of powers of ten from 10^-4 to 10^3. The black curve is the error "
       "of Euler's method: it rises to 4 x 10^-3, falls to zero twice where the error changes sign, near t = 1.3 and "
       "t = 3.5, and then stays below 5 x 10^-2, with its largest value 4 x 10^-2 near t = 7.5. The dashed accent "
       "curve is the bound of the convergence theorem; it grows like e^t, a straight line on this scale, to 300 at "
       "t = 10.")


@figure("c1-osm-gronwall", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 10, -4, 3, xlabel="t", xticks=[0, 2, 4, 6, 8, 10], yticks=[-4, -2, 0, 2], xlog=False,
            xticklabels=["0", "2", "4", "6", "8", "10"], over=0.25)
    c.polyline([(t, math.log10(e)) for t, e in zip(TS[1:], ERR[1:]) if e > 1e-4], color="ink", width=1.0)
    c.polyline([(t, math.log10(b)) for t, b in zip(TS[1:], BOUND[1:]) if b > 1e-4], color="accent", width=1.0,
               dash="dashed")
    c.label((8, math.log10(BOUND[800])), "\\tfrac{Kh}{2L}(e^{Lt} - 1)", pos="above left", color="accent",
            size="footnotesize", gap=3)
    c.label((7, math.log10(ERR[700])), "\\lvert y(t_n) - y_n \\rvert", pos="below", size="footnotesize", gap=6)
