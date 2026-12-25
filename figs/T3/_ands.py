"""Helpers for the figures of T3, Chapter 1: arithmetic functions from the list of divisors, and a list of primes."""


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def tau(n):
    return len(divisors(n))


def primes(n):
    """The primes up to n."""
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return [k for k in range(2, n + 1) if s[k]]


def exponents(n):
    """The exponents in the factorization of n."""
    out, p = [], 2
    while n > 1:
        e = 0
        while n % p == 0:
            n, e = n // p, e + 1
        if e:
            out.append(e)
        p += 1
    return out


def mu(n):
    es = exponents(n)
    return 0 if any(e > 1 for e in es) else (-1) ** len(es)


GAMMA = 0.5772156649015329
B = 0.2614972128476428
