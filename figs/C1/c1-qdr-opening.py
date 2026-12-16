"""C1, Chapter 6, fig:qdr-opening. The error of three derivative formulas for e^x at x = 1 against the step h.

The forward difference (f(1 + h) - f(1))/h, the central difference (f(1 + h) - f(1 - h))/(2h) and the complex step
Im f(1 + ih)/h, for h = 10^0, 10^-0.5, ..., 10^-16, in IEEE double, as the Go functions of examples/C1/quad. The
program checks the two V shapes: the forward error is smallest near h = 1e-8 (about 1e-8) and the central error near
h = 1e-5 (about 1e-10), and both grow again for smaller h. The complex step error falls like h^2 and stays at the
level of u from h = 1e-8 on, where it is often exactly 0; those zeros are drawn on the bottom line 10^-16.
"""

import cmath
import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

E = math.e
KS = [k / 2 for k in range(0, 33)]


def errs(k):
    h = 10.0 ** -k
    fw = abs((math.exp(1 + h) - math.exp(1)) / h - E)
    ce = abs((math.exp(1 + h) - math.exp(1 - h)) / (2 * h) - E)
    cs = abs(cmath.exp(complex(1, h)).imag / h - E)
    return fw, ce, cs


ERR = {k: errs(k) for k in KS}
FW = min(KS, key=lambda k: ERR[k][0])
CE = min(KS, key=lambda k: ERR[k][1])
assert 7.5 <= FW <= 8.5 and ERR[FW][0] < 3e-8, (FW, ERR[FW][0])
assert 4.5 <= CE <= 6 and ERR[CE][1] < 1e-9, (CE, ERR[CE][1])
assert ERR[12][0] > 1e-5 and ERR[12][1] > 1e-5
assert all(ERR[k][2] < 1e-15 for k in KS if k >= 8)
assert abs(ERR[2][2] - E * 1e-4 / 6) < 1e-6


def y(v):
    return max(math.log10(v), -16) if v > 0 else -16


ALT = ("A plot of the error against the step h, both on scales of powers of ten, h from 10^-16 on the left to 1 on "
       "the right. The forward difference (black) and the central difference (dashed) form V shapes: going left from "
       "h = 1 their errors fall along straight lines, reach a bottom near h = 10^-8 and h = 10^-5, and rise again "
       "to about 1 at h = 10^-16. The complex step (accent) falls with the central difference down to 10^-16 and "
       "stays there for all smaller h.")


@figure("c1-qdr-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(c):
    logaxes(c, -16, 0, -16, 1, xlabel="h", xticks=[-16, -12, -8, -4, 0], yticks=[-16, -12, -8, -4, 0], over=0.6)
    for i, (col, dash) in enumerate((("ink", "solid"), ("ink", "dashed"), ("accent", "solid"))):
        pts = [(-k, y(ERR[k][i])) for k in KS]
        c.polyline(pts, color=col, width=style.CURVE if i == 2 else style.VECTOR, dash=dash)
        for p in pts:
            c.point(p, r=1.2, color=col, hollow=(i == 1))
    c.label((-3, y(ERR[3][0])), r"\text{forward}", pos="above left", size="footnotesize", gap=3)
    c.label((-6.5, y(ERR[6.5][1])), r"\text{central}", pos="below", size="footnotesize", gap=4)
    c.label((-11, -16), r"\text{complex step}", pos="above", size="footnotesize", color="accent", gap=3)
