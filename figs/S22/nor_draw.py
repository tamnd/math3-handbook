"""Helpers for the figures of S22, Chapter 4 (the normal curve) and Chapter 5 (z-scores).

The standard normal density phi, the area Phi to its left (from math.erf), the binomial probabilities of S21,
and a histogram on a density scale, drawn so that the area of each bar is its proportion.
"""
import math

from mhb.figlib import tint


def phi(z):
    """The height of the standard normal curve at z."""
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


def Phi(z):
    """The area under the standard normal curve to the left of z."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def normal(mu, sigma):
    """The normal curve with the mean mu and the standard deviation sigma."""
    return lambda x: phi((x - mu) / sigma) / sigma


def binom(n, p, k):
    """The probability of exactly k successes in n trials with the chance p."""
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def density_bars(c, edges, heights, k=0.82, color="accent", shade=None, k2=0.55, sy=1.0):
    """Bars over the intervals [edges[i], edges[i+1]] with the given heights, drawn sy times as high. The bars whose
    index is in shade get a darker tint. The area of a bar is its proportion, so the areas must add up to 1."""
    total = sum((edges[i + 1] - edges[i]) * h for i, h in enumerate(heights))
    assert abs(total - 1) < 1e-6, total
    for i, h in enumerate(heights):
        a, b = edges[i], edges[i + 1]
        kk = k2 if shade is not None and i in shade else k
        c.polygon([(a, 0), (b, 0), (b, sy * h), (a, sy * h)], fill=tint(color, kk), color="ink", width=0.5)


def area_under(c, f, a, b, n=120, color="accent", k=0.7, sy=1.0):
    """The region under the graph of f from a to b, drawn sy times as high, as a light tint."""
    pts = [(a, 0)] + [(a + (b - a) * i / n, sy * f(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, 0)]
    c.region(pts, color=color, k=k)


def scaled(f, sy):
    """The function sy * f: the canvas draws a curve sy times as high, so that the axes keep a fair length."""
    return lambda x: sy * f(x)


def yaxis(values, sy):
    """The positions and the labels of the ticks for the heights in values, drawn sy times as high."""
    return [sy * v for v in values], [f"{v:g}" for v in values]
