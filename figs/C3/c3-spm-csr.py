"""C3, Chapter 8, fig:spm-csr. The three arrays of the compressed sparse row form of a 5 by 5 matrix.

The matrix has 13 nonzeros. The program builds RowPtr, Col and Val from the dense matrix row by row, counting from
0, checks RowPtr = (0, 2, 4, 7, 11, 13), and checks that the product with the arrays, which visits each stored entry
once, gives the same y = Ax as the dense product for x = (1, 2, 3, 4, 5)."""

import numpy as np

from mhb.figlib import FULL, figure, tint

A = np.array([[4, 0, 0, 1, 0],
              [2, 5, 0, 0, 0],
              [0, 3, 6, 1, 0],
              [1, 0, 2, 7, 3],
              [0, 9, 0, 0, 8]])
N = 5
VAL, COL, PTR = [], [], [0]
for i in range(N):
    for j in range(N):
        if A[i, j] != 0:
            VAL.append(int(A[i, j]))
            COL.append(j)
    PTR.append(len(VAL))
NNZ = len(VAL)
assert NNZ == 13 and PTR == [0, 2, 4, 7, 11, 13]
X = np.arange(1, N + 1)
Y = [sum(VAL[t] * X[COL[t]] for t in range(PTR[i], PTR[i + 1])) for i in range(N)]
assert Y == list(A @ X)

ALT = ("On the left a 5 by 5 matrix with 13 nonzero entries; the rows are shaded in turn. On the right three rows "
       "of boxes: RowPtr with the 6 numbers 0, 2, 4, 7, 11, 13, and below it Col and Val with 13 boxes each. An "
       "arrow goes from each box of RowPtr to the place in Col where its row starts, and the last one points just "
       "past the end. Braces under Val mark the entries of each row.")

SHADE = ["light", None]


def box(c, x, y, text, fill=None):
    c.path([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=0.4, closed=True, fill=fill)
    c.label((x + 0.5, y + 0.5), text, pos="center", size="footnotesize")


@figure("c3-spm-csr", size=(FULL, 1.9), alt=ALT)
def csr(c):
    for i in range(N):
        f = tint("muted", 0.8) if i % 2 == 0 else None
        for j in range(N):
            box(c, j, N - 1 - i, str(A[i, j]) if A[i, j] else "", fill=f if A[i, j] else None)
        c.label((-0.2, N - 0.5 - i), str(i), pos="left", size="scriptsize", color="muted")
    for j in range(N):
        c.label((j + 0.5, N + 0.1), str(j), pos="above", size="scriptsize", color="muted")
    x0 = 7.5
    rows = [("RowPtr", 3.4, PTR), ("Col", 1.2, COL), ("Val", 0.0, VAL)]
    for name, y, arr in rows:
        c.text((x0 - 0.2, y + 0.5), r"\texttt{" + name + "}", pos="left", size="footnotesize")
        for t, v in enumerate(arr):
            f = None
            if name != "RowPtr":
                i = max(r for r in range(N) if PTR[r] <= t)
                f = tint("muted", 0.8) if i % 2 == 0 else None
            box(c, x0 + t, y, str(v), fill=f)
    for t in range(NNZ):
        c.label((x0 + t + 0.5, 2.2), str(t), pos="above", size="scriptsize", color="muted")
    for r in range(N + 1):
        c.arrow((x0 + r + 0.5, 3.4), (x0 + PTR[r] + 0.08, 2.65), color="accent", width=0.6)
    for i in range(N):
        c.brace((x0 + PTR[i + 1] - 0.05, -0.1), (x0 + PTR[i] + 0.05, -0.1), r"\text{row } " + str(i),
                size="scriptsize", amplitude=3)
