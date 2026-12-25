"""N6, Chapter 9, fig:radn-ratios. Ratios on dyadic intervals tend to the density.

nu = g m on [0, 1] with g(x) = 1 + 0.8 sin(2 pi x). For n = 2, 4, 6 the step function is the ratio nu(I)/m(I) on
the dyadic intervals I of length 2^-n, from the distribution function G(x) = x + 0.8 (1 - cos(2 pi x)) / (2 pi).
The density g is drawn thin in each panel.

The program checks that the largest gap between the steps and g shrinks with n, and is below 0.16 for n = 6.
"""

import math

from mhb.figlib import FULL, figure


def g(x):
    return 1 + 0.8 * math.sin(2 * math.pi * x)


def G(x):
    return x + 0.8 * (1 - math.cos(2 * math.pi * x)) / (2 * math.pi)


def steps(n):
    w = 2.0 ** -n
    return [(k * w, (k + 1) * w, (G((k + 1) * w) - G(k * w)) / w) for k in range(2 ** n)]


def gap(n):
    return max(abs(r - g(lo + (hi - lo) * j / 50)) for lo, hi, r in steps(n) for j in range(51))


gaps = [gap(n) for n in (2, 4, 6)]
assert gaps[0] > gaps[1] > gaps[2] and gaps[2] < 0.16, gaps

ALT = ("Three graphs on [0, 1] of a wave that rises to 1.8 and falls to 0.2. Over it, step functions on 4, 16 and 64 "
       "equal cells; the steps follow the wave more closely each time.")


@figure("n6-radn-ratios", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def ratios(*cs):
    for c, n in zip(cs, (2, 4, 6)):
        c.axes(0, 1.06, 0, 2.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1], over=0.06)
        c.function(g, 0, 1, n=200, color="muted", width=0.6)
        pts = []
        for lo, hi, r in steps(n):
            pts += [(lo, r), (hi, r)]
        c.path(pts, color="accent", width=1.1)
        c.caption = f"$n = {n}$"
