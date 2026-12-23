"""N13, Chapter 7, fig:hbm-cut. The mean oscillation of the cut logarithm over [-r, r].

For f = log x on x > 0 and f = 0 on x <= 0 the program computes the mean oscillation over [-r, r] from the exact primitive
x log x - x, checks it against (1 + log(1/r))/2 for log(1/r) >= 1, and against the midpoint rule. For log|x| it is 2/e.
"""

import math

from mhb.figlib import FULL, figure


def prim(x):
    return x * math.log(x) - x


def osc(s):
    r = math.exp(-s)
    m = -(1 + s) / 2
    up = r * (0 - m)  # the part over [-r, 0]
    if s < 1:
        a = math.exp(m)
        up += prim(r) - prim(a) - m * (r - a)
    return 2 * up / (2 * r)


def rule(s, n=400000):
    r, m, t = math.exp(-s), -(1 + s) / 2, 0.0
    for i in range(n):
        u = (i + 0.5) / n
        t += abs(math.log(r * u ** 3) - m) * 3 * u * u / n
    return (t + abs(m)) / 2


for s in (0.0, 0.5, 1.0, 3.0, 8.0):
    assert abs(osc(s) - rule(s)) < 1e-5
    if s >= 1:
        assert abs(osc(s) - (1 + s) / 2) < 1e-12

ALT = ("Two curves over the axis log(1/r) from 0 to 8. The curve of the cut logarithm rises along a line with the slope 1/2 "
       "from about 0.6 to 4.5. The curve of log|x| is a horizontal line at 0.74.")


@figure("n13-hbm-cut", size=(FULL * 0.95, 1.9), aspect="auto", alt=ALT)
def cut(c):
    c.axes(0, 8, 0, 4.6, xlabel=r"\log\frac1r", ylabel="", xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4], over=0.3)
    c.path([(k / 20, osc(k / 20)) for k in range(161)], color="accent", width=1.3)
    c.path([(0, 2 / math.e), (8, 2 / math.e)], color="ink", width=1.1, dash="dashed")
    c.label((5, 3), r"1_{\{x > 0\}} \log x", pos="above left", size="scriptsize", gap=3)
    c.label((7, 2 / math.e), r"\log|x|", pos="above", size="scriptsize", gap=3)
