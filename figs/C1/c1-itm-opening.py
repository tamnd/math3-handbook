"""C1, Chapter 8, fig:itm-opening. Four iterative methods on the model problem with 64 x 64 unknowns.

The program solves the five-point system with f = 1 (b = ones) by the Python copies of the Go functions Jacobi,
GaussSeidel, SOR (with the optimal omega = 2/(1 + sin(pi h))) and CG, for 300 steps, and plots the relative
residual. It checks that CG reaches 1e-8 in 115 to 125 steps and SOR in 240 to 255 (the Go programs take 119 and
248), and that after 300 steps
Jacobi is still above 0.5 and Gauss-Seidel above 0.3, and that the CG residual rises above 1 at some step."""

import math

from _c1 import logaxes
from _itm import apply, cg, jacobi, ones, optimal_omega, sor
from mhb.figlib import WIDE, figure

M, K = 64, 300
B = ones(M)
RES = {
    "Jacobi": jacobi(B, M, K)[1],
    "Gauss-Seidel": sor(B, M, 1.0, K)[1],
    "SOR": sor(B, M, optimal_omega(M), K)[1],
    "CG": cg(lambda x: apply(x, M), B, K)[1],
}


def first(res, tol):
    return next(k for k, v in enumerate(res) if v <= tol)


assert 115 <= first(RES["CG"], 1e-8) <= 125, first(RES["CG"], 1e-8)
assert 240 <= first(RES["SOR"], 1e-8) <= 255, first(RES["SOR"], 1e-8)
assert RES["Jacobi"][K] > 0.5 and RES["Gauss-Seidel"][K] > 0.3
assert max(RES["CG"]) > 1

ALT = ("A plot of the relative residual against the step, 0 to 300, on a scale of powers of ten from 1 down to "
       "10^-12. The Jacobi and the Gauss-Seidel curves are nearly flat and end near 0.6 and 0.4. The SOR curve falls "
       "steadily and passes 10^-8 near step 250. The conjugate gradient curve, in the accent colour, first rises a "
       "little above 1, then falls fastest and passes 10^-8 near step 120.")


@figure("c1-itm-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    logaxes(c, 0, K, -12, 0.5, xlabel="k", xticks=[0, 100, 200, 300], yticks=[-12, -8, -4, 0], xlog=False,
            xticklabels=["0", "100", "200", "300"], over=0.2)
    style = {"Jacobi": ("muted", 0.9), "Gauss-Seidel": ("ink", 0.6), "SOR": ("ink", 1.0), "CG": ("accent", 1.1)}
    for name, res in RES.items():
        col, w = style[name]
        pts = [(k, math.log10(v)) for k, v in enumerate(res) if v > 1e-12]
        c.polyline(pts, color=col, width=w)
    c.label((230, math.log10(RES["Jacobi"][230])), "Jacobi", pos="above", math=False, size="footnotesize",
            color="muted")
    c.label((230, math.log10(RES["Gauss-Seidel"][230])), "Gauss-Seidel", pos="below", math=False,
            size="footnotesize")
    c.label((175, math.log10(RES["SOR"][175])), "SOR", pos="right", math=False, size="footnotesize", gap=5, halo=True)
    c.label((80, math.log10(RES["CG"][80])), "CG", pos="left", math=False, size="footnotesize", color="accent", gap=5)
