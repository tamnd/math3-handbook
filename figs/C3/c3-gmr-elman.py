"""C3, Chapter 11, fig:gmr-elman. The matrix A = I + 0.5 G of order 100, where G has the entries of
lcg(10000, 7) times sqrt(12/100), row by row, so that each entry has variance 1/100; b has all entries 0.1, as in
the Go test TestElman.

(a) The boundary of the field of values W(A), the eigenvalues, the line Re z = mu with mu = 0.3128 the smallest
eigenvalue of the symmetric part, and the circle |z - 1| = 0.52 that holds the eigenvalues. (b) The GMRES
residuals, Elman's bound (1 - mu^2/||A||^2)^{k/2} with ||A|| = 1.7148, and the eigenvalue bound
kappa(X) 0.52^k with kappa(X) = 204. The program checks these numbers, that W(A) lies in Re z >= mu, and that
the residual is 7.2e-4 at step 10 and 2.6e-7 at step 20."""

import math

import numpy as np

from _arn import lcg, ylog_axes
from _gmr import fov_boundary, gmres
from mhb.figlib import WIDE, figure

N = 100
A = np.eye(N) + 0.5 * lcg(N * N, 7).reshape(N, N) * math.sqrt(12 / N)
MU = np.linalg.eigvalsh((A + A.T) / 2).min()
NA = np.linalg.norm(A, 2)
EV, X = np.linalg.eig(A)
RHO = abs(EV - 1).max()
KX = np.linalg.cond(X)
assert abs(MU - 0.3128) < 1e-4 and abs(NA - 1.7148) < 1e-4 and RHO < 0.52 and 200 < KX < 210
RATE = math.sqrt(1 - MU**2 / NA**2)
assert abs(RATE - 0.9832) < 1e-4
FOV = fov_boundary(A)
assert min(z.real for z in FOV) >= MU - 1e-12
RES, _ = gmres(lambda x: A @ x, np.full(N, 0.1), N, N)
RES = RES / RES[0]
assert abs(RES[10] - 7.16e-4) < 1e-6 and abs(RES[20] - 2.558e-7) < 1e-9
assert all(RES[k] <= RATE**k for k in range(len(RES)))

ALT = ("Two panels. (a) The complex plane with the 100 eigenvalues of A as dots inside a circle of radius 0.52 about "
       "1, the boundary of the field of values W(A) as a larger closed curve around them, and a dashed vertical line "
       "at Re z = 0.31 that touches W(A) on the left. (b) On a log scale against k from 0 to 40: the GMRES residual "
       "falls from 1 to about 5 times 10^{-15} by step 40; Elman's bound is a line that falls only to about 0.5 by "
       "step 40; the eigenvalue bound starts at 204 and falls more slowly than the residual, to about 10^{-9}.")


@figure("c3-gmr-elman", size=(WIDE, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def elman(a, b):
    a.axes(0, 2.0, -0.85, 0.85, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[0.5, 1, 1.5],
           yticks=[-0.5, 0, 0.5], origin=(0, -0.85), zero="", grid=False, over=0.2)
    a.path([(z.real, z.imag) for z in FOV], color="ink", width=0.7, closed=True)
    a.circle((1, 0), 0.52, color="muted", width=0.5, dash="dotted")
    a.segment((MU, -0.85), (MU, 0.85), color="accent", width=0.6, dash="dashed")
    for z in EV:
        a.point((z.real, z.imag), r=0.8, color="ink")
    a.label((1.62, 0.78), "W(A)", pos="right", size="footnotesize", math=True)
    a.label((MU, 0.75), r"\mu", pos="left", size="footnotesize", color="accent")
    ylog_axes(b, 0, 41, -16, 3, "k", "", [0, 10, 20, 30, 40], [-16, -12, -8, -4, 0], over=0.3)
    b.polyline([(k, math.log10(max(v, 1e-16))) for k, v in enumerate(RES)], color="accent", width=1.0)
    b.polyline([(k, k * math.log10(RATE)) for k in range(41)], color="ink", width=0.7, dash="dashed")
    b.polyline([(k, math.log10(KX) + k * math.log10(0.52)) for k in range(0, 41) if
                math.log10(KX) + k * math.log10(0.52) > -16], color="muted", width=0.7)
    b.label((30, 30 * math.log10(RATE)), "Elman", pos="above", size="footnotesize", math=False)
    b.label((14, math.log10(KX) + 14 * math.log10(0.52)), r"\kappa(X)\,0.52^k", pos="right", size="footnotesize",
            gap=6)
