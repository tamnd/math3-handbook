"""C13, Chapter 6, fig:gssc-kernel. The densities p(x, y) of P(x, .) = N(0.9 x, 0.19) of the AR(1) chain for
x = -1, 0, 1, and the common lower bound g(y) = min over |x| <= 1 of p(x, y) = phi_s(|y| + 0.9), shaded. Its mass is
eps = 2 Phi(-0.9/s) with s = sqrt(0.19). Checked: g <= p(x, .) on a grid for 41 values of x in [-1, 1], with equality
at y >= 0 for x = -1; the mass of g by the trapezoid rule on [-6, 6] equals eps = 0.03895 to 1e-5; g(0) = 0.1086;
the peak of p(x, .) is 0.9152."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO = 0.9
S = math.sqrt(1 - RHO * RHO)


def p(x, y):
    return np.exp(-(y - RHO * x) ** 2 / (2 * S * S)) / (S * math.sqrt(2 * math.pi))


def g(y):
    return p(0, np.abs(y) + RHO)


EPS = math.erfc(RHO / S / math.sqrt(2))
Y = np.linspace(-6, 6, 24001)
assert all(np.all(g(Y) <= p(x, Y) + 1e-15) for x in np.linspace(-1, 1, 41))
assert np.allclose(g(Y[Y >= 0]), p(-1, Y[Y >= 0]))
assert abs(np.trapezoid(g(Y), Y) - EPS) < 1e-5 and abs(EPS - 0.03895) < 5e-6
assert abs(g(0.0) - 0.1086) < 5e-5 and abs(p(0, 0.0) - 0.9152) < 5e-5

YS = np.linspace(-3, 3, 301)
ALT = ("Three bell curves of height about 0.92 centred at minus 0.9, 0 and 0.9 on an axis from minus 3 to 3. "
       "Below them a low shaded tent with its peak 0.11 at 0 and two tails: it is the smallest of the curves at each "
       "point, and its area is 0.039.")


@figure("c13-gssc-kernel", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-3, 3, 0, 1.0, xlabel="y", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1],
           origin=(-3, 0), over=0.2)
    c.region([(-3, 0)] + [(y, float(g(y))) for y in YS] + [(3, 0)], color="series2", k=0.45)
    for x, col in ((-1, "series1"), (0, "series3"), (1, "series1")):
        c.curve(np.c_[YS, p(x, YS)], color=col, width=style.VECTOR)
    c.label((-0.9, float(p(-1, -0.9))), "x = -1", pos="above", size="footnotesize")
    c.label((0, float(p(0, 0.0))), "x = 0", pos="above", size="footnotesize")
    c.label((0.9, float(p(1, 0.9))), "x = 1", pos="above", size="footnotesize")
    c.label((2.0, 0.2), r"g = \varepsilon \nu", pos="right", size="footnotesize")
    c.segment((0.22, 0.04), (2.0, 0.2), color="muted", width=style.CTRL)
