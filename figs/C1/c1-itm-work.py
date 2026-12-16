"""C1, Chapter 8, fig:itm-work. The work to reach the relative residual 1e-8 on the model problem, against n = m^2.

Work is counted in flops: steps times the flops of one step, from the loops of the Go functions. A Jacobi or
Gauss-Seidel step costs about 6n flops, an SOR step 8n, a CG step 16n (the product with A, two inner products and
three vector updates) and an IC(0) step 26n (the CG step and two triangular solves of about 5n each). The steps of
SOR, CG and IC(0) are measured with the Python copies of the Go functions for m = 16, 32, 64, 128; the steps of Jacobi and Gauss-Seidel, which run into the tens of thousands, are the predicted
counts ln(1e8)/(-ln rho) with rho = cos(pi h) and cos^2(pi h). The band Cholesky factorization of Chapter 7, with
bandwidth m, costs about n m^2 = n^2 flops and its solve 4nm. The program checks that the measured SOR counts are
within a factor 1.4 of the prediction ln(1e8)/(-ln(omega - 1)), and that between the two largest grids the work
of Jacobi and of Cholesky grows like n^2 and that of CG like n^1.5 (exponents within 0.1)."""

import math

from _itm import apply, cg, ic0, ones, optimal_omega, sor
from _c1 import logaxes
from mhb.figlib import WIDE, figure

MS = [16, 32, 64, 128]
WORK = {k: [] for k in ("Jacobi", "Gauss-Seidel", "SOR", "CG", "IC(0)", "Cholesky")}
LN = math.log(1e8)
for m in MS:
    n, h = m * m, 1 / (m + 1)
    b = ones(m)
    A = lambda x, m=m: apply(x, m)  # noqa: E731
    WORK["Jacobi"].append(6 * n * LN / -math.log(math.cos(math.pi * h)))
    WORK["Gauss-Seidel"].append(6 * n * LN / -math.log(math.cos(math.pi * h) ** 2))
    w = optimal_omega(m)
    k = len(sor(b, m, w, 2000, tol=1e-8)[1]) - 1
    pred = LN / -math.log(w - 1)
    assert pred / 1.4 < k < pred * 1.4, (m, k, pred)
    WORK["SOR"].append(8 * n * k)
    WORK["CG"].append(16 * n * (len(cg(A, b, 2000, tol=1e-8)[1]) - 1))
    WORK["IC(0)"].append(26 * n * (len(cg(A, b, 2000, tol=1e-8, M=ic0(m))[1]) - 1))
    WORK["Cholesky"].append(n * m * m + 4 * n * m)


def expo(k):
    w = WORK[k]
    return math.log(w[-1] / w[-2]) / math.log(4)


assert abs(expo("Jacobi") - 2) < 0.1 and abs(expo("Cholesky") - 2) < 0.1 and abs(expo("CG") - 1.5) < 0.1
assert abs(expo("SOR") - 1.5) < 0.1 and 0.8 < WORK["SOR"][-1] / WORK["CG"][-1] < 1.25

ALT = ("A plot on log scales of flops against the number of unknowns n, from 256 to 16384. Six lines. Jacobi "
       "and Gauss-Seidel are the highest, with slope 2, Gauss-Seidel a factor 2 below Jacobi. The band Cholesky "
       "line also has slope 2 and starts lowest, but at n = 16384 it is about four times above the three lines of "
       "slope 1.5: optimal SOR and CG, which nearly coincide, and IC(0) preconditioned CG, a little lower.")


@figure("c1-itm-work", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def work(c):
    xs = [math.log10(m * m) for m in MS]
    logaxes(c, 2.3, 4.25, 4, 10.3, xlabel="n", ylabel="W", xticks=[3, 4], yticks=[4, 6, 8, 10], over=0.1)
    style = {"Jacobi": ("muted", 0.8, "solid"), "Gauss-Seidel": ("muted", 0.8, "dashed"),
             "Cholesky": ("ink", 1.0, "solid"), "SOR": ("ink", 0.8, "dashed"), "CG": ("accent", 1.0, "solid"),
             "IC(0)": ("accent", 0.8, "dashed")}
    for k, w in WORK.items():
        col, wd, dash = style[k]
        pts = [(x, math.log10(v)) for x, v in zip(xs, w)]
        c.polyline(pts, color=col, width=wd, dash=dash)
        for p in pts:
            c.point(p, r=1.3, color=col)
    ends = sorted(((math.log10(WORK[k][-1]), k) for k in WORK), reverse=True)
    y = 99.0
    for v, k in ends:
        y = min(v, y - 0.42)
        c.label((xs[-1] + 0.04, y), "IC(0) CG" if k == "IC(0)" else k, pos="right", math=False, size="footnotesize",
                color=style[k][0], gap=1)
