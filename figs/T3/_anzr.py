"""Real characters and widths of zero-free regions for the figures of T3, Chapter 6."""

import math

KADIRI = 1 / 5.69693


def fundamental(D):
    """Is D a fundamental discriminant?"""
    def squarefree(n):
        return all(n % (p * p) for p in range(2, math.isqrt(abs(n)) + 1))
    return D % 4 == 1 and squarefree(D) or D % 16 in (8, 12) and squarefree(D // 4)


def legendre(a, p):
    """The Legendre symbol, or the Kronecker symbol for p = 2 and a discriminant a."""
    if p == 2:
        return 0 if a % 2 == 0 else 1 if a % 8 in (1, 7) else -1
    r = pow(a, (p - 1) // 2, p)
    return r - p if r == p - 1 else r


def chi(D):
    """The list of the values chi_D(0), ..., chi_D(q - 1) with q = |D| > 1."""
    q, v = abs(D), [0, 1]
    for n in range(2, q):
        p = next((p for p in range(2, math.isqrt(n) + 1) if n % p == 0), n)
        v.append(legendre(D, p) * (v[n // p] if p < n else 1))
    return v


assert [D for D in range(-24, 25) if fundamental(D)] == [
    -24, -23, -20, -19, -15, -11, -8, -7, -4, -3, 1, 5, 8, 12, 13, 17, 21, 24]
assert chi(-7) == [0, 1, 1, -1, 1, -1, -1] and chi(5) == [0, 1, -1, -1, 1] and chi(-8) == [0, 1, 0, 1, 0, -1, 0, -1]
