"""P7, Chapter 8, fig:mnlb-privacy. The variance of one private answer for the proportion 1/2, the lower bound 4/(27 (e^eps - 1)^2)
and the variance 1/4 of an open answer, against the level eps from 0.1 to 5, with a logarithmic vertical axis.
"""

import math

from mhb.figlib import WIDE, figure


def private(e):
    return 0.25 * ((math.exp(e) + 1) / (math.exp(e) - 1)) ** 2


def bound(e):
    return 4 / 27 / (math.exp(e) - 1) ** 2


assert abs(private(1) / 0.25 - 4.683) < 5e-4 and abs(private(0.1) / 0.25 - 400.7) < 0.05
ES = [0.1 + 0.01 * i for i in range(40)] + [0.5 + 0.05 * i for i in range(91)]
assert all(bound(e) < private(e) and private(e) > 0.25 for e in ES)
LOW = -2.5
assert abs(private(0.1) - 100.2) < 0.05 and abs(bound(0.1) - 13.4) < 0.05 and abs(bound(1) - 0.05) < 5e-4
ALT = ("Two falling curves over the level of privacy from 0.1 to 5, with a logarithmic vertical axis. The solid one starts at 100 and comes "
       "down to the dotted line at the height one quarter for levels over 4. The dashed one starts lower, at 13, has the height 0.05 at "
       "the level 1, and keeps falling below the dotted line.")


@figure("p7-mnlb-privacy", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def privacy(c):
    c.axes(0, 5, LOW, 2.1, xlabel="\\varepsilon", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-2, -1, 0, 1, 2],
           yticklabels=["10^{-2}", "10^{-1}", "1", "10", "10^2"], over=0.15, zero="", origin=(0, LOW))
    c.segment((0, math.log10(0.25)), (5, math.log10(0.25)), color="ink", width=1.1, dash="dotted")
    c.curve([(e, math.log10(bound(e))) for e in ES if math.log10(bound(e)) >= LOW], color="ink", width=0.9, dash="dashed")
    c.curve([(e, math.log10(private(e))) for e in ES])
