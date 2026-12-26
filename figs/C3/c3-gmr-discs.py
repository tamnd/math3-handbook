"""C3, Chapter 11, fig:gmr-discs. Two normal matrices of order 200 whose eigenvalues are 1 + rho e^{i theta} for
100 angles theta in (0, pi) and their conjugates, so they lie on the circle |z - 1| = rho, with rho = 0.5 and 0.9.
Each matrix is block diagonal with the 2 by 2 blocks [[a, b], [-b, a]] for a + i b on the circle, and b has all
entries 1/sqrt(200).

(a) The eigenvalues and the two discs. (b) The GMRES residuals and the rates 0.5^k and 0.9^k of prop:gmr-disc,
here with kappa(X) = 1. The program checks that each residual stays below its rate and above a third of it up to
step 40, and that the residuals reach 1e-6 of the start at steps 20 and 124."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import first_below, gmres
from mhb.figlib import WIDE, figure

M = 100
TH = np.pi * (np.arange(M) + 0.5) / M
B = np.ones(2 * M) / math.sqrt(2 * M)
EIG, RES = {}, {}
for rho in (0.5, 0.9):
    z = 1 + rho * np.exp(1j * TH)
    A = np.zeros((2 * M, 2 * M))
    for i, w in enumerate(z):
        A[2 * i:2 * i + 2, 2 * i:2 * i + 2] = [[w.real, w.imag], [-w.imag, w.real]]
    EIG[rho] = z
    h, _ = gmres(lambda x, A=A: A @ x, B, 2 * M, 2 * M, 1e-13)
    RES[rho] = h / h[0]
    assert all(rho**k / 3 <= RES[rho][k] <= rho**k for k in range(1, min(41, len(h))))
assert first_below(RES[0.5], 1e-6) == 20 and first_below(RES[0.9], 1e-6) == 124

ALT = ("Two panels. (a) The complex plane with two discs about 1, of radius 0.5 and 0.9, and 100 eigenvalues as dots "
       "on the boundary of each; the larger disc nearly reaches 0. (b) On a log scale against k from 0 to 60: the "
       "residual for radius 0.5 falls to 10^{-12} by step 40 and the one for radius 0.9 falls to about 10^{-3} by "
       "step 60; the first lies on the dashed line of the rate 0.5^k, and the second a little below the dashed line "
       "of the rate 0.9^k.")


@figure("c3-gmr-discs", size=(WIDE, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def discs(a, b):
    a.axes(-0.2, 2.3, -1.21, 1.21, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2],
           yticks=[-1, 1], origin=(0, 0), zero="0", grid=False, over=0.2)
    for rho, col in ((0.9, "muted"), (0.5, "accent")):
        a.circle((1, 0), rho, color=col, width=0.5)
        for z in EIG[rho]:
            a.point((z.real, z.imag), r=0.7, color=col)
            a.point((z.real, -z.imag), r=0.7, color=col)
    a.label((1, 0.5), "0.5", pos="below", size="footnotesize", color="accent", math=False, gap=3)
    a.label((1.64, 0.64), "0.9", pos="above right", size="footnotesize", color="muted", math=False)
    ylog_axes(b, 0, 61, -12, 0.5, "k", "", [0, 20, 40, 60], [-12, -8, -4, 0], over=0.3)
    for rho, col, at in ((0.5, "accent", 22), (0.9, "muted", 40)):
        h = RES[rho]
        b.polyline([(k, math.log10(v)) for k, v in enumerate(h) if k <= 60 and v >= 1e-12], color=col, width=1.0)
        kmax = min(60, int(-12 / math.log10(rho)))
        b.polyline([(0, 0), (kmax, kmax * math.log10(rho))], color="ink", width=0.6, dash="dashed")
        b.label((at, at * math.log10(rho)), f"{rho}^k", pos="above right", size="footnotesize")
