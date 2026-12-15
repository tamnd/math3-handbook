"""P1, Chapter 11, fig:clt-continuity-correction. The continuity correction for a binomial probability.

S is binomial(20, 1/2), with the mean 10 and the standard deviation sqrt(5). Each value k is drawn as a box of width 1
over [k - 1/2, k + 1/2] with the height P(S = k), so that its area is the probability. The boxes for k <= 8 are
filled. The curve is the normal density with the same mean and variance, and the tinted area under it is left of 8.5.
The program checks the three numbers of the caption: P(S <= 8) = 0.2517, Phi((8 - 10) / sqrt 5) = 0.1855 and
Phi((8.5 - 10) / sqrt 5) = 0.2512.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, M, S = 20, 10.0, math.sqrt(5)


def pmf(k):
    return math.comb(N, k) / 2 ** N


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def g(x):
    return math.exp(-(x - M) ** 2 / (2 * S * S)) / (S * math.sqrt(2 * math.pi))


assert abs(sum(pmf(k) for k in range(9)) - 0.2517) < 1e-4
assert abs(Phi((8 - M) / S) - 0.1855) < 1e-4
assert abs(Phi((8.5 - M) / S) - 0.2512) < 1e-4

ALT = ("Boxes of width 1 for k from 3 to 17 form a bell shaped histogram centred at 10; the boxes up to 8 are filled "
       "grey. A bell curve runs through the tops of the boxes, and the area under it left of 8.5 is tinted. A dashed "
       "vertical line marks 8, in the middle of the last filled box.")


@figure("p1-continuity-correction", size=(FULL, 2.3), aspect="auto", alt=ALT)
def continuity(a):
    a.axes(2.5, 17.5, 0, 0.19, xlabel="k", ylabel="", xticks=[4, 6, 8, 10, 12, 14, 16], yticks=[0.1],
           origin=(2.5, 0), zero="", over=0.012)
    xs = np.linspace(2.5, 8.5, 200)
    a.region([(2.5, 0)] + [(x, g(x)) for x in xs] + [(8.5, 0)], color="accent", k=0.8)
    for k in range(3, 18):
        box = [(k - 0.5, 0), (k - 0.5, pmf(k)), (k + 0.5, pmf(k)), (k + 0.5, 0)]
        if k <= 8:
            a.region(box, color="muted", k=0.55)
        a.path(box, color="muted", width=style.CONSTR)
    a.function(g, 2.5, 17.5, color="accent", width=style.VECTOR)
    a.segment((8, 0), (8, 0.17), color="ink", width=style.CONSTR, dash="dashed")
    a.segment((8.5, 0), (8.5, 0.17), color="accent", width=style.CONSTR)
    a.label((8, 0.17), "8", pos="above left", size="scriptsize")
    a.label((8.5, 0.17), "8.5", pos="above right", size="scriptsize", color="accent")
