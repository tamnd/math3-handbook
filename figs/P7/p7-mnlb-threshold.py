"""P7, Chapter 8, fig:mnlb-threshold. The soft threshold with lambda = sqrt(2 ln 1024) and its exact risk for one normal value with
the mean theta. The program compares the formula of the risk with a numerical integral and with the bound of the theorem.
"""

import math

from mhb.figlib import FULL, figure

D = 1024
LAM = math.sqrt(2 * math.log(D))
assert abs(LAM - 3.723) < 5e-4 and abs(1 + LAM ** 2 - 14.86) < 5e-3


def soft(y):
    return math.copysign(max(0.0, abs(y) - LAM), y)


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def risk(t):
    a, b = LAM - t, LAM + t
    return 1 + LAM ** 2 + (t * t - LAM ** 2 - 1) * (cdf(a) - cdf(-b)) - a * phi(b) - b * phi(a)


for t in (0.0, 1.0, 3.0, 6.0):
    total = sum((soft(t + x) - t) ** 2 * phi(x) for x in (-9 + 0.001 * i for i in range(18001))) * 0.001
    assert abs(total - risk(t)) < 1e-4 and risk(t) <= (LAM ** 2 + 1) * (1 / D + min(t * t, 1))

TS = [0.08 * i for i in range(101)]
ALT = ("(a) A solid curve that is 0 between -3.723 and 3.723 and outside a line with the slope 1. A dotted line through the origin is "
       "parallel to its outer parts, further from the horizontal axis. (b) A solid curve starts at 0, rises like a square and "
       "comes near the dotted height 14.86 for theta over 6. The dashed curve rises to 1 at theta = 1 and stays there.")


@figure("p7-mnlb-threshold", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def threshold(a, b):
    a.axes(-8, 8, -8, 8, xlabel="y", ylabel="", xticks=[-LAM, LAM], xticklabels=["-\\lambda", "\\lambda"], yticks=[], over=0.8, zero="")
    a.segment((-8, -8), (8, 8), color="ink", width=1.1, dash="dotted")
    a.curve([(-8, soft(-8)), (-LAM, 0), (LAM, 0), (8, soft(8))])
    b.axes(0, 8, 0, 16, xlabel="\\theta", ylabel="", xticks=[1, 4, 8], yticks=[1, 5, 10, 14.86], over=0.6, zero="0")
    b.segment((0, 1 + LAM ** 2), (8, 1 + LAM ** 2), color="ink", width=1.1, dash="dotted")
    b.curve([(0.05 * i, (0.05 * i) ** 2) for i in range(20)] + [(1, 1), (8, 1)], color="ink", width=0.9, dash="dashed")
    b.curve([(t, risk(t)) for t in TS])
