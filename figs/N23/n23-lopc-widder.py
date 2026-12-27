"""N23, Chapter 10, fig:lopc-widder. The densities k_n(v) = n^(n+1) v^n e^(-nv)/n! for n = 5, 20, 80."""

import math

from mhb.figlib import FULL, figure


def k(n, v):
    if v <= 0:
        return 0.0
    return math.exp((n + 1) * math.log(n) - math.lgamma(n + 1) + n * math.log(v) - n * v)


for _n in (5, 20, 80):
    _s = [k(_n, j / 1000) / 1000 for j in range(8001)]
    assert abs(sum(_s) - 1) < 1e-9
    _m = sum(w * j / 1000 for j, w in enumerate(_s))
    _v = sum(w * (j / 1000 - _m) ** 2 for j, w in enumerate(_s))
    assert abs(math.sqrt(_v) - math.sqrt(_n + 1) / _n) < 1e-6
    assert abs(k(_n, 1) / math.sqrt(_n / (2 * math.pi)) - 1) < 0.02

ALT = ("Three bell curves over the axis of v from 0 to 3, all with the top at v = 1. For n = 5 the curve is low and wide with a "
       "long right side. For n = 20 it is about twice as high, and for n = 80 it is twice as high again and narrow.")


@figure("n23-lopc-widder", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def widder(c):
    c.axes(0, 3, 0, 3.7, xlabel="v", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.12)
    c.segment((1, 0), (1, k(80, 1)), color="muted", width=0.5, dash="dashed")
    for n, col, v in ((5, "series3", 1.75), (20, "series2", 1.32), (80, "series1", 1.12)):
        c.path([(3 * j / 400, k(n, 3 * j / 400)) for j in range(401)], color=col, width=1.4)
        c.label((v, k(n, v)), f"n = {n}", pos="above right", size="footnotesize", color=col, gap=3)
