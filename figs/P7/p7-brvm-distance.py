"""P7, Chapter 11, fig:brvm-distance. The total variation distance of Beta(a + 0.3 n, b + 0.7 n) and N(0.3, 0.21/n) for n from 10 to
10,000, for (a, b) = (1, 1) and (20, 5). Between the whole numbers of heads the formula of the beta law is used.
"""

import math

from mhb.figlib import WIDE, figure

P, CELLS = 0.3, 20000


def distance(n, a, b):
    a, b, s = a + P * n, b + (1 - P) * n, math.sqrt(P * (1 - P) / n)
    c = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    q = 1 / (s * math.sqrt(2 * math.pi))
    total = (math.erfc(P / s / math.sqrt(2)) + math.erfc((1 - P) / s / math.sqrt(2))) / 2
    for i in range(CELLS):
        x = (i + 0.5) / CELLS
        f = math.exp(c + (a - 1) * math.log(x) + (b - 1) * math.log1p(-x))
        total += abs(f - q * math.exp(-((x - P) / s) ** 2 / 2)) / CELLS
    return total / 2


XS = [1 + 0.1 * i for i in range(31)]
UNIFORM = [(x, math.log10(distance(10 ** x, 1, 1))) for x in XS]
STRONG = [(x, math.log10(distance(10 ** x, 20, 5))) for x in XS]
for i, u, s in ((0, 0.0843, 0.8890), (10, 0.0243, 0.7365), (20, 0.0074, 0.3237), (30, 0.0023, 0.1071)):
    assert abs(10 ** UNIFORM[i][1] - u) < 5.1e-5 and abs(10 ** STRONG[i][1] - s) < 5.1e-5
assert abs(100 * 10 ** UNIFORM[-1][1] - 0.233) < 5e-4

ALT = ("Two curves on logarithmic axes for n from 10 to 10,000. The solid curve falls from 0.084 to 0.0023 and comes close to a dotted line with the slope "
       "minus one half, which lies below it on the right side only by a hair. The dashed curve starts at 0.89, stays high until n is near 100 and "
       "ends at 0.11.")


@figure("p7-brvm-distance", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def distances(c):
    c.axes(1, 4, -3, 0, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], yticks=[-3, -2, -1, 0], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.25, zero="", origin=(1, -3))
    k = math.log10(0.233)
    c.segment((1, k - 0.5), (4, k - 2), color="ink", width=1.1, dash="dotted")
    c.curve(UNIFORM)
    c.curve(STRONG, color="ink", width=0.9, dash="dashed")
