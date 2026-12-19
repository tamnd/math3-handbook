"""P3, Chapter 8, fig:ldev-opening. The tail p_n = P(S_n >= xn) of the number of heads in n fair tosses.

For x = 0.6 and x = 0.8 and n = 25, 50, ..., 1000, the program computes p_n exactly as a sum of binomial terms in
logarithms. Panel (a) draws log10 p_n (dots) against n with the normal approximation 1 - Phi(2(x - 1/2) sqrt(n))
(dashed) and the Chernoff bound exp(-n I(x)) (solid), where I(x) = x log(2x) + (1 - x) log(2(1 - x)). Panel (b)
draws -(1/n) log p_n (dots), the limit I(x) (solid) and the normal exponent 2(x - 1/2)^2 (dashed). The program
checks the values of the table in the text: p_1000 = 1.3642e-10 and 8.225e-86, and the normal value 1.4078e-80.
"""

import math

from mhb.figlib import FULL, figure


def log_tail(n, x):
    k0 = math.ceil(x * n - 1e-9)
    logs = [math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) - n * math.log(2) for j in range(k0, n + 1)]
    top = max(logs)
    return top + math.log(sum(math.exp(v - top) for v in logs))


def rate(x):
    return x * math.log(2 * x) + (1 - x) * math.log(2 * (1 - x))


def log_normal(n, x):
    return math.log(0.5 * math.erfc(2 * (x - 0.5) * math.sqrt(n) / math.sqrt(2)))


XS = (0.6, 0.8)
NS = list(range(25, 1001, 25))
LN10 = math.log(10)
EXACT = {x: [log_tail(n, x) for n in NS] for x in XS}
assert abs(math.exp(log_tail(1000, 0.6)) / 1.3642e-10 - 1) < 1e-3
assert abs(math.exp(log_tail(1000, 0.8)) / 8.225e-86 - 1) < 1e-3
assert abs(math.exp(log_normal(1000, 0.8)) / 1.4078e-80 - 1) < 1e-3
assert all(e <= -n * rate(x) for x in XS for n, e in zip(NS, EXACT[x]))
assert abs(rate(0.6) - 0.020136) < 1e-6 and abs(rate(0.8) - 0.192745) < 1e-6

ALT = ("Two panels. (a) Against n from 0 to 1000, two rows of dots fall along straight lines: one to about -10 and "
       "one to about -85. A dashed curve stays close to the upper row and lies above the lower row. (b) The "
       "dots of the exponent decrease towards two solid lines at 0.02 and 0.19; the dashed line 0.18 lies below "
       "the second.")


# Panel (a) draws n/100 against log10(p_n)/10, and panel (b) draws n/100 against 25 times the exponent, so that
# the two axes of each panel have similar lengths; the tick labels show the true values.
NT = dict(xticks=[2.5, 5, 7.5, 10], xticklabels=["250", "500", "750", "1000"])
EY = 25


@figure("p3-ldev-opening", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 10, -9, 0, xlabel="n", ylabel=r"\log_{10} p_n", yticks=[-8, -6, -4, -2, 0],
           yticklabels=["-80", "-60", "-40", "-20", "0"], origin=(0, -9), over=0.3, **NT)
    for x, col in zip(XS, ("series1", "series2")):
        a.function(lambda t, x=x: -100 * t * rate(x) / LN10 / 10, 0, 10, n=50, color=col, width=0.8)
        a.function(lambda t, x=x: log_normal(100 * t, x) / LN10 / 10, 0.01, 10, n=200, color=col, width=0.8,
                   dash="dashed")
        for n, e in zip(NS, EXACT[x]):
            a.point((n / 100, e / LN10 / 10), color=col, r=1.1)
    a.label((5, -500 * rate(0.6) / LN10 / 10), "x = 0.6", pos="above", size="footnotesize", color="series1")
    a.label((6, -3.5), "x = 0.8", pos="right", size="footnotesize", color="series2")
    a.caption = r"$\log_{10} p_n$"
    b.axes(0, 10, 0, 8, xlabel="n", ylabel="", yticks=[2.5, 5, 7.5], yticklabels=["0.1", "0.2", "0.3"],
           origin=(0, 0), over=0.3, **NT)
    for x, col in zip(XS, ("series1", "series2")):
        b.segment((0, EY * rate(x)), (10, EY * rate(x)), color=col, width=0.8)
        b.segment((0, EY * 2 * (x - 0.5) ** 2), (10, EY * 2 * (x - 0.5) ** 2), color=col, width=0.6, dash="dashed")
        for n, e in zip(NS, EXACT[x]):
            if -e / n < 0.32:
                b.point((n / 100, -EY * e / n), color=col, r=1.1)
    b.label((10, EY * rate(0.8)), "I(0.8)", pos="above left", size="footnotesize", color="series2")
    b.label((10, EY * 0.18), "0.18", pos="below left", size="footnotesize", color="series2")
    b.label((10, EY * rate(0.6)), "I(0.6) \\approx 0.02", pos="above left", size="footnotesize", color="series1")
    b.caption = r"$-\frac1n \log p_n$"
