"""N11, Chapter 6, fig:esc-campanato. A function of one variable, three mean values, and its oscillation.

The function is u(x) = |x|^(1/2) + |x - 1|/2. The program computes J(u, B_r(x)) from exact integrals of
u and u^2 by the midpoint rule and checks the slopes 1/2 at x = 0 and 1 at x = 1.
"""

import math

from mhb.figlib import FULL, figure


def u(x):
    return math.sqrt(abs(x)) + abs(x - 1) / 2


def stats(x, r, m=4000):
    v = [u(x - r + (2 * i + 1) * r / m) for i in range(m)]
    mean = sum(v) / m
    return mean, math.sqrt(sum((t - mean) ** 2 for t in v) / m)


RS = [2.0 ** -k for k in range(1, 9)]
OSC = {x: [stats(x, r)[1] for r in RS] for x in (0, 1)}
for X, SLOPE in ((0, 0.5), (1, 1.0)):
    assert abs(math.log2(OSC[X][-2] / OSC[X][-1]) - SLOPE) < 0.04, (X, math.log2(OSC[X][-2] / OSC[X][-1]))

ALT = ("(a) The graph has a sharp minimum with a vertical tangent at 0 and a corner at 1. Three horizontal segments "
       "over intervals around 0 of the half lengths 0.6, 0.3 and 0.1 come down to the point of the graph over 0. "
       "(b) Logarithmic axes. Eight dots for the point 0 lie on a line with the slope 1/2, and eight circles for "
       "the point 1 on a steeper line with the slope 1.")


@figure("n11-esc-campanato", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(-1, 1.6, 0, 2, xlabel="x", ylabel="u", xticks=[-1, 0, 1], yticks=[1, 2], origin=(-1, 0), over=0.15)
    left = [(-(1 - i / 80) ** 2, u(-(1 - i / 80) ** 2)) for i in range(81)]
    one.path(left + [(1.6 * (i / 80) ** 2, u(1.6 * (i / 80) ** 2)) for i in range(1, 81)] , color="accent", width=1.3)
    for r in (0.6, 0.3, 0.1):
        m = stats(0, r)[0]
        one.segment((-r, m), (r, m), color="ink", width=1.0)
    lx = math.log2
    two.axes(-8.5, -0.6, -11, -1, xlabel="r", ylabel="", origin=(-8.5, -11), xticks=[-8, -5, -2],
             xticklabels=["2^{-8}", "2^{-5}", "2^{-2}"], yticks=[-10, -6, -2], yticklabels=["2^{-10}", "2^{-6}", "2^{-2}"],
             over=0.4)
    for x, slope in ((0, 0.5), (1, 1.0)):
        end = lx(OSC[x][-1])
        two.segment((-8.4, end - 0.4 * slope), (-0.7, end + 7.3 * slope), color="muted", width=0.8, dash="dashed")
        for r, v in zip(RS, OSC[x]):
            two.point((lx(r), lx(v)), color="accent" if x == 0 else "ink", hollow=x == 1, r=1.9)
    two.label((-6.6, -3.6), "x = 0", pos="center", size="footnotesize")
    two.label((-4.3, -8.4), "x = 1", pos="center", size="footnotesize")
