"""D1, Chapter 15, fig:coupon-collector. The expected waiting time of the coupon collector.

Panel (a): the mean n H_n of the number of boxes for n kinds, the curve n ln n, and simulated means. Panel (b): the
means n/(n - i) of the stages i = 0, ..., n - 1 for n = 10. The method: the program computes H_n exactly with
fractions, checks n ln n <= n H_n <= n ln n + n, runs the simulation of the text with 2000 runs at n = 5, 10, ..., 50
from a seeded generator and checks each mean within 5 percent of n H_n, and checks that the stage means for n = 10
add up to 10 H_10.
"""

import math
import random
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style, tint


def harmonic(n):
    return sum(F(1, k) for k in range(1, n + 1))


NMAX = 50
for n in range(1, NMAX + 1):
    h = float(harmonic(n))
    assert n * math.log(n) <= n * h <= n * math.log(n) + n

rng = random.Random(15)


def coupons(n):
    have, kinds, draws = set(), 0, 0
    while kinds < n:
        c = rng.randrange(n)
        draws += 1
        if c not in have:
            have.add(c)
            kinds += 1
    return draws


SIM = [(n, sum(coupons(n) for _ in range(2000)) / 2000) for n in range(5, NMAX + 1, 5)]
assert all(abs(m - n * float(harmonic(n))) < 0.05 * n * float(harmonic(n)) for n, m in SIM)

STAGES = [F(10, 10 - i) for i in range(10)]
assert sum(STAGES) == 10 * harmonic(10)

ALT = ("Two panels. Left: a plot against n from 1 to 50 of n times H_n, a solid curve rising to about 225 at n = 50, "
       "a dashed curve n ln n a little below it, and dots of simulated means on the solid curve. Right: ten bars for "
       "the stages 0 to 9 with n = 10, of heights 1, 1.11, 1.25, 1.43, 1.67, 2, 2.5, 3.33, 5 and 10.")


@figure("d1-coupon-collector", size=(FULL, 2.2), panels=2, aspect="auto", share=False, ratios=(1.25, 1.0), alt=ALT)
def coupon(a, b):
    a.axes(0, 52, 0, 240, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[100, 200])
    a.curve([(n, n * float(harmonic(n))) for n in range(1, NMAX + 1)], color="accent")
    a.curve([(n, n * math.log(n)) for n in range(1, NMAX + 1)], color="muted", width=style.CTRL, dash="dashed")
    for n, m in SIM:
        a.point((n, m), color="ink", r=1.4)
    a.label((50, 50 * float(harmonic(50))), r"n H_n", pos="above left", size="footnotesize")
    a.label((50, 50 * math.log(50)), r"n \ln n", pos="below right", size="footnotesize", color="muted")
    a.caption = "the mean number of boxes"
    b.axes(-1.0, 10, 0, 10.5, xlabel="i", ylabel="", xticks=list(range(10)), yticks=[5, 10], origin=(-1.0, 0))
    for i, s in enumerate(STAGES):
        x = i - 0.35
        b.polygon([(x, 0), (x + 0.7, 0), (x + 0.7, float(s)), (x, float(s))], fill=tint("accent", 0.5),
                  color="accent", width=style.AXIS)
    b.label((8.65, 10), r"10/1", pos="left", size="footnotesize")
    b.label((0, 1), r"10/10", pos="above", size="footnotesize")
    b.caption = r"the stages for $n = 10$"
