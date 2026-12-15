"""P1, Chapter 13, fig:alias-table. The alias method for the law p = (0.30, 0.25, 0.20, 0.15, 0.10) on 0, ..., 4.

Panel (a): the bars of height 5 p(i), whose mean is 1 (the dashed line). Panel (b): the alias table after the
levelling. Each column has the height 1; its lower part keeps the value i with the probability Prob[i], and its upper
part gives the value Alias[i], written in the part. The program builds the table with the method of Vose, in the same
order as alias-build in examples/P1/sampling, and checks the result the text quotes: Prob = (1, 0.75, 0.5, 0.75, 0.5)
and Alias = (0, 0, 1, 0, 2). It checks that the table gives each value its probability: p(j) = (Prob[j] + the sum of
1 - Prob[i] over the columns i with Alias[i] = j) / 5.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

P = [0.30, 0.25, 0.20, 0.15, 0.10]
N = len(P)
COLORS = ["series1", "series2", "series3", "series4", "series5"]


def vose(p):
    n = len(p)
    h = [n * x for x in p]
    prob, alias = [0.0] * n, [0] * n
    small = [i for i in range(n) if h[i] < 1]
    large = [i for i in range(n) if h[i] >= 1]
    while small and large:
        s, l = small.pop(), large[-1]
        prob[s], alias[s] = h[s], l
        h[l] -= 1 - h[s]
        if h[l] < 1:
            large.pop()
            small.append(l)
    for i in small + large:
        prob[i], alias[i] = 1.0, i
    return prob, alias


PROB, ALIAS = vose(P)
assert np.allclose(PROB, [1, 0.75, 0.5, 0.75, 0.5]) and ALIAS == [0, 0, 1, 0, 2], (PROB, ALIAS)
Q = [PROB[j] + sum(1 - PROB[i] for i in range(N) if ALIAS[i] == j and i != j) for j in range(N)]
assert np.allclose(np.array(Q) / N, P)

ALT = ("Two panels of five columns each. (a) Bars of heights 1.5, 1.25, 1, 0.75 and 0.5 in five colours, with a "
       "dashed line at height 1. (b) Five columns of height 1. Column 0 has one colour; the others have a lower part "
       "in their own colour and an upper part in the colour of the value that fills it, marked 0, 1 or 2.")


@figure("p1-alias-table", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def alias(a, b):
    for c in (a, b):
        c.axes(-0.2, N + 0.1, 0, 1.6, xlabel="", ylabel="", xticks=(), yticks=[0.5, 1, 1.5], origin=(-0.2, 0),
               zero="", over=0.0)
        for i in range(N):
            c.label((i + 0.5, 0), rf"{i}", pos="below", size="footnotesize")
    for i, x in enumerate(P):
        h = N * x
        a.polygon([(i + 0.1, 0), (i + 0.9, 0), (i + 0.9, h), (i + 0.1, h)], fill=COLORS[i], color="ink",
                  width=style.CONSTR)
    a.segment((-0.2, 1), (N + 0.1, 1), color="ink", dash="dashed")
    a.caption = r"heights $5\,p(i)$"
    for i in range(N):
        lo = PROB[i]
        b.polygon([(i + 0.1, 0), (i + 0.9, 0), (i + 0.9, lo), (i + 0.1, lo)], fill=COLORS[i], color="ink",
                  width=style.CONSTR)
        if lo < 1:
            j = ALIAS[i]
            b.polygon([(i + 0.1, lo), (i + 0.9, lo), (i + 0.9, 1), (i + 0.1, 1)], fill=COLORS[j], color="ink",
                      width=style.CONSTR)
            b.label((i + 0.5, (lo + 1) / 2), rf"{j}", pos="center", size="footnotesize", halo=True)
    b.segment((-0.2, 1), (N + 0.1, 1), color="ink", dash="dashed")
    b.caption = "the alias table"
