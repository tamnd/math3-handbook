"""P2, Chapter 6, fig:hyt-t-power (05-hyt-t-tests.md). The power of the two-sided t test of size 0.05.

The statistic is (Z + d sqrt(n)) / sqrt(V/k) with V chi-squared with k = n - 1 degrees of freedom, so the power is the
integral of P(|Z + delta| > c sqrt(v/k)) against the density of V (the noncentral t law), by Simpson's rule. The
points c = t_{k, 0.025} are checked by integrating the t density. The program asserts the powers 0.803 (n = 10,
d = 1) and 0.565 (n = 20, d = 0.5), the values of the Go test.
"""

import math

from mhb.figlib import FULL, figure, style

CRIT = {5: 2.7764451, 10: 2.2621572, 20: 2.0930241, 40: 2.0226910}


def simpson(f, a, b, m=2000):
    h = (b - a) / m
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, m))
    return s * h / 3


def tdens(x, k):
    return math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2)) / math.sqrt(k * math.pi) * (1 + x * x / k) ** (-(k + 1) / 2)


for n, c in CRIT.items():
    assert abs(simpson(lambda x: tdens(x, n - 1), 0, c) - 0.475) < 1e-5


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def chidens(v, k):
    if v <= 0:
        return 0.0
    return math.exp((k / 2 - 1) * math.log(v) - v / 2 - (k / 2) * math.log(2) - math.lgamma(k / 2))


def power(d, n):
    k, c, delta = n - 1, CRIT[n], d * math.sqrt(n)

    def g(v):
        h = c * math.sqrt(v / k)
        return (1 - Phi(h - delta) + Phi(-h - delta)) * chidens(v, k)
    return simpson(g, 0, k + 40 * math.sqrt(2 * k) + 40, 1200)


assert round(power(1, 10), 3) == 0.803 and round(power(0.5, 20), 3) == 0.565
assert abs(power(0, 10) - 0.05) < 1e-3

ALT = ("Four power curves against the effect size d from 0 to 1.5, for n = 5, 10, 20 and 40. All start at 0.05. The "
       "curve for n = 40 reaches 0.87 at d = 0.5; the curve for n = 5 reaches only about 0.4 at d = 1.")


@figure("p2-hyt-t-power", size=(FULL, 2.2), aspect="auto", alt=ALT)
def t_power(a):
    a.axes(0, 1.5, 0, 1, xlabel="d", ylabel="", xticks=[0, 0.5, 1, 1.5], yticks=[0.05, 0.5, 0.8, 1], zero="0",
           over=0.06)
    a.segment((0, 0.8), (1.5, 0.8), color="muted", width=style.CONSTR, dash="dashed")
    for i, n in enumerate((5, 10, 20, 40)):
        col = f"series{i + 1}"
        pts = [(j * 0.025, power(j * 0.025, n)) for j in range(61)]
        a.path(pts, color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        y = 0.42 - 0.1 * i
        a.segment((1.08, y), (1.2, y), color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        a.label((1.22, y), f"n = {n}", pos="right", size="footnotesize", color=col)
