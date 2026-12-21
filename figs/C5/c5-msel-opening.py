"""C5, Chapter 6, fig:msel-opening. The training error and the test error of the polynomial fits of degree 1 to 12
of mpg on horsepower, fitted to 50 training cars (seed 7) and measured on the other 342 cars, on a logarithmic
scale. The program checks the errors that the text quotes: the training error falls from 25.4 to 17.2; the test
error is least at degree 2, 19.1, and grows to 5268 at degree 8 and 6.6e8 at degree 12."""

import math

import numpy as np

from _msel import DEGREES, Cars
from mhb.figlib import WIDE, figure

C = Cars()
E = np.array([C.errors(d)[:2] for d in DEGREES])
TR, TE = E[:, 0], E[:, 1]
assert len(C.train) == 50 and len(C.test) == 342
assert np.all(np.diff(TR) < 0) and round(TR[0], 1) == 25.4 and round(TR[-1], 1) == 17.2
assert int(np.argmin(TE)) == 1 and round(TE[1], 1) == 19.1 and round(TE[0], 1) == 24.5 and round(TE[2], 1) == 19.5
assert round(TE[7]) == 5268 and f"{TE[-1]:.1e}" == "6.6e+08"
assert np.all(np.diff(TE[1:]) > 0)

ALT = ("Two curves against the degree of the polynomial, 1 to 12, with the error on a logarithmic scale from 10 to "
       "10^9. The training error falls at every step, from 25.4 to 17.2. The test error falls from 24.5 at degree 1 "
       "to 19.1 at degree 2, then rises at every step: 5268 at degree 8 and 6.6 times 10^8 at degree 12.")


@figure("c5-msel-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0.5, 12.5, 1, 9, xlabel=r"\text{degree}", ylabel=r"\text{mean squared error}", xticks=list(range(1, 13)),
           yticks=[1, 3, 5, 7, 9], yticklabels=["10", "10^{3}", "10^{5}", "10^{7}", "10^{9}"], origin=(0.5, 1),
           zero="", over=0.4)
    c.path(list(zip(DEGREES, np.log10(TR))), color="series1", width=1.0)
    c.path(list(zip(DEGREES, np.log10(TE))), color="series2", width=1.0)
    for d, v in zip(DEGREES, TR):
        c.point((d, math.log10(v)), color="series1", r=1.3)
    for d, v in zip(DEGREES, TE):
        c.point((d, math.log10(v)), color="series2", r=1.3)
    c.text((10.5, 1.45), "training", pos="above", color="series1", size="footnotesize")
    c.text((9.2, math.log10(TE[8])), "test", pos="left", color="series2", size="footnotesize", gap=5)
