"""Shared laws and data for the figures of P2, Chapter 7 (no figure here).

The beta and gamma distribution functions use the continued fraction of the incomplete beta function and the
series and continued fraction of the incomplete gamma function, as examples/P2/dist does; quantiles are found by
bisection. HORSE holds the horse-kick counts of Bortkiewicz (1898): 109, 65, 22, 3 and 1 corps-years with 0 to 4
deaths, 122 deaths in 200 corps-years.
"""

import math

HORSE = [109, 65, 22, 3, 1]
HORSE_N = sum(HORSE)
HORSE_SUM = sum(k * c for k, c in enumerate(HORSE))
assert HORSE_N == 200 and HORSE_SUM == 122


def lbeta(a, b):
    return math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)


def beta_pdf(x, a, b):
    if x <= 0 or x >= 1:
        return 0.0
    return math.exp((a - 1) * math.log(x) + (b - 1) * math.log1p(-x) - lbeta(a, b))


def _betacf(a, b, x):
    tiny = 1e-300
    c, d = 1.0, 1.0 - (a + b) * x / (a + 1)
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((a + m2 - 1) * (a + m2))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (a + b + m) * x / ((a + m2) * (a + m2 + 1))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
    return h


def beta_cdf(x, a, b):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    front = math.exp(a * math.log(x) + b * math.log1p(-x) - lbeta(a, b))
    if x < (a + 1) / (a + b + 2):
        return front * _betacf(a, b, x) / a
    return 1 - front * _betacf(b, a, 1 - x) / b


def gamma_pdf(x, a, r):
    if x <= 0:
        return 0.0
    return math.exp(a * math.log(r) + (a - 1) * math.log(x) - r * x - math.lgamma(a))


def gamma_cdf(x, a, r):
    x = r * x
    if x <= 0:
        return 0.0
    if x < a + 1:
        term = total = 1.0 / a
        for n in range(1, 2000):
            term *= x / (a + n)
            total += term
            if term < total * 1e-16:
                break
        return total * math.exp(-x + a * math.log(x) - math.lgamma(a))
    tiny = 1e-300
    b = x + 1 - a
    c, d = 1 / tiny, 1 / b
    h = d
    for i in range(1, 2000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1 / (d if abs(d) > tiny else tiny)
        c = b + an / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        if abs(d * c - 1) < 1e-15:
            break
    return 1 - math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def bisect(f, lo, hi, n=200):
    """The root of an increasing function f on [lo, hi]."""
    for _ in range(n):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def beta_q(p, a, b):
    return bisect(lambda x: beta_cdf(x, a, b) - p, 0.0, 1.0)


def gamma_q(p, a, r):
    return bisect(lambda x: gamma_cdf(x, a, r) - p, 0.0, 10 * (a + 10) / r)


def norm_pdf(x, m, s):
    return math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))


def hpd(q, level):
    """The shortest interval [q(u), q(u + level)] by golden section on u (alg:conj-hpd)."""
    g = (math.sqrt(5) - 1) / 2
    lo, hi = 0.0, 1 - level
    for _ in range(200):
        u1, u2 = hi - g * (hi - lo), lo + g * (hi - lo)
        if q(u1 + level) - q(u1) < q(u2 + level) - q(u2):
            hi = u2
        else:
            lo = u1
    u = (lo + hi) / 2
    return q(u), q(u + level)


def betabin_pmf(k, m, a, b):
    return math.exp(math.lgamma(m + 1) - math.lgamma(k + 1) - math.lgamma(m - k + 1)
                    + lbeta(a + k, b + m - k) - lbeta(a, b))


assert abs(beta_cdf(0.5, 3, 3) - 0.5) < 1e-12
assert abs(gamma_cdf(1.0, 1, 1) - (1 - math.exp(-1))) < 1e-12
for _x, _k in [(30.0, 25), (3.0, 10), (150.0, 124)]:
    _p = 1 - sum(math.exp(-_x + j * math.log(_x) - math.lgamma(j + 1)) for j in range(_k))
    assert abs(gamma_cdf(_x, _k, 1) - _p) < 1e-10


def graph(f, x0, x1, n=240):
    """The points (x, f(x)) of a curve at n + 1 equally spaced x."""
    return [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
