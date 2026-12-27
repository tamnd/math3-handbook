"""N23, Chapter 8, fig:opol-stieltjes. Two weights on (0, oo) with the same moments.

With t = ln x the moments are integrals of exp((n + 1)t - t^2) and of the same function times 1 + sin(2 pi t). The program
checks with the trapezoidal rule that both are sqrt(pi) exp((n + 1)^2/4) for n = 0, ..., 5.
"""

import math

from mhb.figlib import FULL, figure


def w0(t):
    return math.exp(-t * t)


def w1(t):
    return w0(t) * (1 + math.sin(2 * math.pi * t))


for _n in range(6):
    _m = math.sqrt(math.pi) * math.exp((_n + 1) ** 2 / 4)
    for _w in (w0, w1):
        _s = sum(_w(k / 50) * math.exp((_n + 1) * k / 50) for k in range(-500, 701)) / 50
        assert abs(_s / _m - 1) < 1e-10

T = math.log(6)

ALT = ("Two curves over the positive half-axis up to 6. The first is a single hump with the height 1 at 1 and a long tail. The second "
       "oscillates between zero and twice the first curve: it has narrow peaks near 0, a high peak near 1.25, a zero near 2.1 "
       "and a lower wide hump near 3.")


@figure("n23-opol-stieltjes", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def stieltjes(c):
    c.axes(0, 6, 0, 2, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2], over=0.15, zero="0")
    for w, col, name, x in ((w1, "series2", "w_1", 3.3), (w0, "series1", "w_0", 1.62)):
        ts = [-3.6 + (T + 3.6) * k / 500 for k in range(501)]
        c.curve([(math.exp(t), w(t)) for t in ts], color=col, width=1.3)
        c.label((x, w(math.log(x))), name, pos="above right", size="footnotesize", color=col, gap=3)
