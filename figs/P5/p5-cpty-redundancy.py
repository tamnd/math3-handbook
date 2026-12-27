"""P5, Chapter 7, fig:cpty-redundancy. The price for not knowing which of two coins was tossed n times.

The number k of ones contains all that the word tells about the coin, so the capacity of the channel from the coin to
the word is that of the channel from the coin to k. For each n the program finds the best weight of the first coin with
a search in the concave function, and compares the results with the chapter.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

LAST = 200


def rows(a, b, n):
    k = np.arange(n + 1)
    choose = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k])
    return [np.exp(choose + k * math.log(t) + (n - k) * math.log(1 - t)) for t in (a, b)]


def information(w, r, s):
    q = w * r + (1 - w) * s
    return float(w * (r * np.log2(r / q)).sum() + (1 - w) * (s * np.log2(s / q)).sum())


def price(a, b, n):
    r, s = rows(a, b, n)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        x, y = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (x, hi) if information(x, r, s) < information(y, r, s) else (lo, y)
    return information((lo + hi) / 2, r, s)


TIMES = [0, 1, 2, 3, 4, 5, 7, *range(10, 60, 2), *range(60, LAST + 1, 5)]
UPPER = [0.0] + [price(0.4, 0.6, n) for n in TIMES[1:]]
LOWER = [0.0] + [price(0.5, 0.6, n) for n in TIMES[1:]]
for n, u, v in ((1, 0.0290, 0.0073), (2, 0.0569, 0.0145), (5, 0.1345, 0.0358), (10, 0.2467, 0.0698),
                (20, 0.4233, 0.1334), (50, 0.7288, 0.2943), (100, 0.9170, 0.4911), (200, 0.9913, 0.7267)):
    k = TIMES.index(n)
    assert math.isclose(UPPER[k], u, abs_tol=6e-5) and math.isclose(LOWER[k], v, abs_tol=6e-5)
assert max(UPPER) < 1 and max(LOWER) < 1 and np.all(np.diff(UPPER) > 0) and np.all(np.diff(LOWER) > 0)

ALT = ("Two rising curves over the number n of tosses from 0 to 200, below a dashed line at 1. The upper curve, for "
       "the coins 0.4 and 0.6, has dots at the heights 0.247 for n = 10, 0.729 for n = 50 and 0.917 for n = 100, and "
       "ends at 0.991. The lower curve, for 0.5 and 0.6, reaches 0.491 for n = 100 and ends at 0.727.")


@figure("p5-cpty-redundancy", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def redundancy(c):
    c.axes(0, LAST + 8, 0, 1.05, xlabel="n", ylabel="", xticks=[0, 50, 100, 150, 200], yticks=[0.25, 0.5, 0.75, 1],
           over=0)
    c.segment((0, 1), (LAST, 1), color="muted", width=0.7, dash="dashed")
    c.curve(list(zip(TIMES, UPPER)))
    c.curve(list(zip(TIMES, LOWER)), color="ink", width=0.9)
    for n in (10, 50, 100):
        c.point((n, UPPER[TIMES.index(n)]), color="accent", r=2)
        c.point((n, LOWER[TIMES.index(n)]), color="ink", r=1.6)
    c.label((112, 0.925), "0.4 \\text{ and } 0.6", pos="below right", size="footnotesize", color="accent", gap=5)
    c.label((120, 0.54), "0.5 \\text{ and } 0.6", pos="below right", size="footnotesize", gap=6)
