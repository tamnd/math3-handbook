"""The errors of the classes modulo q for the figures of T3, Chapter 11."""
from math import gcd, log

import numpy as np

from _anpt import li, primes


def primes_with_ones(x):
    """The primes up to x with the weight 1, and the expected sum li(x)."""
    n = np.array(primes(x))
    return n, np.ones(len(n)), li(x)


def prime_powers(x):
    """The prime powers n up to x with the weights Lambda(n), and the expected sum x."""
    n, w = [], []
    for p in primes(x):
        k = p
        while k <= x:
            n.append(k)
            w.append(log(p))
            k *= p
    return np.array(n), np.array(w), float(x)


def errors(sequence, top):
    """The lists of phi(q), of the largest error and of the sum of the squares for q = 1, ..., top."""
    n, w, main = sequence
    phi, largest, squares = [], [], []
    for q in range(1, top + 1):
        units = [a % q for a in range(1, q + 1) if gcd(a, q) == 1]
        e = np.bincount(n % q, weights=w, minlength=q)[units] - main / len(units)
        phi.append(len(units))
        largest.append(float(np.abs(e).max()))
        squares.append(float((e * e).sum()))
    return phi, largest, squares
