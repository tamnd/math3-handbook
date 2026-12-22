"""N9, Chapter 5, fig:pht-backward. Two temperatures at t = 1/2 that differ by 0.001, and their starts.

A wave cos(mx) decays by the factor exp(-m^2 t). The program checks 0.001 exp(8) = 2.98.
"""

import math

from mhb.figlib import FULL, figure

PI, T = math.pi, 0.5
AMP = 0.001 * math.exp(16 * T)
assert round(AMP, 2) == 2.98


def end(x):
    return math.exp(-T) * math.cos(x)


def end2(x):
    return end(x) + 0.001 * math.cos(4 * x)


def start2(x):
    return math.cos(x) + AMP * math.cos(4 * x)


ALT = ("Two panels over x from 0 to 2 pi. (a) One wave of the height 0.61, which is two curves that lie on each other. (b) A "
       "thin wave cos x of the height 1, and a thick wave with four times the frequency that swings between about -4 and 4.")


@figure("n9-pht-backward", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def backward(left, right):
    for c in (left, right):
        c.axes(0, 2 * PI, -4.2, 4.2, xlabel="x", ylabel="", xticks=[PI, 2 * PI], xticklabels=["", r"2\pi"],
               yticks=[-4, -2, 2, 4], over=1.0)
        c.label((PI, 0), r"\pi", pos="above" if c is left else "below", size="footnotesize", gap=3)
    left.function(end, 0, 2 * PI, n=300, color="series1", width=1.4)
    left.function(end2, 0, 2 * PI, n=300, color="series2", width=0.6)
    left.caption = r"at $t = \frac12$"
    right.function(math.cos, 0, 2 * PI, n=300, color="series1", width=0.6)
    right.function(start2, 0, 2 * PI, n=500, color="series2", width=1.2)
    right.caption = r"at $t = 0$"
