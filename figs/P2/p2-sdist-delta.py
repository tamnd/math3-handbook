"""P2, Chapter 2, fig:sdist-delta (08-sdist-large-samples.md). The delta method for g(y) = ln y.

The method: the graph of ln y on [1.25, 2.9] with its tangent at 2. The density of Y ~ N(2, 0.2^2) hangs below
the horizontal axis (scaled by 0.1); the density of ln Y, e^u phi((e^u - 2)/0.2)/0.2, and the normal density with
the mean ln 2 and the standard deviation 0.1 lie left of the vertical axis (scaled by 0.06). The program checks the
peak 4.0 and the largest difference 0.17 of the two densities on a fine grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH, SD = 2.0, 0.2
Y0, U0 = 1.25, 0.2   # the axes cross at (Y0, U0)
SY, SU = 0.1, 0.06   # the scales of the two densities


def fy(y):
    return math.exp(-((y - TH) / SD) ** 2 / 2) / (SD * math.sqrt(2 * math.pi))


def fg(u):
    return math.exp(u) * fy(math.exp(u))


def fn(u):
    s = SD / TH
    return math.exp(-((u - math.log(TH)) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


US = np.linspace(0.25, 1.1, 3401)
assert round(max(fg(u) for u in US), 1) == 4.0
assert round(max(abs(fg(u) - fn(u)) for u in US), 2) == 0.17

ALT = ("The concave curve u = ln y for y from 1.25 to 2.9 with its tangent line at y = 2. Below the horizontal "
       "axis hangs a bell curve centred at 2. Left of the vertical axis lie two bell curves on their sides, "
       "centred at ln 2 = 0.69: the solid density of ln Y, a little skewed, and the dashed normal one, almost the "
       "same.")


@figure("p2-sdist-delta", size=(FULL, 2.6), aspect="auto", alt=ALT)
def delta(c):
    c.axes(Y0 - 0.3, 2.95, U0 - 0.22, 1.12, xlabel="y", ylabel="u", xticks=[1.5, 2.0, 2.5],
           yticks=[0.4, 0.6, 0.8, 1.0], origin=(Y0, U0), zero="")
    c.function(math.log, 1.25, 2.9, n=200, color="series1")
    c.function(lambda y: math.log(TH) + (y - TH) / TH, 1.25, 2.9, n=2, color="muted", width=0.5)
    c.helper((TH, U0), (TH, math.log(TH)))
    c.helper((Y0, math.log(TH)), (TH, math.log(TH)))
    c.point((TH, math.log(TH)), color="series1")
    c.function(lambda y: U0 - SY * fy(y), 1.3, 2.7, n=200, color="series2", width=0.8)
    c.curve([(Y0 - SU * fg(u), u) for u in US], color="series3", width=1.0)
    c.curve([(Y0 - SU * fn(u), u) for u in US], color="ink", width=0.8, dash="dashed")
    c.label((2.9, math.log(2.9)), r"\ln y", pos="right", color="series1", size="footnotesize")
    c.label((2.35, U0 - SY * fy(2.35)), r"Y", pos="below right", color="series2", size="footnotesize")
    c.label((Y0 - SU * fg(0.86), 0.86), r"\ln Y", pos="left", color="series3", size="footnotesize")
