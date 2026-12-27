"""N24, Chapter 3, fig:hske-weyl. The products of the eigenvalues and of the singular values of one matrix.

The matrix has 8 rows and the entries 1/j for i <= j, else 0. Its eigenvalues are 1/j. The program finds the singular
values and checks Weyl's inequality for each j, the equality for j = 8, and the values of the table.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 8
A = np.array([[1 / j if i <= j else 0.0 for j in range(1, N + 1)] for i in range(1, N + 1)])
S = np.linalg.svd(A, compute_uv=False)
assert np.allclose(S, [1.37978, 0.70577, 0.41104, 0.27008, 0.19091, 0.14094, 0.10640, 0.08013], atol=1e-5)
MU = np.array([1 / math.factorial(j) for j in range(1, N + 1)])
PS = np.cumprod(S)
assert (MU[:-1] < PS[:-1]).all() and abs(MU[-1] / PS[-1] - 1) < 1e-10

ALT = ("Two falling sequences of dots for j from 1 to 8 on a logarithmic scale. The products of the singular values start "
       "at 1.4, and the products of the eigenvalues start at 1 and stay below them. For j = 8 both sequences meet in "
       "one dot near 0.000025.")


@figure("n24-hske-weyl", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def weyl(c):
    c.axes(0, N + 0.3, -5, 0.3, xlabel="j", ylabel="", xticks=list(range(1, N + 1)), yticks=[-4, -2, 0],
           yticklabels=["10^{-4}", "10^{-2}", "1"], over=0.35, zero="", origin=(0, -5))
    for v, col in ((PS, "series2"), (MU, "series1")):
        pts = [(j + 1, math.log10(p)) for j, p in enumerate(v)]
        c.polyline(pts, color=col, width=0.8)
        c.points(pts, color=col, r=1.9)
    c.label((4, math.log10(PS[3])), r"s_1 \cdots s_j", pos="above right", size="footnotesize", color="series2", gap=4)
    c.label((4, math.log10(MU[3])), r"|\mu_1 \cdots \mu_j|", pos="below left", size="footnotesize", color="series1", gap=4)
