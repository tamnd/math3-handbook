"""N11, Chapter 7, fig:ecz-oscillation. The function log(1/x) on (0, 1): its means and the level sets.

The mean over (0, a) is 1 + log(1/a). The measure of |w - 1| > s is exp(-1 - s) for the high side, and
1 - exp(s - 1) is added for the low side if s < 1. Both are checked by counting midpoints.
"""

import math

from mhb.figlib import FULL, figure


def mean(a):
    return 1 - math.log(a)


def measure(s):
    return math.exp(-1 - s) + (1 - math.exp(s - 1) if s < 1 else 0)


M = 200000
MID = [-math.log((i + 0.5) / M) for i in range(M)]
for K in (1, 2, 4):
    assert abs(sum(MID[:M // K]) * K / M - mean(1 / K)) < 1e-4
for S in (0.3, 0.8, 1.0, 2.5):
    assert abs(sum(abs(w - 1) > S for w in MID) / M - measure(S)) < 2e-5

ALT = ("(a) The graph of log(1/x) falls from high values at 0 to 0 at 1. Three horizontal segments: over (0, 1) at "
       "the height 1, over (0, 1/2) at 1.69 and over (0, 1/4) at 2.39. (b) A logarithmic vertical axis from 1/1000 "
       "to 1. The curve falls fast up to s = 1 and is a straight line after that.")


@figure("n11-ecz-oscillation", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 4.5, xlabel="x", ylabel="w", xticks=[0.25, 0.5, 1], xticklabels=[r"\frac14", r"\frac12", "1"],
             yticks=[1, 2, 3, 4], over=0.25)
    one.path([(math.exp(-4.4 * (1 - i / 120)), 4.4 * (1 - i / 120)) for i in range(121)], color="accent", width=1.3)
    for a in (1, 0.5, 0.25):
        one.segment((0, mean(a)), (a, mean(a)), color="ink", width=1.0)
        one.segment((a, 0), (a, mean(a)), color="muted", width=0.6, dash="dashed")
    lg = math.log10
    two.axes(0, 6, -3.2, 0, xlabel="s", ylabel="", origin=(0, -3.2), xticks=[0, 1, 2, 4, 6], yticks=[-3, -2, -1, 0],
             yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.2)
    two.path([(5.8 * i / 290, lg(measure(5.8 * i / 290))) for i in range(291)], color="accent", width=1.3)
    two.segment((1, -3.2), (1, lg(measure(1))), color="muted", width=0.6, dash="dashed")
    two.label((3.4, lg(measure(3.4))), "e^{-1-s}", pos="above right")
