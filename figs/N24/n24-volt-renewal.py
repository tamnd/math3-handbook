"""N24, Chapter 1, fig:volt-renewal. The renewal density h for three life laws with the mean 2.

The life is a sum of n independent exponential times with the rate n/2, for n = 1, 2 and 12. Its density is f_n, and
h(t) = (c/n) sum_j w_j exp(ct(w_j - 1)) with c = n/2 and the n-th roots of unity w_j. The program checks the equation
h = f + f * h with Simpson's rule, and that all three functions are close to 1/2 at t = 40.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(n, t):
    c = n / 2
    return c ** n * t ** (n - 1) * math.exp(-c * t) / math.factorial(n - 1)


def h(n, t):
    c = n / 2
    roots = [cmath.exp(2j * math.pi * j / n) for j in range(n)]
    return (c / n * sum(w * cmath.exp(c * t * (w - 1)) for w in roots)).real


def simpson(g, b, n=1200):
    d = b / n
    return d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(i * d) for i in range(n + 1))


for _n in (1, 2, 12):
    for _t in (0.7, 2.0, 5.0):
        assert abs(h(_n, _t) - f(_n, _t) - simpson(lambda s: f(_n, _t - s) * h(_n, s), _t)) < 1e-6
    assert abs(h(_n, 40) - 0.5) < 1e-3

ALT = ("Three curves for times from 0 to 12 and a dashed line at the height 1/2. For n = 1 the function is the constant one "
       "half. For n = 2 it rises from 0 to one half without a wave. For n = 12 it is almost 0 at first, has a peak of about "
       "0.7 near the time 2, and then goes around the line one half in waves that become smaller.")


@figure("n24-volt-renewal", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def renewal(c):
    c.axes(0, 12.4, 0, 0.8, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.5], yticklabels=[r"\frac12"],
           over=0.04)
    c.segment((0, 0.5), (12.2, 0.5), color="series3", width=1.2, dash="dashed")
    c.function(lambda t: h(2, t), 0, 12, n=300, color="series1", width=1.2)
    c.function(lambda t: h(12, t), 0, 12, n=500, color="series2", width=1.3)
    c.label((7.0, 0.5), "n = 1", pos="above", size="scriptsize", color="series3", gap=6)
    c.label((0.7, 0.57), "n = 2", pos="center", size="scriptsize", color="series1")
    c.label((2.4, 0.67), "n = 12", pos="right", size="scriptsize", color="series2", gap=4)
