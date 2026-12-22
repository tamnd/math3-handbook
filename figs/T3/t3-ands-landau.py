"""T3, Chapter 1, fig:ands-landau. The zeta function near 1, and the function of the alternating series near 0.

Both functions come from the alternating series with Euler's transformation. The program checks known values."""

import math

from mhb.figlib import FULL, figure


def eta(s, n=40):
    """The function (1 - 2^(1 - s)) zeta(s) for s > -3, by repeated means of the partial sums."""
    z, p = 0.0, []
    for k in range(1, 2 * n):
        z += (-1) ** (k + 1) * k ** -s
        p.append(z)
    p = p[n - 1:]
    while len(p) > 1:
        p = [(a + b) / 2 for a, b in zip(p, p[1:])]
    return p[0]


def zeta(s):
    return eta(s) / (1 - 2 ** (1 - s))


assert abs(zeta(2) - math.pi ** 2 / 6) < 1e-10 and abs(eta(1) - math.log(2)) < 1e-10
assert abs(eta(0) - 0.5) < 1e-10 and abs(eta(-1) - 0.25) < 1e-9 and abs(eta(0.5) - 0.6049) < 5e-5
LO = next(s / 1000 for s in range(1001, 2000) if zeta(s / 1000) < 6)
ALT = ("(a) The graph of zeta for real numbers above 1. It falls from large values near the dashed vertical line at 1 to "
       "values close to 1. (b) The graph of the function of the alternating series from -2 to 4. It is a smooth rising "
       "curve through 0 at -2, 0.5 at 0 and 0.69 at 1, and it comes close to 1. The part to the left of 0 is dotted.")
assert abs(eta(-2)) < 1e-8


@figure("t3-ands-landau", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def landau(c, d):
    c.axes(0, 5, 0, 6, xlabel=r"\sigma", ylabel=r"\zeta(\sigma)", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 4, 6], over=0.25,
           zero="")
    c.segment((1, 0), (1, 6.2), color="muted", dash="dashed", width=0.7)
    c.curve([(s, zeta(s)) for s in [LO + (5 - LO) * (i / 150) ** 2 for i in range(151)]])
    d.axes(-2, 4, 0, 1, xlabel=r"\sigma", ylabel="", xticks=[-2, -1, 0, 1, 2, 3, 4], yticks=[0.5, 1], over=0.12, zero="",
           origin=(0, 0))
    d.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
    d.curve([(i / 50, eta(i / 50)) for i in range(-100, 1)], dash="dotted")
    d.curve([(i / 50, eta(i / 50)) for i in range(0, 201)])
    for s in (0, 1):
        d.point((s, eta(s)), color="ink", r=1.6)
