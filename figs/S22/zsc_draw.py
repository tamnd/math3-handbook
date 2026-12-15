"""Helpers for the figures of S22, Chapter 5 (z-scores and percentiles).

The mean and the standard deviation (divisor n) of a list, its quartiles by the rule of S13 (the medians of the lower
and upper halves), the normal percentiles, and a dot plot with the dots of equal values stacked.
"""
import math
from statistics import NormalDist

Z = NormalDist()

HEIGHTS = [156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184, 185]
WAITS = [2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26, 33]


def mean_sd(xs):
    """The mean and the standard deviation with the divisor n."""
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))


def median(xs):
    v = sorted(xs)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def quartiles(xs):
    """Q1, the median and Q3 by the rule of S13: the medians of the lower and the upper half."""
    v = sorted(xs)
    h = len(v) // 2
    return median(v[:h]), median(v), median(v[len(v) - h:])


def zq(p):
    """The normal percentile: the z with the area p to its left."""
    return Z.inv_cdf(p)


def dots(c, xs, y0, dy, color="ink", special=(), scolor="accent", r=2.2):
    """A dot plot: one dot per value at height y0, equal values stacked dy apart. The values in special (one dot
    each) are drawn in scolor, on the top of their stacks."""
    seen = {}
    for x in sorted(xs):
        seen[x] = seen.get(x, 0) + 1
        c.point((x, y0 + (seen[x] - 1) * dy), color=scolor if x in special and seen[x] == xs.count(x) else color, r=r)
    assert all(x in seen for x in special), special
