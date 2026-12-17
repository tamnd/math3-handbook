"""P3, Chapter 2, fig:pexp-tail-formula. The mean as the area above the distribution function.

(a) A fair die: F is a staircase from 0 to 1, and the area between F and the level 1 over [0, 6] is the sum of the
six strips P(X > k) for k = 0, ..., 5, that is 1 + 5/6 + ... + 1/6 = 3.5 = E[X]. (b) The exponential law of mean 1:
the area between F(t) = 1 - e^{-t} and the level 1 is the integral of e^{-t}, which is 1. The program checks the
first sum exactly with fractions and the second integral on [0, 40] by the midpoint rule.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

die = sum(Fr(6 - k, 6) for k in range(6))
assert die == Fr(7, 2) == sum(Fr(k, 6) for k in range(1, 7))
n, h = 400000, 40 / 400000
assert abs(sum(math.exp(-(i + 0.5) * h) * h for i in range(n)) - 1) < 1e-8

ALT = ("Two panels. (a) The distribution function of a fair die, a staircase with steps of 1/6 at 1, 2, ..., 6; "
       "the region between the staircase and the level 1 is shaded, six strips of heights 1, 5/6, ..., 1/6 "
       "and area 3.5 in all. (b) The curve 1 - e^{-t} rising to 1; the region between it and the level 1 is shaded, "
       "of area 1.")


@figure("p3-pexp-tail-formula", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def tail_formula(a, b):
    a.axes(0, 7, 0, 1, xlabel="t", ylabel="F(t)", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], origin=(0, 0),
           over=0.12)
    for k in range(6):
        y = k / 6
        a.region([(k, y), (k + 1, y), (k + 1, 1), (k, 1)], color="accent")
        a.segment((k, y), (k + 1, y), color="accent", width=1.2)
        a.point((k + 1, (k + 1) / 6), color="accent", r=1.2)
    a.segment((6, 1), (7, 1), color="accent", width=1.2)
    a.helper((0, 1), (6, 1))
    a.label((2.6, 0.78), r"\mathbb{P}(X > t)", size="footnotesize")
    a.caption = r"a fair die, area $3.5$"
    b.axes(0, 5, 0, 1, xlabel="t", ylabel="F(t)", xticks=[1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0), over=0.12)
    pts = [(i / 80, 1 - math.exp(-i / 80)) for i in range(401)]
    b.region(pts + [(5, 1), (0, 1)], color="accent")
    b.curve(pts, color="accent")
    b.helper((0, 1), (5, 1))
    b.label((1.0, 0.85), r"e^{-t}", size="footnotesize")
    b.caption = r"the exponential law, area $1$"
