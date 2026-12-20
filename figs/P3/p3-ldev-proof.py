"""P3, Chapter 8, fig:ldev-proof. The lower bound of Cramer's theorem by tilting, for n = 100 and x = 0.6.

Panel (a) draws the law of S_100 for the fair coin (dots) and for the coin with the head probability 0.6 (circles),
with the window 60 <= k < 65 shaded; the program checks that the window holds the mass 0.364 of the tilted law.
Panel (b) draws log10 of the two laws and the weight log10 W(k) = k log10(5/6) + (100 - k) log10(5/4), the ratio of
the two laws, and checks that log10 fair = log10 tilted + log10 W at every k, and log10 W(60) = -0.874.
"""

import math

from mhb.figlib import FULL, figure

N = 100
LN10 = math.log(10)


def log10_binom(k, p):
    return (math.lgamma(N + 1) - math.lgamma(k + 1) - math.lgamma(N - k + 1) + k * math.log(p)
            + (N - k) * math.log(1 - p)) / LN10


def log10_w(k):
    return k * math.log10(5 / 6) + (N - k) * math.log10(5 / 4)


KS = range(30, 91)
assert all(abs(log10_binom(k, 0.5) - log10_binom(k, 0.6) - log10_w(k)) < 1e-9 for k in KS)
assert abs(log10_w(60) + 0.874) < 1e-3
WINDOW = sum(10 ** log10_binom(k, 0.6) for k in range(60, 65))
assert abs(WINDOW - 0.364) < 5e-4

ALT = ("Two panels. (a) Two bell-shaped rows of points, centred at 50 and 60, with a shaded band from 60 to 65. (b) "
       "On a log scale, two concave rows of points and a straight falling line; the line crosses -0.874 at k = 60.")


@figure("p3-ldev-proof", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def proof(a, b):
    a.axes(30, 82, 0, 0.09, xlabel="k", ylabel="", xticks=[40, 50, 60, 70, 80], yticks=[0.04, 0.08],
           origin=(30, 0), over=0.0)
    a.region([(59.5, 0), (64.5, 0), (64.5, 0.088), (59.5, 0.088)], color="series3")
    for k in range(30, 81):
        a.point((k, 10 ** log10_binom(k, 0.5)), color="series1", r=1.1)
        a.point((k, 10 ** log10_binom(k, 0.6)), color="series2", r=1.1, hollow=True)
    a.label((44, 0.075), r"\text{fair}", pos="left", size="footnotesize", color="series1")
    a.label((70, 0.07), r"\text{tilted}", pos="right", size="footnotesize", color="series2")
    a.caption = r"the two laws and the window"
    b.axes(40, 82, -10, 3, xlabel="k", ylabel="", xticks=[50, 60, 70, 80], yticks=[-8, -4, 0],
           origin=(40, -10), over=0.0)
    b.function(log10_w, 40, 80, n=2, color="series3", width=0.9)
    for k in range(40, 81):
        b.point((k, log10_binom(k, 0.5)), color="series1", r=1.0)
        b.point((k, log10_binom(k, 0.6)), color="series2", r=1.0, hollow=True)
    b.point((60, log10_w(60)), color="series3", r=1.4)
    b.label((60, log10_w(60)), r"-0.874", pos="above right", size="footnotesize", color="series3")
    b.label((47, log10_w(47)), r"\log_{10} W", pos="above right", size="footnotesize", color="series3")
    b.caption = r"on a $\log_{10}$ scale"
