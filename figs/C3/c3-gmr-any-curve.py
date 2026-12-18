"""C3, Chapter 11, fig:gmr-any-curve. Two matrices of order 10 with the eigenvalues 1, 2, ..., 10, built by the
construction of thm:gmr-any-curve with W the orthonormal matrix of lcg(100, 5) and the scale c = 8, as in the Go
test TestAnyCurve. For the first the prescribed residuals are 1 for five steps, 0.5 for four steps and 1e-3 at
step 9; for the second they are 0.3^k. The program checks that GMRES reproduces both curves to 1e-7 and reaches
the exact solution at step 10."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import any_curve, gmres, orthonormal
from mhb.figlib import WIDE, figure

LAM = np.arange(1, 11.0)
W = orthonormal(10, 5)
F = [np.array([1.0] * 5 + [0.5] * 4 + [1e-3]), 0.3 ** np.arange(10)]
RES = []
for f in F:
    A, b = any_curve(f, LAM, W, 8)
    h, _ = gmres(lambda x: A @ x, b, 10, 10, 0.0)
    assert abs(h[:10] - f).max() < 1e-7 and h[10] < 1e-8
    RES.append(h)

ALT = ("A plot on a log scale of the residual against the step k from 0 to 10 for two matrices with the "
       "eigenvalues 1 to 10. Open circles mark the prescribed values and lines join the computed GMRES residuals, "
       "which pass through every circle. The first curve stays at 1 for five steps, at 0.5 for four, and drops to "
       "10^{-3} at step 9; the second falls in a straight line like 0.3^k. Both end at step 10.")


@figure("c3-gmr-any-curve", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def any_curve_fig(c):
    ylog_axes(c, 0, 10.6, -6, 0.4, "k", "", list(range(11)), [-6, -4, -2, 0], over=0.3)
    for f, h, col in zip(F, RES, ("accent", "ink")):
        c.polyline([(k, math.log10(h[k])) for k in range(10)], color=col, width=0.9)
        c.segment((9, math.log10(h[9])), (9.6, -6), color=col, width=0.9, dash="dotted")
        for k in range(10):
            c.point((k, math.log10(f[k])), r=1.5, color=col, hollow=True)
