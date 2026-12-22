"""T3, Chapter 4, fig:anch-real-line. L(sigma, chi_D) for 0 <= sigma <= 2 and D = -4, -3, 5 and -163.

The program checks the values at 1 of the table in Section 4.9, that no curve reaches 0 for sigma > 0, and that the
curve for D = -163 is below 0.25 from 1/2 to 1."""

import numpy as np

from _anch import REAL, lvalue
from mhb.figlib import FULL, figure

LINES = ((-4, "series1", "solid"), (-3, "series2", "dashed"), (5, "series3", "dotted"), (-163, "series4", "dash dot"))
X = np.linspace(0, 2, 202)               # 1 is not one of these numbers
Y = {d: lvalue(X, REAL[d]).real for d, _, _ in LINES}
ONE = {d: float(lvalue([1 + 1e-7], REAL[d])[0].real) for d in REAL}
for d, want in ((-3, 0.604600), (-4, 0.785398), (5, 0.430409), (-163, 0.246069)):
    assert abs(ONE[d] - want) < 2e-6 and Y[d][1:].min() > 0
assert Y[-163][(X >= 0.5) & (X <= 1)].max() < 0.25 and abs(Y[-163][0] - 1) < 1e-9 and abs(Y[5][0]) < 1e-9
ALT = ("Four curves for sigma from 0 to 2. The solid one rises from 0.5 to 0.92, the dashed one from 0.33 to 0.78, and "
       "the dotted one from 0 to 0.71. The dash-dotted one falls from 1 to a minimum of about 0.07 near sigma = 0.5 and "
       "then rises slowly to about 0.61. Dots mark the heights at sigma = 1: 0.785, 0.605, 0.430 and 0.246.")


@figure("t3-anch-real-line", size=(FULL * 0.92, 2.4), aspect="auto", alt=ALT)
def real_line(c):
    print({d: (Y[d][-1], Y[d].min(), X[Y[d].argmin()]) for d in Y})
    c.axes(0, 2, 0, 1, xlabel=r"\sigma", ylabel="", xticks=[0.5, 1, 1.5, 2], xticklabels=[r"\frac{1}{2}", "1",
           r"\frac{3}{2}", "2"], yticks=[0.25, 0.5, 0.75, 1], over=0.05, zero="0")
    c.construction((1, 0), (1, 1), dash="dotted")
    for d, color, dash in LINES:
        c.curve(list(zip(X, Y[d])), color=color, dash=dash, width=1.2)
        c.point((1, ONE[d]), color=color, r=1.9)
        c.label((2.02, Y[d][-1]), str(d), pos="right", size="footnotesize", color=color)
