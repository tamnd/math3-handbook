"""C6, Chapter 9, fig:sprs-stechkin. The error of the best k-term approximation of (1, 1/2, ..., 1/1000) and its bound.

The error is sigma_k = (sum of 1/j^2 for k < j <= 1000)^(1/2), the bound is (1 + 1/2 + ... + 1/1000)/(2 sqrt k). The
program checks the bound for each k and the values 0.30687 and 1.18356 at k = 10.
"""

import math

from mhb.figlib import FULL, figure

N = 1000
ONE = sum(1 / j for j in range(1, N + 1))


def error(k):
    return math.sqrt(sum(1 / j ** 2 for j in range(k + 1, N + 1)))


def bound(k):
    return ONE / (2 * math.sqrt(k))


assert all(error(k) <= bound(k) for k in range(1, N))
assert round(error(10), 5) == 0.30687 and round(bound(10), 5) == 1.18356
KS = [1, 2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 320, 400, 500]

ALT = ("Two falling curves against k from 1 to 500, both axes logarithmic. The upper one is the bound, a straight line "
       "from 3.7 to 0.17. The lower one is the error, from 0.8 to 0.03. The points at k = 10 are marked at 1.18 and "
       "0.31.")


@figure("c6-sprs-stechkin", size=(FULL * 0.62, 2.0), aspect="auto", alt=ALT)
def stechkin(a):
    log = math.log10
    a.axes(0, 2.75, -1.6, 0.7, xlabel="k", ylabel="", xticks=[0, 1, 2], yticks=[-1, 0], origin=(0, -1.6), over=0.1,
           xticklabels=["1", "10", "100"], yticklabels=["0.1", "1"])
    a.curve([(log(k), log(bound(k))) for k in KS], color="ink", width=0.8, dash="dashed")
    a.curve([(log(k), log(error(k))) for k in KS], color="accent")
    a.point((1, log(error(10))), color="accent")
    a.point((1, log(bound(10))))
    a.label((1.05, log(bound(10))), r"\lVert x\rVert_1/(2\sqrt{k})", pos="above right", size="scriptsize")
    a.label((1.0, log(error(10))), r"\sigma_k(x)", pos="below left", size="scriptsize", color="accent")
