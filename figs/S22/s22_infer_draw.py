"""Helpers for the figures of S22, Chapters 8 to 10: the normal curve, the binomial distribution, simulated samples
and bars of a distribution, drawn from computed numbers.

The normal curve is y = exp(-z^2/2) / sqrt(2 pi), and Phi(z) is the area to its left, computed with math.erf.
Simulations use random.Random with a fixed seed and only its method random(), so a figure is the same at each run.
"""
import math
import random
from fractions import Fraction

from mhb.figlib import tint


def npdf(z, mu=0.0, sd=1.0):
    """The height of the normal curve with the centre mu and the spread sd at z."""
    u = (z - mu) / sd
    return math.exp(-u * u / 2) / (sd * math.sqrt(2 * math.pi))


def Phi(z):
    """The area under the standard normal curve to the left of z."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zstar(level):
    """The number z* > 0 with the area `level` between -z* and z*, by bisection."""
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 2 * Phi(mid) - 1 < level:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def binom(n, p, k):
    """The binomial probability of k successes in n trials with the success probability p (exact for fractions)."""
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def successes(seed, n, p, reps):
    """reps simulated counts of successes in n trials with the chance p: trial i succeeds when random() < p."""
    r = random.Random(seed)
    return [sum(r.random() < p for _ in range(n)) for _ in range(reps)]


def mean_sd(xs):
    """The mean and the SD (divisor n) of a list."""
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))


def convolve(dist, n):
    """The exact distribution of the sum of n independent draws from dist, a dict value -> probability."""
    out = {0: Fraction(1)}
    for _ in range(n):
        new = {}
        for s, a in out.items():
            for v, b in dist.items():
                new[s + v] = new.get(s + v, 0) + a * b
        out = new
    assert sum(out.values()) == 1
    return out


def bars(c, pts, width, color="accent", k=0.78, edge="ink", lw=0.4):
    """A bar of the given width centred at x with the height y for each (x, y) in pts."""
    for x, y in pts:
        if y > 0:
            c.polygon([(x - width / 2, 0), (x + width / 2, 0), (x + width / 2, y), (x - width / 2, y)],
                      fill=tint(color, k), color=edge, width=lw)


def curve_area(c, f, a, b, color="accent", k=0.7, n=80):
    """The region under the graph of f from a to b, in a tint."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    c.polygon([(a, 0)] + [(x, f(x)) for x in xs] + [(b, 0)], fill=tint(color, k), color=None)
