"""C1, Chapter 5, fig:tgi-convergence. The error of the trigonometric interpolant against N.

For f(x) = 1/(2 - cos x), analytic in the strip |Im x| < a with a = log(2 + sqrt 3) = 1.317, and for |sin x|, which
has kinks at 0 and pi, the program computes the largest error of the interpolant on N points (N = 4, 6, ..., 64)
on a fine grid. It checks that the error for 1/(2 - cos x) lies within a factor 4 of the predicted (2 - sqrt 3)^{N/2}
= e^{-aN/2} down to 1e-14, and that N times the error for |sin x| stays between 0.3 and 1.5.
"""

import math

import numpy as np

from _c1 import logaxes
from _tgi import interp
from mhb.figlib import FULL, figure, style

X = np.linspace(0, 2 * math.pi, 4001)
NS = list(range(4, 65, 2))
RHO = 2 - math.sqrt(3)


def err(f, n):
    xs = 2 * math.pi * np.arange(n) / n
    return float(np.abs(interp(f(xs), X) - f(X)).max())


POLE = {n: err(lambda x: 1 / (2 - np.cos(x)), n) for n in NS}
KINK = {n: err(lambda x: np.abs(np.sin(x)), n) for n in NS}
for n in NS:
    if RHO ** (n / 2) > 1e-14:
        assert 0.25 < POLE[n] / RHO ** (n / 2) < 4, (n, POLE[n] / RHO ** (n / 2))
    assert 0.3 < n * KINK[n] < 1.5, (n, n * KINK[n])

ALT = ("A plot of the largest error against N from 0 to 64 on a scale of powers of ten from 10^-16 to 1. The accent "
       "dots for 1/(2 - cos x) fall along a straight line, following the dashed line (2 - sqrt 3)^{N/2}, to the "
       "rounding level near 10^-15 at N = 52 and stay there. The black dots for |sin x| fall slowly, like 1/N, from "
       "about 0.25 to about 0.02.")


@figure("c1-tgi-convergence", size=(FULL, 2.2), aspect="auto", alt=ALT)
def convergence(c):
    logaxes(c, 0, 64, -16, 0, xlabel="N", xticks=[0, 16, 32, 48, 64], yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=["0", "16", "32", "48", "64"], over=1)
    c.segment((4, 2 * math.log10(RHO)), (60, 30 * math.log10(RHO)), color="muted", width=style.CONSTR, dash="dashed")
    for n in NS:
        c.point((n, math.log10(POLE[n])), r=1.5, color="accent")
        c.point((n, math.log10(KINK[n])), r=1.5)
    c.label((30, math.log10(RHO ** 15)), r"1/(2 - \cos x)", pos="below left", size="footnotesize", color="accent",
            gap=5)
    c.label((48, math.log10(KINK[48])), r"\lvert \sin x \rvert", pos="above", size="footnotesize", gap=4)
