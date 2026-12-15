"""P1, Chapter 10, fig:lln-chernoff. Bounds for P(S_n >= 0.6 n), S_n the number of heads in n fair tosses.

On a log scale against n from 10 to 1000: the exact binomial tail (dots, every 20th n), Chernoff's bound
exp(-n D(0.6 || 0.5)) with D(0.6 || 0.5) = 0.6 ln 1.2 + 0.4 ln 0.8, Hoeffding's bound exp(-2 n 0.01) and
Chebyshev's bound 25 / n for P(|S_n / n - 1/2| >= 0.1), cut at 1. The program checks the numbers of
sec:lln-exponential-bounds: the exact values 0.377, 0.0284 and 1.36e-10 at n = 10, 100, 1000, the Chernoff bounds
0.818, 0.134 and 1.80e-9, and that exact <= Chernoff <= Hoeffding at each n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

D = 0.6 * math.log(1.2) + 0.4 * math.log(0.8)


def exact(n):
    k0 = math.ceil(0.6 * n - 1e-9)
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) - n * math.log(2))
               for k in range(k0, n + 1))


NS = list(range(10, 1001, 10))
EX = {n: exact(n) for n in NS}
assert abs(EX[10] - 0.377) < 5e-4 and abs(EX[100] - 0.0284) < 5e-5 and abs(EX[1000] / 1.364e-10 - 1) < 0.01
assert abs(math.exp(-10 * D) - 0.8176) < 1e-3 and abs(math.exp(-100 * D) - 0.1335) < 1e-3
assert abs(math.exp(-1000 * D) / 1.80e-9 - 1) < 0.01
assert all(EX[n] <= math.exp(-n * D) <= math.exp(-0.02 * n) for n in NS)

ALT = ("Four curves on a logarithmic scale against n from 10 to 1000. A row of dots, the exact probability, falls "
       "along a straight line to about 10 to the minus 10. A solid line just above it is Chernoff's bound, and a "
       "dashed line a little higher is Hoeffding's bound. A grey curve, Chebyshev's bound, falls slowly and stays "
       "near 0.03 at the right end.")


@figure("p1-chebyshev-vs-chernoff", size=(FULL, 2.4), aspect="auto", alt=ALT)
def chernoff(a):
    a.axes(0, 1000, -10, 0, xlabel="n", ylabel="", xticks=[200, 400, 600, 800, 1000], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0, -10), zero="")
    a.function(lambda x: min(0.0, math.log10(25 / x)), 10, 1000, color="muted", width=style.VECTOR)
    a.function(lambda x: -0.02 * x / math.log(10), 10, 1000, color="ink", width=style.VECTOR, dash="dashed")
    a.function(lambda x: -D * x / math.log(10), 10, 1000, color="ink", width=style.VECTOR)
    for n in NS[1::2]:
        a.point((n, math.log10(EX[n])), color="accent", r=1.1)
    a.label((1000, math.log10(25 / 1000)), r"\text{Chebyshev}", pos="above left", size="scriptsize", color="muted")
    a.label((560, -0.02 * 560 / math.log(10)), r"\text{Chernoff and Hoeffding}", pos="above right", size="scriptsize")
    a.label((300, math.log10(EX[300])), r"\text{exact}", pos="below left", size="scriptsize", color="accent")
