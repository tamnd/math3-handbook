"""P2, Chapter 12, fig:nlm-f-power (07-nlm-f-test.md). The central and the noncentral F law of ex:nlm-power.

The densities of F(2, 12) and F(2, 12, 5.625) are written out in nlmkit, the second as a Poisson mixture. The program
checks lambda = 5(1.5^2 + 0 + 1.5^2)/4 = 5.625, and by integration the areas 0.05 and 0.449 to the right of 3.885.
"""

import numpy as np
from nlmkit import f_pdf, ncf_pdf, tail

from mhb.figlib import FULL, figure, style

MEANS, SIGMA, N = np.array([0, 1.5, 3]), 2.0, 5
LAM = N * ((MEANS - MEANS.mean()) ** 2).sum() / SIGMA ** 2
assert abs(LAM - 5.625) < 1e-12
CRIT = 3.885
P0 = tail(lambda x: f_pdf(x, 2, 12), CRIT)
P1 = tail(lambda x: ncf_pdf(x, 2, 12, LAM), CRIT)
assert abs(P0 - 0.05) < 5e-4 and round(P1, 3) == 0.449
ALT = ("Two decreasing density curves on the positive axis. The central F density starts at 1 and falls fast. The "
       "noncentral density starts lower and has a much heavier right tail. The region to the right of 3.885 is "
       "shaded under both curves.")


@figure("p2-nlm-f-power", size=(FULL, 2.1), aspect="auto", alt=ALT)
def fpower(a):
    a.axes(0, 10, 0, 1, xlabel="x", ylabel="", xticks=[0, 2, 3.885, 6, 8, 10],
           xticklabels=["0", "2", "3.885", "6", "8", "10"], yticks=[0.5, 1], origin=(0, 0), zero="", over=0.08)
    xs = np.linspace(CRIT, 10, 120)
    a.region([(CRIT, 0)] + [(x, ncf_pdf(x, 2, 12, LAM)) for x in xs] + [(10, 0)], color="series2", k=0.75)
    a.region([(CRIT, 0)] + [(x, f_pdf(x, 2, 12)) for x in xs] + [(10, 0)], color="series1", k=0.55)
    a.function(lambda x: f_pdf(x, 2, 12), 0, 10, n=300, color="series1", width=style.CURVE)
    a.function(lambda x: ncf_pdf(x, 2, 12, LAM), 0, 10, n=300, color="series2", width=style.CURVE, dash="dashed")
    a.segment((CRIT, 0), (CRIT, 0.6), color="muted", width=style.CTRL, dash="dashed")
    a.label((5.5, 0.75), r"F(2, 12)\text{: area } 0.05", pos="right", size="footnotesize", color="series1")
    a.label((5.5, 0.6), r"F(2, 12, 5.625)\text{: area } 0.449", pos="right", size="footnotesize", color="series2")
