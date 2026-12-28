"""Helpers for the figures of P6, Chapter 11 (The Black-Scholes model).

The prices, the Greeks and the delta hedge follow the Go package examples/P6/blackscholes. The random numbers come
from SplitMix64 with the Box-Muller transform, the generator of that package, through the helpers of _bdg, so that the
figures and the worked examples read the same numbers.
"""

import math

import numpy as np

from _bdg import bars, curve, normals, thin

__all__ = ["K", "R", "SIGMA", "MU", "S0", "T", "bars", "call", "curve", "d12", "delta", "gamma", "hedge", "normals",
           "phi", "Phi", "thin"]

S0, K, T, R, SIGMA, MU = 100.0, 100.0, 1.0, 0.05, 0.2, 0.1
_erfc = np.frompyfunc(math.erfc, 1, 1)


def Phi(x):
    """The standard normal distribution function, for a number or an array."""
    x = np.asarray(x, dtype=float)
    out = 0.5 * np.asarray(_erfc(-x / math.sqrt(2)), dtype=float)
    return float(out) if out.ndim == 0 else out


def phi(x):
    """The standard normal density."""
    x = np.asarray(x, dtype=float)
    return np.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def d12(s, k, t, r, sigma):
    """d_1 and d_2 of the formula for the time t > 0 to maturity."""
    v = sigma * np.sqrt(t)
    d1 = (np.log(s / k) + (r + sigma * sigma / 2) * t) / v
    return d1, d1 - v


def call(s, k, t, r, sigma):
    """The price of the call by the formula of Black and Scholes."""
    d1, d2 = d12(s, k, t, r, sigma)
    return s * Phi(d1) - k * np.exp(-r * t) * Phi(d2)


def delta(s, k, t, r, sigma):
    return Phi(d12(s, k, t, r, sigma)[0])


def gamma(s, k, t, r, sigma):
    return phi(d12(s, k, t, r, sigma)[0]) / (s * sigma * np.sqrt(t))


def hedge(seed, paths, n, s=S0, k=K, t=T, r=R, mu=MU, sigma=SIGMA):
    """The delta hedge of HedgePath and HedgeErrors for paths paths at n + 1 dates, with one Source for all paths:
    path j uses the normals j n, ..., (j + 1) n - 1. It returns the arrays of the stock prices, the values of the
    portfolio and the prices of the call, with one row for each path."""
    h = t / n
    z = normals(seed, paths * n).reshape(paths, n)
    stock = np.empty((paths, n + 1))
    value = np.empty((paths, n + 1))
    price = np.empty((paths, n + 1))
    stock[:, 0] = s
    value[:, 0] = price[:, 0] = call(s, k, t, r, sigma)
    for i in range(n):
        dl = delta(stock[:, i], k, t - i * h, r, sigma)
        bond = value[:, i] - dl * stock[:, i]
        stock[:, i + 1] = stock[:, i] * np.exp((mu - sigma * sigma / 2) * h + sigma * math.sqrt(h) * z[:, i])
        value[:, i + 1] = dl * stock[:, i + 1] + bond * math.exp(r * h)
        if i + 1 < n:
            price[:, i + 1] = call(stock[:, i + 1], k, t - (i + 1) * h, r, sigma)
        else:
            price[:, n] = np.maximum(stock[:, n] - k, 0)
    return stock, value, price
