"""C1, Chapter 8, fig:itm-spectral-radius. How close the spectral radii of the model problem come to 1.

The program plots 1 - rho against h on log scales for Jacobi (rho = cos(pi h)), Gauss-Seidel (rho = cos^2(pi h))
and SOR with the optimal omega (rho = omega - 1 = (1 - sin(pi h))/(1 + sin(pi h))), for h = 1/4 to 1/1024. The
points are computed: for m = 3, 7 and 15 the program builds the three iteration matrices of the 2D grid with numpy
and takes the largest absolute eigenvalue. They agree with the formulas to 1e-6 for Jacobi and Gauss-Seidel, and
to 1e-2 for SOR, whose matrix at the optimal omega has a Jordan block, so that its computed eigenvalues are less
accurate. The slopes are 2, 2 and 1."""

import math

import numpy as np

from _c1 import logaxes
from _itm import laplacian_matrix, optimal_omega, sor_matrix
from mhb.figlib import WIDE, figure


def formulas(h):
    c = math.cos(math.pi * h)
    return {"Jacobi": c, "Gauss-Seidel": c * c, "SOR": 2 / (1 + math.sin(math.pi * h)) - 1}


PTS = {"Jacobi": [], "Gauss-Seidel": [], "SOR": []}
for m in (3, 7, 15):
    h = 1 / (m + 1)
    A = laplacian_matrix(m)
    J = np.eye(m * m) - A / 4
    got = {"Jacobi": max(abs(np.linalg.eigvals(J))),
           "Gauss-Seidel": max(abs(np.linalg.eigvals(sor_matrix(m, 1.0)))),
           "SOR": max(abs(np.linalg.eigvals(sor_matrix(m, optimal_omega(m)))))}
    f = formulas(h)
    for k in got:
        tol = 1e-2 if k == "SOR" else 1e-6
        assert abs(got[k] - f[k]) < tol, (m, k, got[k], f[k])
        PTS[k].append((math.log10(h), math.log10(1 - got[k])))

HS = [2.0 ** -e for e in np.linspace(2, 10, 60)]

ALT = ("A plot on log scales of one minus the spectral radius against the mesh width h, from 10^-3 to about 0.25. "
       "Three straight lines: the lowest, for Jacobi, has slope 2; the Gauss-Seidel line is parallel to it and a "
       "factor 2 higher; the SOR line, in the accent colour, has slope 1 and lies far above both for small h. "
       "Computed points for h = 1/4, 1/8 and 1/16 lie on the lines.")


@figure("c1-itm-spectral-radius", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def radius(c):
    logaxes(c, -3.1, -0.5, -6, 0.2, xlabel="h", ylabel="1 - \\rho", xticks=[-3, -2, -1], yticks=[-6, -4, -2, 0],
            over=0.12)
    for name, col in (("Jacobi", "muted"), ("Gauss-Seidel", "ink"), ("SOR", "accent")):
        pts = [(math.log10(h), math.log10(1 - formulas(h)[name])) for h in HS]
        c.polyline(pts, color=col, width=0.9)
        for p in PTS[name]:
            c.point(p, r=1.7, color=col)
    h = 10 ** -2.6
    c.label((-2.6, math.log10(1 - formulas(h)["Jacobi"])), "Jacobi", pos="below right", math=False,
            size="footnotesize", color="muted")
    c.label((-2.6, math.log10(1 - formulas(h)["Gauss-Seidel"])), "Gauss-Seidel", pos="above left", math=False,
            size="footnotesize")
    c.label((-2.6, math.log10(1 - formulas(h)["SOR"])), "optimal SOR", pos="above left", math=False,
            size="footnotesize", color="accent")
