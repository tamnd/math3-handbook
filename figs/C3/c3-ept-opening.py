"""C3, Chapter 6, fig:ept-opening. The Jordan block J of order 16 with eigenvalue 0, and J + E where E has the
single entry 10^{-16} in the corner (16, 1). The characteristic polynomial of J + E is z^16 - 10^{-16}, so its
eigenvalues are the 16 points 0.1 e^{2 pi i k / 16}. The program checks that the eigenvalues computed by numpy have
modulus 0.1 to 12 digits and lie at the 16 angles, and that sigma_min(0.1 I - J) = 0.99 * 10^{-16}. For the
symmetric tridiagonal matrix tridiag(-1, 2, -1) of order 16 it checks the bound |mu - lambda| <= ||E||_2 of
Bauer-Fike with kappa(V) = 1 in the form that the computed eigenvalues of the matrix with the corner entry agree
with those of the matrix without it to 10^{-14}, the size of the rounding errors of the computation."""

import math

import numpy as np

from _ept import jordan, smin
from mhb.figlib import WIDE, figure

N = 16
J = jordan(N)
JE = J.copy()
JE[N - 1, 0] = 1e-16
EV = np.linalg.eigvals(JE)
assert np.all(np.abs(np.abs(EV) - 0.1) < 1e-12)
ANG = np.sort(np.mod(np.angle(EV), 2 * math.pi) / (2 * math.pi / N))
assert np.all(np.abs(ANG - np.arange(N)) < 1e-9)
assert abs(smin(J, 0.1) - 0.99e-16) < 1e-19
T = 2 * np.eye(N) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
TE = T.copy()
TE[N - 1, 0] += 1e-16
assert np.abs(np.sort(np.linalg.eigvals(TE).real) - np.linalg.eigvalsh(T)).max() < 1e-14

ALT = ("The complex plane near 0, from -0.15 to 0.15 in both directions. The eigenvalue 0 of the Jordan block is a "
       "black dot at the origin. Sixteen accent dots, the eigenvalues of the block with 10^{-16} in its corner, sit "
       "evenly on a dashed circle of radius 0.1 about the origin.")


@figure("c3-ept-opening", size=(WIDE, 2.2), alt=ALT)
def opening(c):
    c.axes(-0.15, 0.15, -0.14, 0.14, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
           xticks=[], yticks=[], origin=(0, 0), zero="", grid=False, over=0.02)
    c.circle((0, 0), 0.1, color="muted", width=0.6, dash="dashed")
    for z in EV:
        c.point((z.real, z.imag), r=1.4, color="accent")
    c.point((0, 0), r=1.4, color="ink")
    c.label((0.0707, 0.0707), r"\lvert z \rvert = 0.1", pos="above right", size="footnotesize", gap=4)
