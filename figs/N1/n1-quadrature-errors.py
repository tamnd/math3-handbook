"""N1, Chapter 13, fig:num-quadrature-errors. The errors of T_n and S_n for the integral of 1/x over [1, 2].

The program computes T_n for n = 1, 2, 4, ..., 128 and S_n for n = 2, 4, ..., 128 in float64 and plots log10 of
|T_n - ln 2| and |S_n - ln 2| against log2 n. The dashed lines are the bounds of the error theorems: h^2/6 for T_n
(M_2 = 2 and b - a = 1) and 2h^4/15 for S_n (M_4 = 24), with h = 1/n. The points of T_n fall by a factor of 4 for
each doubling of n (slope -2 log10 2), those of S_n by a factor of 16 (slope -4 log10 2). The program checks the
bounds, the ratios and the errors that the text quotes.
"""

import math

from mhb.figlib import FULL, figure, style

LN2 = math.log(2)


def f(x):
    return 1 / x


def trap(n):
    h = 1 / n
    return h * ((f(1) + f(2)) / 2 + sum(f(1 + k * h) for k in range(1, n)))


def simp(n):
    h = 1 / n
    return h / 3 * (f(1) + f(2) + sum((4 if k % 2 else 2) * f(1 + k * h) for k in range(1, n)))


NS = [2 ** k for k in range(8)]
ET = {n: abs(trap(n) - LN2) for n in NS}
ES = {n: abs(simp(n) - LN2) for n in NS[1:]}
assert all(ET[n] <= 1 / (6 * n * n) for n in NS) and all(ES[n] <= 2 / (15 * n ** 4) for n in ES)
assert all(abs(ET[n] / ET[2 * n] - 4) < 0.1 for n in NS[1:-1])
assert all(abs(ES[n] / ES[2 * n] - 16) < 0.6 for n in NS[3:-1])
assert abs(ET[128] - 3.815e-6) < 1e-9 and abs(ES[128] - 1.164e-10) < 1e-12


def L(y):
    return math.log10(y)


ALT = ("A plot of the logarithm of the error against the number of panels, doubled at each step. Two lines of "
       "points fall straight down to the right: the trapezoidal errors with a gentle slope, the Simpson errors "
       "twice as steep. Each line of points lies a little below a dashed line, its error bound.")


@figure("n1-quadrature-errors", size=(FULL, 2.4), aspect="auto", alt=ALT)
def errors(a):
    a.axes(0, 7.4, -10.5, 0, xlabel="n", ylabel="", xticks=list(range(8)),
           xticklabels=[str(n) for n in NS], yticks=[-10, -8, -6, -4, -2, 0], origin=(0, -10.5), zero="")
    a.segment((0, L(1 / 6)), (7, L(1 / (6 * 128 ** 2))), color="muted", width=style.CTRL, dash="dashed")
    a.segment((1, L(2 / (15 * 16))), (7, L(2 / (15 * 128 ** 4))), color="muted", width=style.CTRL, dash="dashed")
    t = [(k, L(ET[n])) for k, n in enumerate(NS)]
    s = [(k + 1, L(ES[n])) for k, n in enumerate(NS[1:])]
    a.polyline(t, color="ink", width=style.VECTOR)
    for p in t:
        a.point(p, color="ink", hollow=True, r=1.5)
    a.polyline(s, color="accent", width=style.CURVE)
    for p in s:
        a.point(p, color="accent", r=1.5)
    a.label(t[5], "T_n", pos="below left", size="footnotesize")
    a.label(s[3], "S_n", pos="below left", color="accent", size="footnotesize")
    a.label((0, 0), "\\log_{10} \\text{error}", pos="right", size="footnotesize", gap=4)
