"""C1, Chapter 12, fig:stf-l-stability. The size |R(-x)| of the stability function on the negative real axis, for x
from 0.1 to 10^4, against e^{-x}. The trapezoidal rule and the two-stage Gauss method are A-stable but tend to 1 as
x grows: a stiff component is not damped. Implicit Euler and the three-stage Radau IIA method tend to 0, both like a
constant over x: they are L-stable. The program checks the values at x = 10^4: 0.9996 and 0.9988 for the first
two (to 1e-4), 1/(1 + 10^4) for implicit Euler and 3/x to 1 percent for Radau IIA (its R is a quadratic over a cubic
with leading terms z^2/20 and -z^3/60), and that the trapezoidal value vanishes at x = 2."""

import math

import numpy as np

from _c1 import logaxes
from _stf import GAUSS2, IMPLICIT_EULER, RADAU3, TRAPEZOID, stab
from mhb.figlib import WIDE, figure
from mhb.figlib.style import SERIES_DASH

METHODS = [("\\text{trapezoid}", TRAPEZOID), ("\\text{Gauss 2}", GAUSS2), ("\\text{implicit Euler}", IMPLICIT_EULER),
           ("\\text{Radau IIA 3}", RADAU3)]
LX = np.linspace(-1, 4, 1001)
X = 10 ** LX
VALS = [np.abs(stab(t, -X)) for _, t in METHODS]
END = [v[-1] for v in VALS]
assert abs(END[0] - (1 - 2 / 1e4) / (1 + 2 / 1e4)) < 1e-12 and abs(END[0] - 0.9996) < 1e-4
assert abs(END[1] - 0.9988) < 1e-4
assert abs(END[2] - 1 / (1 + 1e4)) < 1e-15
assert abs(END[3] * 1e4 / 3 - 1) < 0.01, END[3]
assert abs(stab(TRAPEZOID, np.array([-2.0]))[0]) < 1e-15

ALT = ("A plot of the size of R(-x) against x from 0.1 to 10^4, both on scales of powers of ten, with the grey "
       "dashed curve e^{-x} that drops out of the plot before x = 20. The trapezoid curve dips to zero at x = 2 and "
       "then climbs back to 1. The Gauss curve dips to about 0.07 near x = 3.5 and climbs back to 1. The implicit "
       "Euler curve falls like a straight line of slope -1 to 10^-4. The Radau IIA curve falls below it at first, "
       "rises above it near x = 10, and then runs parallel to it, ending at 3 x 10^-4.")


@figure("c1-stf-l-stability", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, -1, 4, -6, 0, xlabel="x", ylabel="|R(-x)|", xticks=[-1, 0, 1, 2, 3, 4], yticks=[-6, -4, -2, 0],
            over=0.15)
    e = [(lx, -x / math.log(10)) for lx, x in zip(LX, X) if x / math.log(10) <= 6]
    c.polyline(e, color="muted", width=0.8, dash="dashed")
    c.label((math.log10(4.5 * math.log(10)), -4.5), "e^{-x}", pos="right", size="footnotesize", color="muted",
            gap=3)
    for i, ((name, _), v) in enumerate(zip(METHODS, VALS)):
        pts = [(lx, math.log10(max(y, 1e-7))) for lx, y in zip(LX, v)]
        pts = [(a, max(b, -6)) for a, b in pts]
        c.polyline(pts, color=f"series{i + 1}", width=1.0, dash=SERIES_DASH[i])
    c.label((0.33, -2.9), METHODS[0][0], pos="right", size="footnotesize", color="series1", gap=3, halo=True)
    c.label((1.7, -0.3), METHODS[1][0], pos="below right", size="footnotesize", color="series2", gap=3)
    c.label((3.0, -3.0), METHODS[2][0], pos="below left", size="footnotesize", color="series3", gap=3)
    c.label((2.5, -1.9), METHODS[3][0], pos="above right", size="footnotesize", color="series4", gap=4)
