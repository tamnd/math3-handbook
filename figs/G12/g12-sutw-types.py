"""G12, Chapter 6, fig:sutw-types.

A table of the three types with the invariant form, the map J, the value of the integral and examples.

The program computes the integral of chi(g^2) for V_0, ..., V_7 over SU(2) and for the powers of the circle group, and
compares the values with the table.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 400
T = (np.arange(N) + 0.5) * math.pi / N
for m in range(8):
    chi = sum(np.cos((m - 2 * j) * 2 * T) for j in range(m + 1))
    assert abs(np.sum(chi * np.sin(T) ** 2) * 2 / N - (-1) ** m) < 1e-12
for k in range(4):
    assert abs(np.mean(np.exp(2j * k * 2 * T)) - (k == 0)) < 1e-12
HEAD = ["type", "invariant form", "map $J$", "integral", "examples"]
ROWS = [
    ["real", "symmetric", "$J^2 = 1$", "$1$", ["$V_m$ with even $m$,", "all of $SO(3)$"]],
    ["complex", "none", "none", "$0$", ["$\\mathbb{C}$ for $U(1)$,", "$\\mathbb{C}^3$ for $SU(3)$"]],
    ["quaternionic", "alternating", "$J^2 = -1$", "$-1$", ["$V_m$ with odd $m$"]],
]
X = [0, 2.45, 5.1, 7.3, 9.1]
W = 12.4
ALT = ("A table with three rows. Real: symmetric form, J squared is 1, integral 1. Complex: no form, integral 0. "
       "Quaternionic: alternating form, J squared is -1, integral -1.")


@figure("g12-sutw-types", size=(FULL, 1.9), alt=ALT)
def picture(c):
    c.path([(0, 0.45), (W, 0.45)], color="ink", width=0.9)
    c.path([(0, -0.45), (W, -0.45)], color="ink", width=0.6)
    for x, w in zip(X, HEAD):
        c.text((x, 0), w, pos="right", gap=0)
    for i, row in enumerate(ROWS):
        y = -1.05 - 1.15 * i
        for j, (x, w) in enumerate(zip(X, row)):
            lines = w if isinstance(w, list) else [w]
            for n, s in enumerate(lines):
                c.text((x, y + 0.24 * (len(lines) - 1) - 0.48 * n), s, pos="right", gap=0,
                       color="accent" if j == 0 else "ink")
        c.path([(0, y - 0.56), (W, y - 0.56)], color="ink" if i == 2 else "light", width=0.9 if i == 2 else 0.5)
