"""P3, Chapter 11, fig:mconv-branching. W_n = Z_n / m^n for twenty branching processes.

numpy seed 6 runs twenty processes from Z_0 = 1 for 30 generations, with the offspring law p_0 = p_1 = 1/4 and
p_2 = 1/2, of mean m = 5/4. Each generation draws the numbers of parents with 0, 1 and 2 children from a
multinomial law. The program checks that between 4 and 16 of the twenty runs die out.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)
N, M = 30, 1.25
W = np.zeros((20, N + 1))
for i in range(20):
    z = 1
    for n in range(N + 1):
        W[i, n] = z / M ** n
        if n < N and z > 0:
            c = rng.multinomial(z, [0.25, 0.25, 0.5])
            z = int(c[1] + 2 * c[2])
DEAD = int((W[:, -1] == 0).sum())
assert 4 <= DEAD <= 16
TOP = float(np.ceil(W.max()))

ALT = ("Twenty curves that start at 1. About half of them drop to 0 in the first generations and stay there. The "
       "others wander at first and then level off at different heights between about 0.1 and 5.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mconv-branching", size=(FULL, 2.0), aspect="auto", alt=ALT)
def branching(a):
    a.axes(0, N, 0, TOP, xlabel="n", ylabel="W_n", xticks=[5, 10, 15, 20, 25, 30], over=0.6)
    for i in range(20):
        a.curve([(n, float(W[i, n])) for n in range(N + 1)], color=SER[i % 5], width=0.6)
