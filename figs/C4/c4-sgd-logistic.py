"""C4, Chapter 11, fig:sgd-logistic. The logistic loss and the hinge loss against the margin.

For a sample (a, y) with y = +1 or -1 and a point x, the margin is m = y <a, x>. The logistic loss is
log(1 + e^(-m)) (def:sgd-logistic-loss) and the hinge loss is max(0, 1 - m); the loss 1 for m <= 0 and 0 for m > 0
counts the mistakes. The program checks on a grid of m in [-3, 3] that the logistic loss is ln 2 = 0.693147 at m = 0
with the slope -sigma(-m) = -1/2 there (prop:sgd-logistic-gradient), that its second derivative sigma(m) sigma(-m)
lies in (0, 1/4] (prop:sgd-logistic-convex), and that it lies above max(0, -m) and at most ln 2 above it."""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def logl(m):
    return math.log1p(math.exp(-m)) if m > -30 else -m


def sig(u):
    return 1 / (1 + math.exp(-u))


GRID = np.linspace(-3, 3, 601)
assert abs(logl(0) - math.log(2)) < 1e-15 and abs(logl(0) - 0.693147) < 1e-6
for m in GRID:
    h = 1e-5
    d1 = (logl(m + h) - logl(m - h)) / (2 * h)
    d2 = (logl(m + h) - 2 * logl(m) + logl(m - h)) / h**2
    assert abs(d1 + sig(-m)) < 1e-8 and abs(d2 - sig(m) * sig(-m)) < 1e-4
    assert 0 < sig(m) * sig(-m) <= 0.25 and 0 < logl(m) - max(0.0, -m) <= math.log(2) + 1e-15
assert abs((logl(1e-6) - logl(-1e-6)) / 2e-6 + 0.5) < 1e-9

ALT = ("A plot of three losses against the margin m from -3 to 3. The loss that counts mistakes is a step: 1 for "
       "m <= 0 and 0 for m > 0. The hinge loss is a line of slope -1 down to 0 at m = 1 and then 0. The logistic "
       "loss is a smooth convex curve close to the line -m on the left, equal to ln 2 = 0.69 at m = 0, and tending "
       "to 0 on the right without reaching it.")


@figure("c4-sgd-logistic", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def losses(c):
    c.view(-3.5, 4.4, -0.5, 4.4)
    c.axes(-3.2, 3.2, 0, 4.0, xlabel="m", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[2, 3, 4], over=0.2)
    c.segment((-3.2, 1), (0, 1), color="muted", width=1.0)
    c.segment((0, 0), (3.2, 0), color="muted", width=1.0)
    c.point((0, 1), color="muted", r=1.3)
    c.point((0, 0), color="muted", r=1.3, hollow=True)
    c.curve([(-3.0, 4.0), (1.0, 0.0), (3.2, 0.0)], color="series2", width=1.1)
    c.function(logl, -3.2, 3.2, color="series1", width=1.1)
    c.point((0, math.log(2)), color="series1", r=1.3)
    c.label((-2.6, logl(-2.6)), r"\log(1 + e^{-m})", pos="below left", color="series1", size="footnotesize")
    c.label((-2.2, 3.5), r"\max(0, 1 - m)", pos="right", color="series2", size="footnotesize")
    c.label((-1.6, 1.0), r"\text{mistakes}", pos="above", color="muted", size="footnotesize")
