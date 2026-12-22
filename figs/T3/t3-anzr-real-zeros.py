"""T3, Chapter 6, fig:anzr-real-zeros. L(sigma, chi_D) on [1/2, 1] for the 122 fundamental discriminants 1 < |D| <= 200.

The program counts the discriminants and checks that the least value of all curves is 0.0671, for D = -163."""

import numpy as np

from _anch import lvalue
from _anzr import chi, fundamental
from mhb.figlib import FULL, figure

DS = [D for D in range(-200, 201) if D != 1 and fundamental(D)]
assert len(DS) == 122
X = np.linspace(0.5, 1, 26)
X[-1] -= 1e-6                                    # the terms of the sum have a pole at 1
Y = {D: lvalue(X, chi(D)).real for D in DS}
low = min(DS, key=lambda D: Y[D].min())
fine = lvalue(np.linspace(0.5, 0.6, 201), chi(-163)).real
assert low == -163 and abs(fine.min() - 0.0671) < 1e-4 and abs(Y[-163][-1] - 0.246069) < 1e-5
TOP = max(y.max() for y in Y.values())
assert 2 < TOP < 3
ALT = ("A bundle of 122 thin curves over the interval from one half to 1, all of them above the horizontal axis. Their "
       "values at 1 lie between 0.2 and 2.7. The lowest one at the left end is thick. It is almost flat at first, at the "
       "height 0.07, and rises to 0.25 at 1. No curve touches the axis.")


@figure("t3-anzr-real-zeros", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def real_zeros(c):
    c.axes(0.5, 1, 0, 2.5, xlabel=r"\sigma", ylabel="", xticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1], origin=(0.5, 0),
           yticks=[1, 2], over=0.02, zero="", xticklabels=[r"\frac{1}{2}", "0.6", "0.7", "0.8", "0.9", "1"])
    for D in DS:
        if D != -163:
            c.polyline([(x, y) for x, y in zip(X, Y[D], strict=True)], color="muted", width=0.35)
    c.curve([(x, y) for x, y in zip(X, Y[-163], strict=True)], color="accent", width=1.8)
