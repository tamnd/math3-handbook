"""P7, Chapter 10, fig:cgla-slopes. The curves Phi(c h - z) at the level 5 percent for the t test, Wilcoxon's signed-rank test and the
sign test. For a shift h sigma/sqrt n the numbers c are sigma times the slopes. They are the roots of the efficiencies
in the table of Section 10.7.
"""

from math import pi, sqrt
from statistics import NormalDist

from mhb.figlib import FULL, figure

Z = NormalDist().inv_cdf(0.95)
NORMAL = {"solid": 1.0, "dashed": sqrt(3 / pi), "dotted": sqrt(2 / pi)}
LAPLACE = {"solid": 1.0, "dashed": sqrt(1.5), "dotted": sqrt(2.0)}
assert abs(3 / pi - 0.955) < 5e-4 and abs(2 / pi - 0.637) < 5e-4

ALT = ("Two panels, each with three rising curves from the height 0.05 over h from 0 to 4. (a) The solid curve is highest, the dashed "
       "one is very close below it, and the dotted one is lowest. (b) The dotted curve is highest, then the dashed one, and the solid "
       "one is lowest.")


@figure("p7-cgla-slopes", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def slopes(a, b):
    for c, tests in ((a, NORMAL), (b, LAPLACE)):
        c.axes(0, 4, 0, 1, xlabel="h", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.05, 0.5, 1], over=0.15, zero="0")
        for dash, slope in tests.items():
            c.curve([(h, NormalDist().cdf(slope * h - Z)) for h in (0.05 * i for i in range(81))], dash=dash,
                    color="accent" if dash == "solid" else "ink", width=0.9)
