"""C3, Chapter 10, fig:arn-arnoldi-shape. The shapes in the Arnoldi relation A V_k = V_{k+1} H~_k for k = 4: the
n by n matrix A, the n by k matrix V_k, the n by (k + 1) matrix V_{k+1} and the (k + 1) by k Hessenberg matrix
H~_k, whose last row has the one entry h_{k+1,k}.

The pattern of the small matrix is that of a real run: the program runs four Arnoldi steps on a 10 by 10 matrix
with entries from the linear congruential generator and checks that the entries below the first subdiagonal are 0 and the others are not."""

import numpy as np

from _arn import arnoldi, lcg
from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

K, N = 4, 10
B = lcg(100).reshape(10, 10)
_, H = arnoldi(lambda x: B @ x, lcg(10, 2), K)
NZ = [[abs(H[i, j]) > 1e-12 for j in range(K)] for i in range(K + 1)]
assert all(NZ[i][j] == (i <= j + 1) for i in range(K + 1) for j in range(K))

ALT = ("Block shapes of the Arnoldi relation. A tall square A times a tall thin block V_k with four columns equals "
       "a tall block V_{k+1} with five columns times a small matrix H~_k of five rows and four columns. In the "
       "small matrix the cells on and above the first subdiagonal are shaded and the cells below are white, so "
       "the last row has one shaded cell, h_{k+1,k}.")


def block(c, x, w, h, label, top=N, fill="accent"):
    c.polygon([(x, top - h), (x + w, top - h), (x + w, top), (x, top)], fill=tint(fill, 0.75), color="ink",
              width=0.5)
    c.label((x + w / 2, top - h), label, pos="below", size="small", gap=3)


@figure("c3-arn-arnoldi-shape", size=(WIDE, 1.9), alt=ALT)
def shape(c):
    block(c, 0, N, N, "A", fill="muted")
    block(c, N + 0.6, K, N, "V_k")
    c.label((N + K + 1.7, N / 2), "=", pos="center", size="large")
    block(c, N + K + 2.8, K + 1, N, "V_{k+1}")
    x0 = N + 2 * K + 4.4
    for i in range(K + 1):
        for j in range(K):
            y = N - i
            c.polygon([(x0 + j, y - 1), (x0 + j + 1, y - 1), (x0 + j + 1, y), (x0 + j, y)],
                      fill=tint("accent", 0.45) if NZ[i][j] else None, color="muted", width=0.3)
    c.polygon([(x0, N - K - 1), (x0 + K, N - K - 1), (x0 + K, N), (x0, N)], color="ink", width=0.5)
    c.label((x0 + K / 2, N - K - 1), r"\tilde H_k", pos="below", size="small", gap=3)
    c.label((x0 + K - 0.5, N - K - 0.5), r"h_{k+1,k}", pos="right", size="footnotesize", gap=6)
