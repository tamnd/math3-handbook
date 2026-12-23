"""G12, Chapter 7, fig:pewe-eigen.

The eigenvalues of convolution with the power cos^(2m)(t/2) on SO(3), for m = 4 (dots, with the dimensions of the
eigenspaces) and m = 20 (circles).

The program compares the closed formula with the integrals of the characters against the density (1 - cos t)/pi, and
checks the values 1, 2/3, 2/7, 1/14, 1/126 and the dimension 165.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure


def value(m, l):
    if l > m:
        return Fraction(0)
    f = math.factorial
    return Fraction(f(m) * f(m + 1), f(m - l) * f(m + l + 1))


assert [value(4, l) for l in range(6)] == [1, Fraction(2, 3), Fraction(2, 7), Fraction(1, 14), Fraction(1, 126), 0]
assert sum((2 * l + 1) ** 2 for l in range(5)) == 165
T = (np.arange(4000) + 0.5) / 4000 * math.pi
for m in (4, 20):
    w = np.cos(T / 2) ** (2 * m) * (1 - np.cos(T))
    for l in range(13):
        chi = 1 + 2 * sum(np.cos(j * T) for j in range(1, l + 1))
        assert abs((w * chi).sum() / w.sum() / (2 * l + 1) - float(value(m, l))) < 1e-9
ALT = ("Dots that fall from 1 to 0 between l = 0 and l = 5, with the numbers 1, 9, 25, 49 and 81, and circles that fall "
       "from 1 to nearly 0 between l = 0 and l = 12.")
X, Y, N = 0.62, 3.0, 12


@figure("g12-pewe-eigen", size=(0.95 * FULL, 2.45), alt=ALT)
def picture(c):
    c.axes(0, X * N, 0, Y, xlabel="l", ylabel=r"\lambda_{2l}", xticks=[X * l for l in range(2, N + 1, 2)],
           xticklabels=[str(l) for l in range(2, N + 1, 2)], yticks=[Y / 2, Y], yticklabels=[r"\frac12", "1"], over=0.4)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
    for m, color in ((20, "ink"), (4, "accent")):
        c.path([(X * l, Y * float(value(m, l))) for l in range(N + 1)], color="muted", width=0.5, dash="dotted")
        for l in range(1 if m == 20 else 0, N + 1):
            c.point((X * l, Y * float(value(m, l))), color=color, hollow=m == 20, r=2.2)
    for l in range(5):
        p = (X * l, Y * float(value(4, l)))
        c.label(p, str((2 * l + 1) ** 2), pos="right" if l == 0 else "below left" if l < 3 else "above", gap=4.2,
                size="footnotesize", color="accent")
    c.label((X * 6, Y * float(value(20, 6))), "m = 20", pos="above right", gap=4)
    c.label((X * 1.45, Y * 0.52), "m = 4", pos="below left", gap=8, color="accent")
