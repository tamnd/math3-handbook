"""N7, Chapter 12, fig:lcvx-comb. Partial sums of the Fourier series of the Dirac comb.

The partial sum (1/(2 pi)) sum_{|k| <= N} e^{i k x} is the Dirichlet kernel sin((N + 1/2) x) / (2 pi sin(x/2)),
drawn for N = 3 and N = 10 on [-8, 8]. The program checks the closed form against the sum of cosines, and checks
the peak heights (2N + 1)/(2 pi) at 0 and 2 pi.
"""

import math

from mhb.figlib import FULL, figure

NS = (3, 10)
COL = ("series1", "series2")
DASH = ("dashed", "solid")


def partial(x, n):
    return (1 + 2 * sum(math.cos(k * x) for k in range(1, n + 1))) / (2 * math.pi)


def closed(x, n):
    s = math.sin(x / 2)
    if abs(s) < 1e-12:
        return (2 * n + 1) / (2 * math.pi)
    return math.sin((n + 0.5) * x) / (2 * math.pi * s)


for _n in NS:
    for _k in range(-800, 801):
        _x = _k / 100 + 0.003
        assert abs(partial(_x, _n) - closed(_x, _n)) < 1e-9
    for _p in (0, 2 * math.pi, -2 * math.pi):
        assert abs(partial(_p, _n) - (2 * _n + 1) / (2 * math.pi)) < 1e-12
TOP = (2 * NS[1] + 1) / (2 * math.pi)

ALT = ("One panel on the interval from -8 to 8 with two oscillating curves. Each has tall narrow peaks at 0, at "
       "2 pi and at -2 pi, and small ripples in between that swing above and below the axis. The curve for N = 10 "
       "has peaks about three times as tall and narrower than the curve for N = 3, and its ripples are faster.")


@figure("n7-lcvx-comb", size=(FULL, 1.9), aspect="auto", alt=ALT)
def comb(c):
    pi = math.pi
    c.axes(-8, 8, -1.0, TOP + 0.2, xlabel="x", ylabel="", xticks=[-2 * pi, 0, 2 * pi],
           xticklabels=[r"-2\pi", "0", r"2\pi"], yticks=[1, 2, 3], origin=(-8, 0), over=0.6, zero="", halo=True)
    for n, col, d in zip(NS, COL, DASH):
        c.function(lambda x, n=n: closed(x, n), -8, 8, n=1600, color=col, dash=d, width=0.9)
    c.label((0.4, closed(0.4, 3)), "N = 3", pos="right", size="scriptsize", color="series1", gap=3)
    c.label((0.1, TOP), "N = 10", pos="right", size="scriptsize", color="series2", gap=3)
