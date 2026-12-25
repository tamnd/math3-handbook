"""Zeta, gamma and the xi function for the figures of T3, Chapter 2, in double precision with numpy.

zeta() is the finite sum of thm:anzf-zeta-em with N = 20 + |t|/2 and K = 12, and log_gamma() is Stirling's formula of
rem:anzf-stirling-series with 10 terms after a shift of z to a real part of at least 12. The program checks both
against the values that the Go package of the chapter prints."""

import math

import numpy as np

BERNOULLI = {0: 1.0, 2: 1 / 6, 4: -1 / 30, 6: 1 / 42, 8: -1 / 30, 10: 5 / 66, 12: -691 / 2730, 14: 7 / 6,
             16: -3617 / 510, 18: 43867 / 798, 20: -174611 / 330, 22: 854513 / 138, 24: -236364091 / 2730}


def finite_sum(s, N, K):
    """The right side of eq:anzf-zeta-em without the remainder, for an array of numbers s."""
    s = np.atleast_1d(np.asarray(s, complex))
    n = np.arange(1, N, dtype=float)
    out = np.exp(-np.outer(s, np.log(n))).sum(axis=1) if N > 1 else np.zeros(len(s), complex)
    p = np.exp(-s * math.log(N))
    out = out + p * N / (s - 1) + p / 2
    c = p * s / (2 * N)
    for k in range(1, K + 1):
        out = out + BERNOULLI[2 * k] * c
        a = s + 2 * k - 1
        c = c * a * (a + 1) / (N * N * (2 * k + 1) * (2 * k + 2))
    return out


def zeta(s):
    s = np.atleast_1d(np.asarray(s, complex))
    out = np.empty(len(s), complex)
    order = np.argsort(np.abs(s.imag))
    for part in np.array_split(order, max(1, len(s) // 400)):
        if len(part):
            out[part] = finite_sum(s[part], 20 + int(np.abs(s[part].imag).max() / 2), 12)
    return out


def main_term(z):
    """S(z) of eq:anzf-stirling-main."""
    return (z - 0.5) * np.log(z) - z + 0.5 * math.log(2 * math.pi)


def log_gamma(z):
    z = np.atleast_1d(np.asarray(z, complex)).copy()
    out = np.zeros(len(z), complex)
    while (z.real < 12).any():
        low = z.real < 12
        out[low] -= np.log(z[low])
        z[low] += 1
    out += main_term(z)
    for k in range(1, 11):
        out += BERNOULLI[2 * k] / (2 * k * (2 * k - 1) * z ** (2 * k - 1))
    return out


def factor(s):
    """X(s) of eq:anzf-factor-symmetric."""
    s = np.atleast_1d(np.asarray(s, complex))
    return np.exp((s - 0.5) * math.log(math.pi) + log_gamma((1 - s) / 2) - log_gamma(s / 2))


def xi(s):
    s = np.atleast_1d(np.asarray(s, complex))
    return (s - 1) * np.exp(-s / 2 * math.log(math.pi) + log_gamma(s / 2 + 1)) * zeta(s)


def hardy(t):
    """Hardy's function Z(t) for an array of real numbers t."""
    t = np.atleast_1d(np.asarray(t, float))
    angle = log_gamma(0.25 + 0.5j * t).imag - t / 2 * math.log(math.pi)
    return (np.exp(1j * angle) * zeta(0.5 + 1j * t)).real


def zeros(a, b, h=0.05):
    """The zeros of Z between a and b that a change of sign with the step h shows, by bisection."""
    t = np.arange(a, b, h)
    v = hardy(t)
    at = np.nonzero(v[:-1] * v[1:] < 0)[0]
    lo, hi, sign = t[at], t[at + 1], np.sign(v[at])
    for _ in range(36):
        mid = (lo + hi) / 2
        left = np.sign(hardy(mid)) == sign
        lo, hi = np.where(left, mid, lo), np.where(left, hi, mid)
    return (lo + hi) / 2


assert abs(zeta([0.5 + 100j])[0] - (2.6926198857 - 0.0203860296j)) < 1e-9
assert abs(xi([0.5])[0] - 0.49712078) < 1e-8 and abs(xi([0.5 + 10j])[0] - 0.03796785) < 1e-8
