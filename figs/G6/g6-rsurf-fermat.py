"""G6, Chapter 1, fig:rsurf-fermat. The real points of the Fermat cubic and quartic in the chart z = 1.

(a) The cubic x^3 + y^3 = 1, drawn as y = (1 - x^3)^(1/3) (the real cube root) for |x| <= 2.4, sampled densely near
the vertical tangent at (1, 0), with the dashed line x + y = 0. (b) The quartic x^4 + y^4 = 1, drawn as
(sgn(cos t) |cos t|^(1/2), sgn(sin t) |sin t|^(1/2)). Both panels are at one scale. The program checks that the
points drawn lie on the curves, that x + y tends to 0 at both ends of the cubic (it is about 1/(3x^2) for large
|x|), that the cubic is a graph over the whole x-axis, so it is connected, and that the quartic is a closed curve
inside the square |x|, |y| <= 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cbrt(v):
    return math.copysign(abs(v) ** (1 / 3), v)


def cubic(x):
    return cbrt(1 - x ** 3)


XC = np.unique(np.concatenate([np.linspace(-2.4, 2.4, 481), 1 + np.linspace(-0.7, 0.7, 141) ** 3]))   # dense at 1
CUB = np.array([(x, cubic(x)) for x in XC])
assert np.allclose(CUB[:, 0] ** 3 + CUB[:, 1] ** 3, 1)
for x in (10.0, 100.0, 1000.0, -10.0, -100.0, -1000.0):
    s = x + cubic(x)
    assert abs(s) < 1 / x ** 2 and abs(s * 3 * x ** 2 - 1) < 0.05
assert abs(2.4 + cubic(2.4)) < 0.07 and abs(-2.4 + cubic(-2.4)) < 0.07
TT = np.linspace(0, 2 * math.pi, 721)
QUA = np.array([(math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)), math.copysign(abs(math.sin(t)) ** 0.5,
                                                                                    math.sin(t))) for t in TT])
assert np.allclose(QUA[:, 0] ** 4 + QUA[:, 1] ** 4, 1) and np.allclose(QUA[0], QUA[-1], atol=1e-6)
assert np.all(np.abs(QUA) <= 1 + 1e-12)

ALT = ("Two panels with axes x and y. (a) An accent curve through (1, 0) and (0, 1) that runs from the upper left "
       "to the lower right, close to a dashed line x plus y equals 0 at both ends. (b) An accent closed curve, a "
       "rounded square through (1, 0), (0, 1), (minus 1, 0) and (0, minus 1).")


@figure("g6-rsurf-fermat", size=(FULL * 0.95, 2.35), panels=2, ratios=(1.45, 1.0), share=True, alt=ALT)
def plot(a, b):
    a.axes(-2.4, 2.4, -2.4, 2.4, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.3, bare=("x1", "y1"))
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    a.segment((-2.4, 2.4), (2.4, -2.4), color="muted", width=0.7, dash="dashed")
    a.curve(CUB, color="accent")
    a.label((-1.25, 1.25), "x + y = 0", pos="below left", size="footnotesize", halo=True)
    a.label((0.75, 0.75), "x^3 + y^3 = 1", pos="above right", size="footnotesize", halo=True)
    b.axes(-1.5, 1.5, -1.5, 1.5, xticks=[-1, 1], yticks=[-1, 1], over=0.3, bare=("x1", "y1", "x-1", "y-1"))
    for p, t, pos in (((1, 0), "1", "below right"), ((-1, 0), "-1", "below left"), ((0, 1), "1", "above left"),
                      ((0, -1), "-1", "below left")):
        b.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    b.curve(QUA, color="accent")
    b.label((0.84, 0.84), "x^4 + y^4 = 1", pos="above right", size="footnotesize", halo=True)
