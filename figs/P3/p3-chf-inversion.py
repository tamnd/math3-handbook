"""P3, Chapter 6, fig:chf-inversion. The density of a sum of two uniform variables recovered from its characteristic
function.

The sum of two independent uniform variables on [0, 1] has the triangle density on [0, 2] with the top 1 at x = 1,
and the characteristic function ((exp(it) - 1) / (it))^2. The panel draws the truncated inversion integral
(1 / 2 pi) int_{-T}^{T} exp(-itx) phi(t) dt, computed by the trapezoid rule with 40 T steps, for T = 2, 5 and 20,
against the exact triangle. The program checks that the largest gap on [-0.5, 2.5] falls as T grows, and that it is
below 0.04 at T = 20.
"""

import numpy as np

from mhb.figlib import FULL, figure

XS = np.linspace(-0.5, 2.5, 241)
EXACT = np.maximum(0.0, 1 - np.abs(XS - 1))


def phi(t):
    t = np.where(t == 0, 1e-12, t)
    return ((np.exp(1j * t) - 1) / (1j * t)) ** 2


def invert(T):
    ts = np.linspace(-T, T, int(40 * T) + 1)
    w = np.full(ts.size, ts[1] - ts[0])
    w[0] = w[-1] = w[0] / 2
    vals = np.exp(-1j * np.outer(XS, ts)) * phi(ts)
    return (vals @ w).real / (2 * np.pi)


TS = (2, 5, 20)
CURVES = {T: invert(T) for T in TS}
ERR = [float(np.max(np.abs(CURVES[T] - EXACT))) for T in TS]
assert ERR[0] > ERR[1] > ERR[2] and ERR[2] < 0.04

ALT = ("One panel over x from -0.5 to 2.5. A dashed triangle rises from 0 at x = 0 to 1 at x = 1 and falls to 0 at "
       "x = 2. Three smooth curves approach it: the widest bump for T = 2, a closer one for T = 5, and a curve for "
       "T = 20 that follows the triangle except for small waves near its corners.")


@figure("p3-chf-inversion", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def inversion(c):
    c.axes(-0.5, 2.5, -0.1, 1.05, xlabel="x", ylabel="", xticks=[0, 1, 2], yticks=[0.5, 1], origin=(0, 0),
           over=0.15)
    c.path([(-0.5, 0), (0, 0), (1, 1), (2, 0), (2.5, 0)], color="ink", width=0.6, dash="dashed")
    for T, col in zip(TS, ("series1", "series2", "series3")):
        c.curve([(float(x), float(y)) for x, y in zip(XS, CURVES[T])], color=col, width=0.8)
    c.label((1.55, 0.83), r"T = 2", pos="right", size="footnotesize", color="series1")
    c.label((1.55, 0.7), r"T = 5", pos="right", size="footnotesize", color="series2")
    c.label((1.55, 0.57), r"T = 20", pos="right", size="footnotesize", color="series3")
