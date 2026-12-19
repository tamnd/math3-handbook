"""P3, Chapter 9, fig:cexp-opening. The averages of X(w) = w + sin(4 pi w)/2 on the dyadic intervals of [0, 1).

The average on [a, b) is (F(b) - F(a))/(b - a) with the antiderivative F(w) = w^2/2 - cos(4 pi w)/(8 pi). The root
mean square error of the averages on 2^k intervals is sqrt(E[X^2] - sum 2^{-k} avg_j^2), with
E[X^2] = 1/3 + 1/8 - 1/(4 pi). Panel (a) draws X and its averages for k = 1, 3, 5. Panel (b) draws log10 of the error
for k = 0, ..., 10 and the line 1.3146 * 2^{-k}. The program checks the values of the table in the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def X(w):
    return w + 0.5 * math.sin(4 * math.pi * w)


def F(w):
    return w * w / 2 - math.cos(4 * math.pi * w) / (8 * math.pi)


def averages(k):
    n = 2 ** k
    return [(F((j + 1) / n) - F(j / n)) * n for j in range(n)]


EX2 = 1 / 3 + 1 / 8 - 1 / (4 * math.pi)


def error(k):
    return math.sqrt(EX2 - sum(v * v for v in averages(k)) / 2 ** k)


TABLE = {0: 0.358825, 1: 0.257402, 2: 0.169962, 3: 0.158053, 4: 0.081366, 5: 0.040982, 6: 0.020529, 8: 0.005135,
         10: 0.001284}
for k, v in TABLE.items():
    assert abs(error(k) - v) < 2e-6, (k, error(k))
C = math.sqrt(1 + 2 * math.pi ** 2) / math.sqrt(12)
assert abs(C - 1.314636) < 1e-6 and abs(error(10) * 2 ** 10 / C - 1) < 1e-3
assert np.allclose(averages(1), [0.25, 0.75])

ALT = ("Two panels. (a) A wavy curve that rises from 0 to 1 with two bumps, and three step functions that follow it "
       "more and more closely, with 2, 8 and 32 steps. (b) Dots for the error on a log scale, falling from about 0.36 "
       "at k = 0 to about 0.001 at k = 10, close to a straight dashed line from k = 4 on.")

COLORS = {1: "series1", 3: "series2", 5: "series3"}


@figure("p3-cexp-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 1, -0.25, 1.3, xlabel=r"\omega", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1],
           over=0.1)
    a.function(X, 0, 1, n=400, color="muted", width=0.6)
    for k, col in COLORS.items():
        n = 2 ** k
        for j, v in enumerate(averages(k)):
            a.segment((j / n, v), ((j + 1) / n, v), color=col, width=1.0)
    a.label((0.13, 0.25), "k = 1", pos="below", size="footnotesize", color="series1")
    a.label((0.69, 1.0), "k = 3", pos="above right", size="footnotesize", color="series2")
    a.label((0.9, 1.12), "k = 5", pos="above", size="footnotesize", color="series3")
    a.caption = r"$X$ and its averages for $k = 1, 3, 5$"
    b.axes(0, 10.5, -3.3, 0, xlabel="k", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0, -3.3), over=0.3, zero="")
    b.curve([(k, math.log10(C * 2.0 ** -k)) for k in (2, 10.5)], color="series2", width=0.8, dash="dashed")
    for k in range(11):
        b.point((k, math.log10(error(k))), color="series1", r=1.6)
    b.label((7, math.log10(C * 2.0 ** -7)), r"1.3146 \cdot 2^{-k}", pos="above right", size="footnotesize",
            color="series2")
    b.caption = r"the error against $k$"
