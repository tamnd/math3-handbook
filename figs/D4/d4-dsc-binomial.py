"""D4, Chapter 10, fig:dsc-binomial. The binomial sum against the binary entropy bound of prop:dsc-binomial-sum.

For n = 10, 40 and 160 the program computes f_n(alpha) = log_2(sum_{i <= alpha n} C(n, i)) / n with exact integers,
at 491 values of alpha from 0.01 to 0.5, and draws each as a curve; the curves are steps because the sum changes only
when alpha n passes an integer. The top curve is h(alpha) = -alpha log_2 alpha - (1 - alpha) log_2 (1 - alpha). The
program checks that f_n(alpha) <= h(alpha) at every value, as prop:dsc-binomial-sum states, and the numbers at alpha
= 0.1 that the caption gives.
"""

from math import comb, floor, log2

from mhb.figlib import FULL, figure

NS = (10, 40, 160)
ALPHAS = [0.01 + k / 1000 for k in range(491)]


def h(a):
    return -a * log2(a) - (1 - a) * log2(1 - a)


def f(n, a):
    return log2(sum(comb(n, i) for i in range(floor(a * n + 1e-9) + 1))) / n


CURVES = {n: [(a, f(n, a)) for a in ALPHAS] for n in NS}
assert all(v <= h(a) + 1e-12 for n in NS for a, v in CURVES[n])
assert abs(h(0.1) - 0.469) < 0.001
VAL = {n: f(n, 0.1) for n in NS}
assert 0.345 < VAL[10] < 0.347 and 0.415 < VAL[40] < 0.417 and 0.449 < VAL[160] < 0.451, VAL

ALT = ("A plot against alpha from 0 to 0.5, with the vertical axis from 0 to 1. A smooth rising curve h(alpha) goes "
       "from near 0 to 1 at alpha = 0.5. Three step curves, for n = 10, 40 and 160, lie below it; the larger n is, "
       "the closer its steps come to the smooth curve. A legend at the lower right names the three step curves.")


@figure("d4-dsc-binomial", size=(FULL, 2.4), aspect="auto", alt=ALT)
def binomial(c):
    c.axes(0, 0.52, 0, 1.05, xlabel=r"\alpha", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.04)
    c.curve([(a, h(a)) for a in [0.002] + ALPHAS], color="series1")
    for k, n in enumerate(NS):
        c.curve(CURVES[n], color=f"series{k + 2}", width=0.8)
        y = 0.36 - 0.11 * k
        c.segment((0.36, y), (0.40, y), color=f"series{k + 2}", width=0.8)
        c.label((0.41, y), f"n = {n}", pos="right", size="scriptsize", color=f"series{k + 2}")
    c.label((0.12, h(0.12)), r"h(\alpha)", pos="above left", size="footnotesize", color="series1")
