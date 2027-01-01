"""C13, Chapter 8, fig:drmc-drift. The ratio PV(x)/V(x) for random walk Metropolis on N(0, 1) with the uniform step
on [-1, 1] and V(x) = e^{|x|/2}, for x from 0 to 6, by Simpson's rule with 4000 intervals in the step, as in
RWMDriftRatio of examples/C13/drift. The dashed line is r(1/2) = 1 - (1/2) int_0^1 (1 - e^{-z/2})^2 dz = 0.970878,
the bound of thm:drmc-rwm-geometric for x >= 2 with a = x_0 = 1; the dotted line is the limit 1/2 + (1 - e^{-1/2}) =
0.893469. Checked: r(1/2) agrees with the closed form; the ratio is below r(1/2) on [2, 6], above 1 at 0,
decreasing on [1, 6], and within 0.01 of the limit at 6."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

S = 0.5


def simpson(g, a, b, m):
    z = np.linspace(a, b, m + 1)
    w = np.ones(m + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return (b - a) / (3 * m) * np.dot(w, g(z))


def ratio(x):
    def g(z):
        y = x + z
        a = np.minimum(1.0, np.exp((x * x - y * y) / 2))
        return (np.exp(S * (np.abs(y) - abs(x))) - 1) * a / 2
    return 1 + simpson(g, -1.0, 1.0, 4000)


R12 = 1 - 0.5 * simpson(lambda z: (1 - np.exp(-z / 2)) ** 2, 0.0, 1.0, 2000)
LIM = 0.5 + (1 - math.exp(-S)) / (2 * S)
closed = 1 - 0.5 * (1 - 4 * (1 - math.exp(-0.5)) + (1 - math.exp(-1)))
assert abs(R12 - closed) < 1e-9 and abs(R12 - 0.970878) < 5e-7 and abs(LIM - 0.893469) < 5e-7
XS = np.linspace(0, 6, 301)
YS = np.array([ratio(x) for x in XS])
assert np.all(YS[XS >= 2] < R12) and YS[0] > 1 and abs(YS[-1] - LIM) < 0.01
assert np.all(np.diff(YS[XS >= 1]) < 0)

ALT = (f"A curve of the ratio against x from 0 to 6. It starts at {YS[0]:.3f}, above 1, at x = 0, falls below 1 near "
       f"x = {XS[np.argmax(YS < 1)]:.1f}, and decreases toward the dotted line at 0.8935. A dashed horizontal line at "
       f"0.9709 starts at x = 2; the curve stays below it.")


LO, HI = 0.85, math.ceil(YS.max() * 20) / 20
SC = 4.5 / (HI - LO)
YT = [v / 20 for v in range(18, int(round(HI * 20)) + 1, 2)]


def t(v):
    return (v - LO) * SC


@figure("c13-drmc-drift", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, 6, 0, t(HI), xlabel="x", ylabel=r"PV/V", xticks=[0, 1, 2, 3, 4, 5, 6],
            yticks=[t(v) for v in YT], yticklabels=[f"{v:.1f}" for v in YT], over=0.25, zero="")
    cv.segment((0, t(1)), (6, t(1)), color="light", width=style.GRID)
    cv.segment((2, t(R12)), (6, t(R12)), color="muted", width=style.CTRL, dash="dashed")
    cv.segment((0, t(LIM)), (6, t(LIM)), color="muted", width=style.CTRL, dash="dotted")
    cv.curve(np.c_[XS, t(YS)], color="accent")
