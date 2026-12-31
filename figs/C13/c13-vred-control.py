"""C13, Chapter 3, fig:vred-control. The discounted payoff f = e^(-r) max(S - 100, 0) of a call against the control
h = e^(-r) S, with S = 100 exp(r - 0.02 + 0.2 Z), r = 0.05, T = 1, for 300 standard normal values Z from numpy's
generator with the seed 3500. The line is the least squares line, through the point of the means with the slope
betaHat. The dashed line is h = 100, the known mean of h. Checked: betaHat lies in [0.55, 0.80] (the exact beta* is
0.6736), and the squared correlation of the sample lies in [0.80, 0.90] (the exact value is 0.8547)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

R, VOL = 0.05, 0.2
Z = np.random.default_rng(3500).standard_normal(300)
S = 100 * np.exp(R - VOL ** 2 / 2 + VOL * Z)
H = math.exp(-R) * S
F = math.exp(-R) * np.maximum(S - 100, 0)
B = np.cov(F, H, ddof=0)[0, 1] / H.var()
RHO2 = np.corrcoef(F, H)[0, 1] ** 2
assert 0.55 <= B <= 0.80 and 0.80 <= RHO2 <= 0.90, (B, RHO2)
X0, X1 = 40, 200
assert H.min() > X0 and H.max() < X1 and F.max() < 100

ALT = (f"A cloud of 300 dots. On the left, for h below about 95, the dots lie on the horizontal axis, where the "
       f"payoff is 0. To the right they rise along a curve. A straight line with the slope {B:.2f} runs through the "
       f"cloud, and a dashed vertical line marks h = 100.")


@figure("c13-vred-control", size=(3.4, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(X0, X1, -12, 95, xlabel="h", ylabel="f", xticks=[50, 100, 150, 200], yticks=[0, 25, 50, 75],
           origin=(X0, -12), over=0.05)
    c.segment((100, -12), (100, 95), color="muted", width=style.CTRL, dash="dashed")
    c.scatter(np.c_[H, F], color="series1", r=1.0)
    fb, hb = F.mean(), H.mean()
    xs = max(X0, hb + (-12 - fb) / B)
    c.segment((xs, fb + B * (xs - hb)), (X1, fb + B * (X1 - hb)), color="series2", width=style.VECTOR)
    c.label((100, 95), r"h = 100", pos="right", size="footnotesize")
