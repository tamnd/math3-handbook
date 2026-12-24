"""N7, Chapter 9, fig:fred-chains. The chains of kernels and ranges in the example of Section 9.4.

On l^2, T x = (x_1 + x_2, x_2 + x_3, x_3, x_4/4, x_5/5, ...), so (I - T) x = (-x_2, -x_3, 0, 3x_4/4, 4x_5/5, ...).
On the first three coordinates I - T is nilpotent of order 3, and on the others it is diagonal and invertible. So
dim N_k = min(k, 3) and the codimension of R_k is min(k, 3). The program checks this on the section of size 10 of
the matrix, where both numbers are 10 minus the rank of (I - T)^k.
"""

import numpy as np

from mhb.figlib import FULL, figure

SIZE = 10
KMAX = 6
T = np.zeros((SIZE, SIZE))
T[0, 0] = T[0, 1] = T[1, 1] = T[1, 2] = T[2, 2] = 1.0
for i in range(3, SIZE):
    T[i, i] = 1 / (i + 1)
U = np.eye(SIZE) - T
DIMS = [SIZE - np.linalg.matrix_rank(np.linalg.matrix_power(U, k)) for k in range(KMAX + 1)]
assert DIMS == [min(k, 3) for k in range(KMAX + 1)]

ALT = ("Two plots over k = 0 to 6, with dots joined by straight lines. Left: the dimension of the kernel N_k of the "
       "k-th power of I - T, with the values 0, 1, 2, 3 and then 3 for all larger k. Right: the codimension of the "
       "range R_k, with the same values. Both stop growing at k = 3.")


def steps(c, col, ylabel, caption):
    c.axes(0, KMAX + 0.3, 0, 3.6, xlabel="k", ylabel="", xticks=list(range(KMAX + 1)), yticks=[1, 2, 3],
           over=0.3, zero="")
    for k in range(KMAX):
        c.segment((k, DIMS[k]), (k + 1, DIMS[k + 1]), color=col, width=1.0)
    for k in range(KMAX + 1):
        c.point((k, DIMS[k]), r=1.6, color=col)
    c.segment((0, 3), (KMAX, 3), color="muted", width=0.5, dash="dashed")
    c.label((0.4, 3.35), ylabel, pos="right", size="scriptsize", color=col)
    c.caption = caption


@figure("n7-fred-chains", size=(FULL, 1.8), panels=2, share=True, aspect="auto", alt=ALT)
def chains(left, right):
    steps(left, "series1", r"\dim N_k", "the kernels")
    steps(right, "series2", r"\operatorname{codim} R_k", "the ranges")
