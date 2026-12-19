"""C1, Chapter 8, fig:itm-sor-omega. The spectral radius of SOR against omega on the model problem, h = 1/16.

The curve is Young's formula: with mu = cos(pi h), rho = ((omega mu + sqrt(omega^2 mu^2 - 4(omega - 1)))/2)^2 for
omega up to omega_opt = 2/(1 + sin(pi h)) and rho = omega - 1 after it. The points are the largest absolute
eigenvalues of the SOR matrix of the 2D grid with m = 15, computed with numpy for omega = 0.2, 0.4, ..., 1.8, 1.9
(not at omega_opt, where the matrix has a Jordan block). The program checks that they agree with the curve to
1e-6, and that omega_opt is about 1.67 with rho about 0.67."""

import math

import numpy as np

from _itm import optimal_omega, sor_matrix, young_radius
from mhb.figlib import WIDE, figure

M = 15
H = 1 / (M + 1)
MU = math.cos(math.pi * H)
W0 = optimal_omega(M)
assert abs(W0 - 1.67) < 0.01 and abs(young_radius(MU, W0) - 0.6735) < 1e-3
WS = [0.2 * k for k in range(1, 10)] + [1.9]
PTS = []
for w in WS:
    r = max(abs(np.linalg.eigvals(sor_matrix(M, w))))
    assert abs(r - young_radius(MU, w)) < 1e-6, (w, r, young_radius(MU, w))
    PTS.append((w, r))

ALT = ("A plot of the spectral radius of SOR against omega from 0 to 2. The curve starts at 1 for omega = 0, "
       "falls slowly at first and then steeply to a sharp minimum of about 0.67 at omega about 1.67, and then "
       "rises along the straight line omega - 1 to 1 at omega = 2. Dots on the curve are computed eigenvalues. A "
       "dashed vertical line marks the optimal omega, and the Gauss-Seidel value at omega = 1 is about 0.96.")


@figure("c1-itm-sor-omega", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def sor_omega(c):
    c.axes(0, 2.05, 0, 1.08, xlabel="\\omega", ylabel="\\rho", xticks=[0, 0.5, 1, 1.5, 2],
           yticks=[0, 0.5, 1], xticklabels=["0", "0.5", "1", "1.5", "2"], yticklabels=["0", "0.5", "1"],
           origin=(0, 0), zero="", grid=True, over=0.05)
    ws = [0.001 + 1.998 * t / 600 for t in range(601)]
    c.polyline([(w, young_radius(MU, w)) for w in ws], color="ink", width=1.0)
    for p in PTS:
        c.point(p, r=1.6, color="ink")
    c.segment((W0, 0), (W0, W0 - 1), color="accent", width=0.7, dash="dashed")
    c.point((W0, W0 - 1), r=2.0, color="accent")
    c.label((W0, 0.06), "\\omega_{\\mathrm{opt}}", pos="left", color="accent", size="footnotesize", gap=3)
    c.point((1, young_radius(MU, 1)), r=2.0, color="ink", hollow=True)
    c.label((1, young_radius(MU, 1)), "Gauss-Seidel", pos="below left", math=False, size="footnotesize", gap=3)
