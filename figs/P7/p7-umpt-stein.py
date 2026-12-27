"""P7, Chapter 4, fig:umpt-stein. The number -ln(beta_n(0.05))/n for n tosses of a coin, with the chance 0.5 under P and 0.6
under Q, from the exact binomial laws. The program checks four values and the limit, the relative entropy.
"""

import math

from mhb.figlib import WIDE, figure


def law(n, p):
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p)
                     + (n - k) * math.log(1 - p)) for k in range(n + 1)]


def second_error(n, alpha=0.05):
    """The least second error: reject for many heads, with a draw at the cut."""
    p, q = law(n, 0.5), law(n, 0.6)
    left, k = alpha, n
    while p[k] <= left:
        left -= p[k]
        k -= 1
    return math.fsum(q[:k]) + (1 - left / p[k]) * q[k]


def rate(n):
    return -math.log(second_error(n)) / n


D = 0.5 * math.log(0.5 / 0.6) + 0.5 * math.log(0.5 / 0.4)
assert abs(D - 0.0204) < 5e-5 and abs(second_error(100) - 0.359) < 5e-4
for n, v in ((100, 0.0103), (500, 0.0124), (2000, 0.0151)):
    assert abs(rate(n) - v) < 5e-5

NS = list(range(25, 2001, 25))
RATES = [rate(n) for n in NS]
assert all(r < D for r in RATES) and abs(RATES[0] - 0.012) < 5e-4 and NS[RATES.index(min(RATES))] == 100

ALT = ("Points for n from 25 to 2000 in steps of 25. They fall from 0.012 to 0.010 near n = 100, then rise slowly to 0.015 "
       "at n = 2000, still below a horizontal line at the height 0.0204.")


@figure("p7-umpt-stein", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def stein(c):
    c.axes(0, 2050, 0, 0.023, xlabel="n", ylabel="", xticks=[500, 1000, 2000], yticks=[0.01, 0.02], over=0.001)
    c.segment((0, D), (2050, D), color="ink", width=0.9)
    c.scatter(list(zip(NS, RATES)), color="accent", r=1.1)
    c.label((1500, D), "D(P \\Vert Q)", pos="above", size="footnotesize")
