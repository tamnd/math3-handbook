"""Helpers for the figures of P6, Chapter 7 (Girsanov's theorem).

The paths come from SplitMix64 with the Box-Muller transform, the generator of the Go package examples/P6/girsanov,
through the functions of _bdg. Each figure names its seed.
"""

import math

import numpy as np

from _bdg import bars, curve, normals, thin

__all__ = ["bars", "curve", "thin", "normals", "Phi", "phibar", "paths", "max_drift", "ig_density"]


def Phi(x):
    """The standard normal distribution function."""
    return 0.5 * math.erfc(-x / math.sqrt(2))


def phibar(x):
    """The standard normal tail 1 - Phi(x)."""
    return 0.5 * math.erfc(x / math.sqrt(2))


def paths(seed, count, steps, t, start=0):
    """count Brownian paths from 0 at the times k t/steps, k = 0, ..., steps, as the rows of an array, with the normals
    number start, start + 1, ... of the Source with the seed. count * steps is even."""
    z = normals(seed, count * steps, start).reshape(count, steps) * math.sqrt(t / steps)
    return np.concatenate([np.zeros((count, 1)), np.cumsum(z, axis=1)], axis=1)


def max_drift(a, mu, t):
    """The probability that B_s + mu s reaches a > 0 by the time t > 0 (exr:girs-max-drift)."""
    r = math.sqrt(t)
    return phibar((a - mu * t) / r) + math.exp(2 * mu * a) * phibar((a + mu * t) / r)


def ig_density(t, a, mu):
    """The density of the passage time of B_s + mu s at the level a > 0, at t > 0 (eq:girs-inverse-gaussian)."""
    return a / math.sqrt(2 * math.pi * t ** 3) * math.exp(-(a - mu * t) ** 2 / (2 * t))
