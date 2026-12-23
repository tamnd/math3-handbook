"""The functions that the figures of Chapter 12 of T3 share."""
from math import log, pi

import numpy as np

from _anzf import hardy, log_gamma

LONG = "dash pattern=on 6pt off 2pt"
SHORT = "densely dashed"


def theta(t):
    """The function vartheta(t) of eq:gz-hardy-z."""
    t = np.atleast_1d(np.asarray(t, float))
    return log_gamma(0.25 + 0.5j * t).imag - t / 2 * log(pi)


def gram(n):
    """The Gram point g_n, by Newton's method."""
    t = 2 * pi * np.e * max(np.e, n + 1)
    for _ in range(200):
        step = (theta(t)[0] - pi * n) / (log(t / (2 * pi)) / 2)
        t -= step
        if abs(step) < 1e-11 * t:
            return t
    raise ValueError(n)


assert abs(gram(0) - 17.8456) < 1e-4 and abs(gram(126) - 282.4547) < 1e-4
assert abs(hardy(gram(126))[0] + 0.0276) < 1e-4
