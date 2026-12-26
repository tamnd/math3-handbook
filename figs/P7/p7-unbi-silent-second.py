"""P7, Chapter 3, fig:unbi-silent-second. The laws of three estimates of exp(-lambda) for ten Poisson counts with the
rate 3.6: (a) the share of silent seconds, which is binomial; (b) exp(-S/10) and 0.9^S for the Poisson sum S. The program
checks the means of the three estimates and the chance 0.758 of the share 0.
"""

import math

from mhb.figlib import FULL, figure

GOAL = math.exp(-3.6)
SHARE = [(k / 10, math.comb(10, k) * GOAL**k * (1 - GOAL) ** (10 - k)) for k in range(11)]
CHANCE = [math.exp(-36 + s * math.log(36) - math.lgamma(s + 1)) for s in range(150)]
MLE = [(math.exp(-s / 10), q) for s, q in enumerate(CHANCE)]
BEST = [(0.9**s, q) for s, q in enumerate(CHANCE)]

assert abs(SHARE[0][1] - 0.758) < 5e-4 and abs(sum(v * q for v, q in SHARE) - GOAL) < 1e-6
assert abs(sum(v * q for v, q in BEST) - GOAL) < 1e-12 and abs(sum(v * q for v, q in MLE) - 0.0325) < 5e-5

ALT = ("(a) Vertical bars over the shares 0, 0.1 and 0.2. The bar at 0 has the height 0.758, the bar at 0.1 the height "
       "0.21, and the bar at 0.2 is very short. A dashed vertical line is at 0.0273. (b) Two rows of dots, each with one "
       "top and a long tail to the right. The black dots of 0.9 to the power S have their top at 0.0225, to the left of "
       "the dashed line at 0.0273. The open gray dots have their top on the line and lie farther to the right.")


@figure("p7-unbi-silent-second", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def silent(a, b):
    a.axes(0, 0.34, 0, 0.88, xlabel="", ylabel="", xticks=[0, 0.1, 0.2, 0.3], yticks=[0.2, 0.4, 0.6, 0.8], over=0.03,
           origin=(-0.04, 0))
    a.segment((GOAL, 0), (GOAL, 0.86), color="ink", width=0.8, dash="dashed")
    for v, q in SHARE[:3]:
        a.segment((v, 0), (v, q), color="accent", width=3.0)
    a.label((0.035, 0.758), "0.758", pos="right", color="accent", size="footnotesize")
    a.caption = "share of silent seconds"
    b.axes(0, 0.115, 0, 0.074, xlabel="", ylabel="", xticks=[0.05, 0.1], yticks=[0.02, 0.04, 0.06], over=0.004)
    b.segment((GOAL, 0), (GOAL, 0.073), color="ink", width=0.8, dash="dashed")
    for v, q in MLE:
        if 0.002 < v < 0.114:
            b.point((v, q), color="muted", hollow=True, r=1.5)
    for v, q in BEST:
        if 0.002 < v < 0.114:
            b.point((v, q), color="ink", r=1.3)
    b.label((0.052, 0.049), "e^{-S/10}", pos="above right", color="muted", size="footnotesize")
    b.label((0.0145, 0.05), "0.9^S", pos="above left", size="footnotesize")
    b.caption = "two functions of the sum"
