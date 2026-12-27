"""N23, Chapter 5, fig:asxp-ritt. The factors 1 - exp(-b x^(-1/3)) for 0 < x < 1 with b = 1/2, 1/7, 1/121.

For a_n = (-1)^n n! the numbers are b_n = 1/(1 + |a_n|). The program checks this for n = 1, 3, 5, the inequality
0 < factor <= b x^(-1/3), and that the factor is more than 0.95 at x = (b/3)^3.
"""

import math

from mhb.figlib import FULL, figure

BS = [1 / 2, 1 / 7, 1 / 121]
assert BS == [1 / (1 + math.factorial(n)) for n in (1, 3, 5)]


def factor(b, x):
    return 1 - math.exp(-b * x ** (-1 / 3))


for _b in BS:
    assert all(0 < factor(_b, i / 100) <= _b * (i / 100) ** (-1 / 3) for i in range(1, 101))
    assert factor(_b, (_b / 3) ** 3) > 0.95

ALT = ("Three falling curves from 0 to 1 that start at the height 1. The highest one falls to about 0.39 at x = 1. The middle "
       "one falls steeply near 0 and is about 0.13 at x = 1. The lowest one drops so near to 0 that it looks like "
       "a corner, and then it stays near the axis.")


@figure("n23-asxp-ritt", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def ritt(c):
    c.axes(0, 1.04, 0, 1.05, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], over=0.03, zero="")
    names = [r"\tfrac12", r"\tfrac17", r"\tfrac1{121}"]
    for i, (b, name) in enumerate(zip(BS, names)):
        # Steps of equal length in x^(1/3) follow the steep part near 0.
        pts = [(0, 1)] + [((k / 200) ** 3, factor(b, (k / 200) ** 3)) for k in range(1, 201)]
        c.polyline(pts, color=f"series{i + 1}", width=1.1)
        c.label((0.62, factor(b, 0.62)), name, pos="above", size="scriptsize", color=f"series{i + 1}", gap=3)
