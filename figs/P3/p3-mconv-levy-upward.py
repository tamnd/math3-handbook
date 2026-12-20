"""P3, Chapter 11, fig:mconv-levy-upward. The dyadic averages of f = 1 on [0, 1/3) and 0 on [1/3, 1).

The average of f on [j/2^n, (j+1)/2^n) is the length of its part below 1/3, times 2^n. Panel (a) draws f and its
averages on 4, 16 and 64 intervals. Panel (b) draws E[f(U) | D_n] against n = 0, ..., 20 for twenty uniform points U
from numpy seed 4. The program checks that each path ends at f(U), within 1e-9.
"""

import numpy as np

from mhb.figlib import FULL, figure

THIRD = 1 / 3


def avg(j, n):
    h = 2.0 ** -n
    return min(max(THIRD - j * h, 0), h) / h


rng = np.random.default_rng(4)
U = rng.random(20)
N = 20
PATHS = [[avg(int(u * 2 ** n), n) for n in range(N + 1)] for u in U]
for u, p in zip(U, PATHS):
    assert abs(p[-1] - (1.0 if u < THIRD else 0.0)) < 1e-9

ALT = ("Two panels. (a) A step function that is 1 up to one third and 0 after it, with three staircases of averages "
       "that match it except on one short interval at one third. (b) Twenty paths that start at one third and jump "
       "to 0 or 1 within a few steps, then stay there.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p3-mconv-levy-upward", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def levy_upward(a, b):
    a.axes(0, 1, 0, 1.1, xlabel="u", ylabel="", xticks=[THIRD, 1], xticklabels=["1/3", "1"],
           yticks=[0.5, 1], over=0.08)
    for n, col in ((2, "series2"), (4, "series3"), (6, "series4")):
        for j in range(2 ** n):
            v = avg(j, n)
            if 0 < v < 1:
                a.segment((j / 2 ** n, v), ((j + 1) / 2 ** n, v), color=col, width=1.0)
    a.segment((0, 1), (THIRD, 1), color="series1", width=1.2)
    a.segment((THIRD, 0), (1, 0), color="series1", width=1.2)
    a.label((0.375, 0.38), r"n = 2, 4, 6", pos="above", size="footnotesize", color="series3")
    a.caption = r"$f$ and its averages"
    b.axes(0, N, 0, 1.1, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1], over=0.6)
    for i, p in enumerate(PATHS):
        b.curve([(n, float(p[n])) for n in range(N + 1)], color=SER[i % 5], width=0.6)
    b.caption = r"$\mathbb{E}[f(U) \mid \mathcal{D}_n]$ for twenty points"
