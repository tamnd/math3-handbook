"""A2, Chapter 13, fig:man-interlacing. The eigenvalues of the leading submatrices interlace.

A is the symmetric 5 x 5 matrix below, and A_k is its leading k x k submatrix, the rows and columns 1 to k. Row k of
the figure shows the k eigenvalues of A_k as dots. By Cauchy's interlacing theorem, between two neighbouring
eigenvalues of A_k lies an eigenvalue of A_{k-1}: each dotted line from a dot of row k - 1 lands in a gap between
two neighbouring dots of row k. The program checks the inequalities for k = 2, ..., 5.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

A = np.array([[2, 1, 0, 1, 0], [1, 3, 1, 0, 1], [0, 1, 1, 2, 0], [1, 0, 2, 4, 1], [0, 1, 0, 1, 2]], float)
EIG = [np.linalg.eigvalsh(A[:k, :k])[::-1] for k in range(1, 6)]
for k in range(1, 5):
    big, small = EIG[k], EIG[k - 1]
    assert all(big[i] >= small[i] >= big[i + 1] for i in range(k))
assert abs(EIG[4][0] - 5.794) < 1e-3 and abs(EIG[4][4] + 0.689) < 1e-3

ALT = ("Five horizontal rows of dots over a real axis from -1 to 6, labelled A_1 at the top to A_5 at the bottom. "
       "Row k has k dots. Thin vertical lines drop from each dot to the row below, and each dot of a row lies between "
       "two neighbouring dots of the row below it.")


@figure("a2-man-interlacing", size=(FULL, 2.2), aspect="auto", alt=ALT)
def interlacing(c):
    c.axes(-1.2, 6.4, 0.4, 5.6, xlabel=r"\lambda", ylabel="", xticks=[-1, 0, 1, 2, 3, 4, 5, 6], yticks=[],
           origin=(-1.2, 0.4), zero="")
    for k in range(1, 6):
        y = 6 - k
        c.segment((-1.2, y), (6.4, y), color=tint("muted", 0.6), width=style.CTRL)
        c.label((-1.2, y), f"A_{k}", pos="left", size="footnotesize")
        if k < 5:
            for z in EIG[k - 1]:
                c.segment((z, y), (z, y - 1), color="muted", width=style.CTRL, dash="dotted")
        for z in EIG[k - 1]:
            c.point((z, y), color="accent", r=1.9)
