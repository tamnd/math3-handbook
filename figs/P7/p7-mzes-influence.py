"""P7, Chapter 5, fig:mzes-influence. Influence functions at the standard normal law from the table in Section 5.8. The program
computes the largest values 1.253, 1.349, 1.637 and 0.787, and compares each function with a difference quotient of the
estimator at the law with the mass 0.0001 at a point.
"""

import math
from statistics import NormalDist

from mhb.figlib import FULL, figure


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def density(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def bisect(f, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def clip(x, k):
    return max(-k, min(k, x))


Q = bisect(lambda x: cdf(x) - 0.75, 0, 3)
K = 1.345
MEDIAN = 1 / (2 * density(0))
MAD = 1 / (4 * density(Q))


def trimmed(x):
    return 2 * clip(x, Q)


def huber(x):
    return clip(x, K) / (2 * cdf(K) - 1)


assert abs(Q - 0.6745) < 5e-5 and abs(MEDIAN - 1.253) < 5e-4 and abs(2 * Q - 1.349) < 5e-4
assert abs(huber(5) - 1.637) < 5e-4 and abs(MAD - 0.787) < 5e-4

T, POINT = 1e-4, 3.0


def mixed(u):
    return (1 - T) * cdf(u) + (T if u >= POINT else 0)


GRID = [-9 + 0.002 * i for i in range(9001)]


def trimmed_mean():
    n = 20000
    return sum(NormalDist().inv_cdf((0.25 + 0.5 * (i + 0.5) / n) / (1 - T)) for i in range(n)) / n


assert abs(trimmed_mean() / T - trimmed(POINT)) < 1e-3
assert abs(bisect(lambda u: mixed(u) - 0.5, -1, 1) / T - MEDIAN) < 1e-3
CENTER = bisect(lambda c: -((1 - T) * sum(clip(u - c, K) * density(u) * 0.002 for u in GRID) + T * clip(POINT - c, K)), -0.01, 0.01)
assert abs(CENTER / T - huber(POINT)) < 2e-3


def mad():
    m = bisect(lambda u: mixed(u) - 0.5, -1, 1)
    return bisect(lambda r: mixed(m + r) - mixed(m - r) - 0.5, 0, 2)


assert abs((mad() - Q) / T - MAD) < 1e-3

ALT = ("(a) Four functions of x that rise from the left to the right through 0: a straight line, a step from -1.253 to 1.253, a dashed "
       "function that is constant beyond 0.67 at 1.349, and a thick function that is constant beyond 1.345 at 1.637. (b) A "
       "function with the value -0.787 between -0.67 and 0.67 and the value 0.787 outside.")


@figure("p7-mzes-influence", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def influence(a, b):
    a.axes(-3, 3, -2.4, 2.4, xlabel="x", ylabel="", xticks=[-2, 2], yticks=[-2, 2], over=0.25, zero="")
    a.segment((-2.4, -2.4), (2.4, 2.4), color="ink", width=0.6)
    for s in (-1, 1):
        a.segment((0, s * MEDIAN), (s * 3, s * MEDIAN), color="ink", width=0.9)
    a.segment((-3, trimmed(-3)), (-Q, trimmed(-3)), color="ink", width=0.9, dash="dashed")
    a.segment((-Q, trimmed(-3)), (Q, trimmed(3)), color="ink", width=0.9, dash="dashed")
    a.segment((Q, trimmed(3)), (3, trimmed(3)), color="ink", width=0.9, dash="dashed")
    a.curve([(-3, huber(-3)), (-K, huber(-K)), (K, huber(K)), (3, huber(3))], width=1.6)
    a.caption = "four estimators of the center"
    b.axes(-3, 3, -2.4, 2.4, xlabel="x", ylabel="", xticks=[-Q, Q], xticklabels=["-z", "z"], yticks=[-2, 2], over=0.25, zero="")
    for p, q, v in ((-3, -Q, MAD), (-Q, Q, -MAD), (Q, 3, MAD)):
        b.segment((p, v), (q, v), color="accent", width=1.6)
    b.caption = "the MAD"
