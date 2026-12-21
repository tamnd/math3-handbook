"""C3, Chapter 12, fig:cgm-chebyshev-scaled. The scaled Chebyshev polynomial
p_k(x) = T_k((b + a - 2x)/(b - a))/T_k((b + a)/(b - a)) on [0, b] for a = 1, b = 10 and k = 3 and 6. Each has
p_k(0) = 1 and the largest value of |p_k| on [a, b] equal to 1/T_k(11/9) = 2/(sigma^k + sigma^-k), sigma =
(sqrt(10) - 1)/(sqrt(10) + 1). The program checks these values, 0.2750 for k = 3 and 0.0393 for k = 6, on a fine
grid of [a, b]."""

import math

from _arn import cheb
from _cgm import bound
from mhb.figlib import WIDE, figure

A, B = 1.0, 10.0
G = (B + A) / (B - A)


def p(k, x):
    return cheb(k, (B + A - 2 * x) / (B - A)) / cheb(k, G)


XS = [A + (B - A) * i / 4000 for i in range(4001)]
M = {k: max(abs(p(k, x)) for x in XS) for k in (3, 6)}
for k in (3, 6):
    assert abs(p(k, 0) - 1) < 1e-14 and abs(M[k] - 1 / cheb(k, G)) < 1e-12 and abs(M[k] - bound(10, k)) < 1e-12
assert round(M[3], 4) == 0.2750 and round(M[6], 4) == 0.0393

ALT = ("Two polynomial curves on x from 0 to 10, both starting at the value 1 at x = 0 and falling steeply to "
       "x = 1. On the interval from 1 to 10 the degree 3 curve swings between about 0.27 and -0.27, touching each "
       "level twice. The degree 6 curve swings between about 0.04 and -0.04 seven times.")


@figure("c3-cgm-chebyshev-scaled", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def scaled(c):
    c.axes(0, 10.4, -0.35, 1.05, xlabel="x", ylabel="", xticks=[0, 1, 3, 10], yticks=[-0.25, 0, 0.25, 0.5, 1],
           grid=True, over=0.25, halo=["x3"])
    for k, col in ((3, "accent"), (6, "ink")):
        c.function(lambda x, k=k: p(k, x), 0, 10, n=600, color=col, width=1.0)
        for s in (1, -1):
            c.segment((A, s * M[k]), (B, s * M[k]), color=col, width=0.5, dash="dashed")
    c.label((7.6, M[3]), "k = 3", pos="above", size="footnotesize", color="accent")
    c.label((3.1, M[6]), "k = 6", pos="above", size="footnotesize", color="ink")
