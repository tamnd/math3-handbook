"""P2, Chapter 3, fig:pest-bias-variance (02-pest-estimators.md). Four sampling densities of an estimator around theta.

Each panel draws a normal density with mean theta + b and standard deviation s, for b in {0, 0.8} and s in {0.3, 0.8},
with theta = 0 marked by a vertical line. The label of each panel gives its MSE = s^2 + b^2. The program checks that
the MSE of the panel with small bias and large spread (0.64) is close to that of the panel with large bias and small
spread (0.73), the point of the figure: two different faults can cost about the same.
"""

import math

from mhb.figlib import FULL, figure, style

CASES = [(0.0, 0.3), (0.8, 0.3), (0.0, 0.8), (0.8, 0.8)]
MSE = [s * s + b * b for b, s in CASES]
assert [round(m, 2) for m in MSE] == [0.09, 0.73, 0.64, 1.28]
TITLES = [r"\text{small bias, small variance}", r"\text{large bias, small variance}",
          r"\text{small bias, large variance}", r"\text{large bias, large variance}"]


def dens(x, b, s):
    return math.exp(-((x - b) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


ALT = ("Four small panels. In each a bell curve sits on an axis with a vertical line at theta. Top left: a narrow bell "
       "centred on theta. Top right: a narrow bell shifted to the right of theta. Bottom left: a wide bell centred on "
       "theta. Bottom right: a wide bell shifted to the right.")


@figure("p2-pest-bias-variance", size=(FULL, 2.6), panels=4, cols=2, aspect="auto", alt=ALT)
def bias_variance(*panels):
    for a, (b, s), t, m in zip(panels, CASES, TITLES, MSE):
        a.view(-2.6, 3.2, -0.35, 1.75)
        a.segment((-2.4, 0), (3.0, 0), color="ink", width=style.AXIS)
        a.segment((0, 0), (0, 1.45), color="muted", width=style.CTRL, dash="dashed")
        a.label((0, 0), r"\theta", pos="below", size="scriptsize")
        a.function(lambda x, b=b, s=s: dens(x, b, s), -2.4, 3.0, color="accent")
        a.label((-2.4, 1.6), t, pos="right", size="scriptsize", gap=0)
        a.label((3.0, 1.0), rf"\mathrm{{MSE}} = {m:.2f}", pos="left", size="scriptsize", gap=0)
