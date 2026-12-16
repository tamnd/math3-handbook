"""S22, Chapter 10, fig:tst-power (05-tst-errors.md).

A coin tossed n = 100 times, H0: p = 0.5 against Ha: p > 0.5 at the level 0.05. The test rejects when
p-hat > 0.5 + 1.645 * 0.05 = 0.582. Under H0 (centre 0.5, SD 0.05) this has the chance 0.05, the Type I error.
For p = 0.6 (SD sqrt(0.24/100) = 0.049) it has the chance 0.64, the power.
"""
import math

from mhb.figlib import FULL, figure
from s22_infer_draw import Phi, curve_area, npdf

N = 100
CUT = 0.5 + 1.645 * math.sqrt(0.25 / N)
S0, S1 = math.sqrt(0.25 / N), math.sqrt(0.24 / N)
POWER = 1 - Phi((CUT - 0.6) / S1)
assert round(CUT, 3) == 0.582 and round(1 - Phi((CUT - 0.5) / S0), 3) == 0.05 and round(POWER, 2) == 0.64


def h0(x):
    return npdf(x, 0.5, S0)


def h1(x):
    return npdf(x, 0.6, S1)


@figure("s22-tst-power", size=(FULL, 2.0), aspect="auto", alt="Two normal curves for the sample proportion on a scale from 0.35 to 0.75: the left one centred at 0.5 for p = 0.5, and the right one centred at 0.6 for p = 0.6. A vertical line at 0.582 is the cut. Under the right curve, the area to the right of the cut is shaded in colour and labelled power 0.64. Under the left curve, the small area to the right of the cut is shaded grey and labelled 0.05.")
def power(c):
    c.axes(0.35, 0.75, 0, 9.5, xticks=[0.4, 0.5, 0.582, 0.6, 0.7], xticklabels=["0.4", "0.5", "0.582", "", "0.7"],
           yticks=(), xlabel=r"\hat{p}", ylabel="", origin=(0.35, 0), zero="", over=0.01)
    curve_area(c, h1, CUT, 0.75, k=0.6)
    curve_area(c, h0, CUT, 0.75, color="muted", k=0.3)
    c.function(h0, 0.35, 0.75, n=200, color="ink", width=0.9)
    c.function(h1, 0.35, 0.75, n=200, color="accent", width=0.9)
    c.segment((CUT, 0), (CUT, 9.2), color="ink", dash="dashed")
    c.text((0.5, 8.3), "p = 0.5", pos="above", size="footnotesize")
    c.text((0.6, 8.3), "p = 0.6", pos="above", size="footnotesize")
    c.text((0.655, 4.0), "power 0.64", pos="right", size="footnotesize")
    c.segment((0.592, 0.4), (0.703, 2.0), color="ink", width=0.5)
    c.text((0.703, 2.1), "0.05 for p = 0.5", pos="right", size="footnotesize")
