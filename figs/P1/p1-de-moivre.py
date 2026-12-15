"""P1, Chapter 11, fig:clt-de-moivre. Binomial probabilities against the normal density with the same mean and variance.

For S binomial(n, 0.3) with n = 10 and n = 100 the bars are P(S = k), and the curve is the normal density with the mean
np and the variance np(1 - p). The program checks the numbers of the caption: the largest gap between a bar and the
curve, 0.0168 for n = 10 and 0.0018 for n = 100, and the ratio of bar to curve at the mean, 0.969 and 0.997.
"""

import math

from mhb.figlib import FULL, figure, style

P = 0.3


def pmf(n, k):
    return math.comb(n, k) * P ** k * (1 - P) ** (n - k)


def normal(n):
    m, s = n * P, math.sqrt(n * P * (1 - P))
    return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


for n, gap, ratio in ((10, 0.0168, 0.969), (100, 0.0018, 0.997)):
    g = normal(n)
    assert abs(max(abs(pmf(n, k) - g(k)) for k in range(n + 1)) - gap) < 1e-4
    assert abs(pmf(n, round(n * P)) / g(n * P) - ratio) < 1e-3

ALT = ("Two panels. (a) Eleven bars for k from 0 to 10, highest at 3, with a bell curve through their tops that "
       "misses some of them a little. (b) Bars for k from 10 to 50, highest at 30, with a bell curve that passes "
       "through the tops of the bars.")


@figure("p1-de-moivre", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def de_moivre(a, b):
    a.axes(-0.5, 10.5, 0, 0.3, xlabel="k", ylabel="", xticks=[0, 3, 6, 10], yticks=[0.1, 0.2], origin=(-0.5, 0),
           zero="", over=0.02)
    for k in range(11):
        a.segment((k, 0), (k, pmf(10, k)), color="muted", width=4.0)
    a.function(normal(10), -0.5, 10.5, color="accent", width=style.VECTOR)
    a.caption = r"$n = 10$"
    b.axes(10, 50, 0, 0.1, xlabel="k", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[0.05], origin=(10, 0),
           zero="", over=0.007)
    for k in range(10, 51):
        b.segment((k, 0), (k, pmf(100, k)), color="muted", width=1.6)
    b.function(normal(100), 10, 50, color="accent", width=style.VECTOR)
    b.caption = r"$n = 100$"
