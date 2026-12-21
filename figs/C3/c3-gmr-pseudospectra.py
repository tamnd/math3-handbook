"""C3, Chapter 11, fig:gmr-pseudospectra. The tridiagonal matrix A = tridiag(-1.6, 2, -0.4) of order 40, the
centered difference matrix of a convection-diffusion problem in one dimension, with b = (1, ..., 1)/sqrt(40). Its
eigenvalues 2 + 1.6 cos(j pi/41) are real and lie in [0.4, 3.6], but its eigenvector matrix has a condition number
above 1e11.

(a) The boundaries of the eps-pseudospectra for eps = 1e-2, 1e-4, 1e-6 and 1e-8, from the smallest singular value
of z I - A on a grid of 101 by 81 points, with the eigenvalues. (b) The GMRES residual against the rate 0.5^k that
the Chebyshev bound on [0.4, 3.6] gives when kappa(X) is ignored. The program checks the eigenvalue interval, that
the residual is above 0.45 at step 30 and that the method ends at step 40, that the eps = 1e-2 boundary stays in
the disc |z - 2| <= 1.93, and that the eps = 1e-1 set contains z = 0."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import contours, gmres
from mhb.figlib import WIDE, figure

N = 40
A = 2 * np.eye(N) + np.diag(np.full(N - 1, -1.6), -1) + np.diag(np.full(N - 1, -0.4), 1)
EV = 2 + 1.6 * np.cos(np.arange(1, N + 1) * math.pi / (N + 1))
assert abs(np.sort(np.linalg.eigvals(A).real) - np.sort(EV)).max() < 1e-4
assert np.linalg.cond(np.linalg.eig(A)[1]) > 1e11
XS = np.linspace(-0.5, 4.5, 101)
YS = np.linspace(-2, 2, 81)
LOG = np.array([[math.log10(np.linalg.svd((x + 1j * y) * np.eye(N) - A, compute_uv=False)[-1]) for x in XS]
                for y in YS])
LEVELS = (-2, -4, -6, -8)
LINES = {e: contours(XS, YS, LOG, e) for e in LEVELS}
assert max(abs(complex(*p) - 2) for line in LINES[-2] for p in line) < 1.93
assert np.linalg.svd(A, compute_uv=False)[-1] < 0.1
RES, _ = gmres(lambda x: A @ x, np.ones(N) / math.sqrt(N), N, N)
assert RES[30] > 0.45 and len(RES) == N + 1 and RES[N] < 1e-10

ALT = ("Two panels. (a) The complex plane from -0.5 to 4.5 with the 40 eigenvalues as dots on the real axis "
       "between 0.4 and 3.6, and four nested closed curves around them, the boundaries of the pseudospectra for "
       "eps = 10^{-8}, 10^{-6}, 10^{-4} and 10^{-2}; the outer one is an oval from 0.1 to 3.9 that reaches "
       "height 1. (b) On a log scale against k from 0 to 40: the GMRES residual stays above 0.45 for 30 steps "
       "and then drops to 0 at step 40, while the line 0.5^k falls to 10^{-12}.")


@figure("c3-gmr-pseudospectra", size=(WIDE, 3.0), panels=2, share=False, aspect="auto", alt=ALT)
def pseudospectra(a, b):
    a.axes(-0.5, 4.5, -1.6, 1.6, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2, 3, 4],
           yticks=[-1, 1], origin=(0, 0), zero="0", grid=False, over=0.2,
           halo=["x4"])
    for e, col in zip(LEVELS, ("ink", "accent", "muted", "accent")):
        for line in LINES[e]:
            a.path(line, color=col, width=0.6)
    for z in EV:
        a.point((z, 0), r=0.8, color="ink")
    a.label((2, 1.08), r"10^{-2}", pos="above", size="footnotesize")
    a.label((2, 0.33), r"10^{-8}", pos="above", size="footnotesize", gap=3)
    ylog_axes(b, 0, 41, -12, 0.5, "k", "", [0, 10, 20, 30, 40], [-12, -8, -4, 0], over=0.3)
    b.polyline([(k, math.log10(max(v, 1e-16))) for k, v in enumerate(RES) if v > 1e-12], color="accent",
               width=1.0)
    b.segment((N - 1, math.log10(RES[N - 1])), (N, -12), color="accent", width=1.0, dash="dotted")
    b.polyline([(k, k * math.log10(0.5)) for k in range(41)], color="muted", width=0.7, dash="dashed")
    b.label((22, 22 * math.log10(0.5)), r"0.5^k", pos="left", size="footnotesize")
