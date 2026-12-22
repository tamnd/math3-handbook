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
TOP, ENDS = 3, [float(y[-1]) for y in Y.values()]
assert 0.24 < min(ENDS) and max(ENDS) < TOP and max(y.max() for y in Y.values()) < 5.6


def below(y):
    """The part of the curve with y <= TOP. Each curve that leaves the picture does it once."""
    k = next(k for k in range(len(y)) if (y[k:] <= TOP).all())
    assert (y[:k] > TOP).all()
    pts = [(a, b) for a, b in zip(X[k:], y[k:], strict=True)]
    if k:
        s = (y[k - 1] - TOP) / (y[k - 1] - y[k])
        pts.insert(0, (X[k - 1] + s * (X[k] - X[k - 1]), TOP))
    return pts


ALT = ("A bundle of 122 thin curves over the interval from one half to 1, all of them above the horizontal axis. Their "
       "values at 1 lie between 0.2 and 3. The higher curves leave the picture at the top, at the "
       "height 3. The lowest one at the left end is thick. It is almost flat at first, at the height 0.07, and rises to "
       "0.25 at 1. No curve touches the axis.")


@figure("t3-anzr-real-zeros", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def real_zeros(c):
    c.axes(0.5, 1, 0, TOP, xlabel=r"\sigma", ylabel="", xticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1], origin=(0.5, 0),
           yticks=[1, 2], over=0.02, zero="", xticklabels=[r"\frac{1}{2}", "0.6", "0.7", "0.8", "0.9", "1"])
    for D in DS:
        if D != -163:
            c.polyline(below(Y[D]), color="muted", width=0.35)
    c.curve([(x, y) for x, y in zip(X, Y[-163], strict=True)], color="accent", width=1.8)
