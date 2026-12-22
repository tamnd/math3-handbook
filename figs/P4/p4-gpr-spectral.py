"""P4, Chapter 9, fig:gpr-spectral. Two covariances with r(0) = 1 and their spectral densities.

Panel (a) draws exp(-|t|) and exp(-t^2/2), panel (b) the Cauchy density 1/(pi (1 + x^2)) and the standard normal
density. The program checks both pairs: the integral of cos(t x) f(x) over the line is r(t) at t = 0.5, 1 and 2.
"""

import math

import numpy as np

from _gpr import pts
from mhb.figlib import FULL, figure

R = [lambda t: np.exp(-np.abs(t)), lambda t: np.exp(-t ** 2 / 2)]
F = [lambda x: 1 / (math.pi * (1 + x ** 2)), lambda x: np.exp(-x ** 2 / 2) / math.sqrt(2 * math.pi)]
GRID = (np.arange(4_000_000) + 0.5) * 1e-3 - 2000
for r, f in zip(R, F):
    for t in (0.5, 1.0, 2.0):
        assert abs(float(np.sum(np.cos(t * GRID) * f(GRID))) * 1e-3 - float(r(np.float64(t)))) < 1e-3

ALT = ("(a) Two even curves with the value 1 at 0. The curve of the exponential has a corner at 0, and the bell curve is "
       "flat there. (b) Two densities. The Cauchy density has the lower peak and at 4 it is still above 0, where the "
       "normal density cannot be told from 0.")


@figure("p4-gpr-spectral", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def spectral(a, b):
    t = np.linspace(-4, 4, 321)
    a.axes(-4.2, 4.2, 0, 1.08, xlabel="t", ylabel="r(t)", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], over=0.06,
           origin=(-4.2, 0), zero="")
    b.axes(-4.2, 4.2, 0, 0.45, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.025,
           origin=(-4.2, 0), zero="")
    for i, dash in enumerate(("solid", "dashed")):
        a.curve(pts(t, R[i](t)), color=f"series{i + 1}", width=1.0, dash=dash)
        b.curve(pts(t, F[i](t)), color=f"series{i + 1}", width=1.0, dash=dash)
    a.label((1.2, 0.49), r"e^{-t^2/2}", pos="right", color="series2", size="footnotesize")
    a.label((2.3, 0.1), r"e^{-|t|}", pos="above right", color="series1", size="footnotesize")
    b.label((0.95, 0.27), r"\text{normal}", pos="right", color="series2", size="footnotesize")
    b.label((2.2, 0.06), r"\text{Cauchy}", pos="above right", color="series1", size="footnotesize")
    a.caption, b.caption = "covariance functions", "spectral densities"
