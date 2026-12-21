"""D4, Chapter 7, fig:expo-tails. Two tail bounds for L_n with n = 10^4, against the observed tails.

The method: L_n is a function of n independent uniform values, and a change of one value changes it by at most 1.
So thm:expo-bounded-differences gives P(|L_n - E L_n| >= u) <= 2 exp(-2 u^2/n), and thm:expo-lis gives
P(|L_n - m_n| >= u) <= 4 exp(-u^2/(16 sqrt(n))) for u <= sqrt(n) = 100. The program draws the same 500 samples as
fig:expo-lis-law, from Python's random.Random(12), and plots the fraction with |L - 192| >= u, where 192 is the
sample median. It checks that the first bound is 2 e^(-2) = 0.2707 at u = 100, that the second is
4 e^(-6.25) = 0.0077 there, that the second falls below 1 at u = sqrt(1600 ln 4) = 47.1 and the first only at
u = sqrt(5000 ln 2) = 58.9, and that 155 samples have |L - 192| >= 5, 15 have |L - 192| >= 10
and none has |L - 192| >= 14.
"""

import bisect
import math
import random

from mhb.figlib import FULL, figure

N, SAMPLES = 10 ** 4, 500
rng = random.Random(12)


def longest():
    tops = []
    for _ in range(N):
        x = rng.random()
        k = bisect.bisect_left(tops, x)
        if k == len(tops):
            tops.append(x)
        else:
            tops[k] = x
    return len(tops)


DEV = sorted(abs(longest() - 192) for _ in range(SAMPLES))


def tail(u):
    return sum(1 for d in DEV if d >= u) / SAMPLES


def azuma(u):
    return min(1.0, 2 * math.exp(-2 * u * u / N))


def talagrand(u):
    return min(1.0, 4 * math.exp(-u * u / (16 * math.sqrt(N))))


assert round(azuma(100), 4) == 0.2707 and round(talagrand(100), 4) == 0.0077
assert round(math.sqrt(1600 * math.log(4)), 1) == 47.1 and round(math.sqrt(5000 * math.log(2)), 1) == 58.9
assert talagrand(47.0) == 1 > talagrand(47.2) and azuma(58.8) == 1 > azuma(59.0)
assert [sum(1 for d in DEV if d >= u) for u in (5, 10, 14)] == [155, 15, 0]

ALT = ("Three curves over u from 0 to 100. The bound 2 exp(-2u^2/10^4) of bounded differences falls slowly, to 0.27 "
       "at u = 100. The bound 4 exp(-u^2/1600) of Talagrand's inequality falls below 1 at u = 47.1, before the "
       "other one does at u = 58.9, and falls to 0.0077 at u = 100. The observed fraction of 500 samples with "
       "|L - 192| at least u is 0.31 at u = 5, 0.03 at u = 10 and 0 from u = 14 on.")


@figure("d4-expo-tails", size=(FULL, 2.2), aspect="auto", alt=ALT)
def tails(c):
    c.axes(0, 102, 0, 1, xlabel="u", ylabel="", xticks=[0, 20, 40, 60, 80, 100], yticks=[0.5, 1])
    c.function(azuma, 0, 100, color="muted", width=1.0, dash="dashed")
    c.function(talagrand, 0, 100, color="accent", width=1.2)
    pts = [(0.0, 1.0)]
    for i, d in enumerate(DEV):
        pts += [(float(d), 1 - i / SAMPLES), (float(d), 1 - (i + 1) / SAMPLES)]
    pts.append((100.0, 0.0))
    c.path(pts, color="ink", width=0.8)
    c.label((62, 1.0), "bounded differences", pos="above right", size="footnotesize", math=False)
    c.label((62, talagrand(62)), "Talagrand", pos="above right", size="footnotesize", math=False)
    c.label((8, tail(8)), "observed", pos="above right", size="footnotesize", math=False)
