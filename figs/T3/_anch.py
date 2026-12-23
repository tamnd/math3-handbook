"""Characters, the Hurwitz zeta function and L-functions for the figures of T3, Chapter 4, in double precision.

A character is a list v of its q values v[0], ..., v[q - 1]. hurwitz() is the finite sum of eq:anch-hurwitz-em with
N = 20 + |t|/2 and K = 12. The program checks it against values that the Go package of the chapter prints."""

import cmath
import math

import numpy as np

from _anzf import BERNOULLI, log_gamma


def e(x):
    return cmath.exp(2j * math.pi * x)


def by_powers(q, g, w):
    """The character modulo q with the primitive root g and chi(g) = w."""
    v, n = [0j] * q, 1
    for k in range(sum(math.gcd(a, q) == 1 for a in range(q))):
        v[n] = w ** k
        n = n * g % q
    assert n == 1
    return v


def legendre(p):
    v = [-1] * p
    v[0] = 0
    for a in range(1, p):
        v[a * a % p] = 1
    return v


MOD4, MOD3, MOD5, MOD163 = [0, 1, 0, -1], legendre(3), legendre(5), legendre(163)
REAL = {-4: MOD4, -3: MOD3, 5: MOD5, -163: MOD163}


def hurwitz(s, a, N=None):
    """zeta(s, a) for an array of numbers s. For s = 0, -1, ..., -24 the sum is exact for every N."""
    s = np.atleast_1d(np.asarray(s, complex))
    N = 20 + int(np.abs(s.imag).max() / 2) if N is None else N
    out = np.exp(-np.outer(s, np.log(np.arange(N) + a))).sum(axis=1)
    x = N + a
    p = np.exp(-s * math.log(x))
    out = out + p * x / (s - 1) + p / 2
    c = p * s / (2 * x)
    for k in range(1, 13):
        out = out + BERNOULLI[2 * k] * c
        b = s + 2 * k - 1
        c = c * b * (b + 1) / (x * x * (2 * k + 1) * (2 * k + 2))
    return out


def lvalue(s, v, N=None):
    """L(s, chi) for an array of numbers s that are not 1."""
    s = np.atleast_1d(np.asarray(s, complex))
    q = len(v)
    return np.exp(-s * math.log(q)) * sum(v[a % q] * hurwitz(s, a / q, N) for a in range(1, q + 1) if v[a % q])


def hardy(t, v):
    """Z(t, chi) for the real character v, whose root number is 1."""
    t = np.atleast_1d(np.asarray(t, float))
    q, odd = len(v), v[-1] == -1
    angle = t / 2 * math.log(q / math.pi) + log_gamma((0.5 + odd + 1j * t) / 2).imag
    z = np.exp(1j * angle) * lvalue(0.5 + 1j * t, v)
    assert np.abs(z.imag).max() < 1e-9
    return z.real


def zeros(a, b, v, h=0.05):
    """The zeros of Z(t, chi) between a and b that a change of sign with the step h shows, by bisection."""
    t = np.arange(a, b, h)
    z = hardy(t, v)
    at = np.nonzero(z[:-1] * z[1:] < 0)[0]
    lo, hi, sign = t[at], t[at + 1], np.sign(z[at])
    for _ in range(36):
        mid = (lo + hi) / 2
        left = np.sign(hardy(mid, v)) == sign
        lo, hi = np.where(left, mid, lo), np.where(left, hi, mid)
    return (lo + hi) / 2


assert abs(lvalue([1 + 1e-7], MOD4)[0] - math.pi / 4) < 1e-6
for d, half in ((-3, 0.480868), (-4, 0.667691), (5, 0.231751), (-163, 0.068532)):
    assert abs(lvalue([0.5], REAL[d])[0] - half) < 1e-6
