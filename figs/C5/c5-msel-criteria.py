"""C5, Chapter 6, fig:msel-criteria. AIC and BIC of the Gaussian polynomial fits of degree 1 to 10 of mpg on
horsepower for all 392 cars, with p = d + 2 parameters. The program checks the numbers the text quotes: the
residual sums of squares 9385.9, 7442.0, 7150.3, 7086.6 and 7081.9 of degree 1, 2, 6, 7 and 8; AIC is least at degree
7, 2265.2, and BIC at degree 2, 2290.2."""

import numpy as np

from _msel import Cars
from mhb.figlib import WIDE, figure

C = Cars()
D = list(range(1, 11))
RSS = [C.rss_all(d) for d in D]
CR = np.array([C.criteria(d) for d in D])
AIC, BIC = CR[:, 0], CR[:, 1]
ia, ib = int(np.argmin(AIC)), int(np.argmin(BIC))
assert C.n == 392 and [round(RSS[d - 1], 1) for d in (1, 2, 6, 7, 8)] == [9385.9, 7442.0, 7150.3, 7086.6, 7081.9]
assert D[ia] == 7 and round(AIC[ia], 1) == 2265.2 and D[ib] == 2 and round(BIC[ib], 1) == 2290.2
assert round(AIC[0], 1) == 2363.3 and round(BIC[-1], 1) == 2317.3 and round(AIC[1], 1) == 2274.4

ALT = ("AIC and BIC against the degree from 1 to 10 for all 392 cars. Both fall steeply from degree 1, AIC 2363.3 "
       "and BIC 2375.2, to degree 2. BIC is least at degree 2, 2290.2, and then rises, with a small dip at degree 5, "
       "to 2317.3 at degree 10. AIC keeps a flat valley and is least at degree 7, 2265.2.")


@figure("c5-msel-criteria", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def criteria(c):
    c.axes(0.5, 10.5, 2250, 2380, xlabel=r"\text{degree}", ylabel="", xticks=D, yticks=[2260, 2300, 2340, 2380],
           origin=(0.5, 2250), zero="", over=6)
    c.path(list(zip(D, AIC)), color="series1", width=1.0)
    c.path(list(zip(D, BIC)), color="series2", width=1.0)
    for d, v in zip(D, AIC):
        c.point((d, v), color="series1", r=1.2)
    for d, v in zip(D, BIC):
        c.point((d, v), color="series2", r=1.2)
    c.point((D[ia], AIC[ia]), color="series1", r=2.0)
    c.point((D[ib], BIC[ib]), color="series2", r=2.0)
    c.text((10, AIC[9]), "AIC", pos="right", color="series1", size="footnotesize", gap=5)
    c.text((10, BIC[9]), "BIC", pos="right", color="series2", size="footnotesize", gap=5)
