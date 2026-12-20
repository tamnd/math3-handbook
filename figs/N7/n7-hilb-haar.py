"""N7, Chapter 2, fig:hilb-haar. The first eight Haar functions.

The first eight functions of the Haar system are 1 and psi_{j,k} for j = 0, 1, 2; the program checks that they are
orthonormal, and draws each in its own panel.

psi_{j,k}(x) = 2^(j/2) psi(2^j x - k), with psi = 1 on [0, 1/2) and -1 on [1/2, 1). The projection of f on the span of
1 and the psi_{j,k} with j < n takes the mean value of f on each interval of length 2^(-n). For f(x) = x the
coefficients are <psi_{j,k}, f> = -2^(-3j/2)/4 and the squared error is 4^(-n)/12. The program builds the projections
from the coefficients, checks that they are the mean values, and checks the errors of the text.
"""

import math

from mhb.figlib import FULL, figure


def psi(j, k, x):
    t = 2 ** j * x - k
    if 0 <= t < 0.5:
        return 2 ** (j / 2)
    if 0.5 <= t < 1:
        return -(2 ** (j / 2))
    return 0.0


M = 2 ** 14
MID = [(i + 0.5) / M for i in range(M)]


def inner(f, g):
    return sum(f(x) * g(x) for x in MID) / M


FIRST = [None] + [(j, k) for j in range(3) for k in range(2 ** j)]
assert len(FIRST) == 8


def haar_fn(t):
    return (lambda x: 1.0) if t is None else (lambda x, j=t[0], k=t[1]: psi(j, k, x))


for s in FIRST:
    for t in FIRST:
        assert abs(inner(haar_fn(s), haar_fn(t)) - (1.0 if s == t else 0.0)) < 1e-12

for j in range(4):
    for k in range(2 ** j):
        c = inner(lambda x: psi(j, k, x), lambda x: x)
        assert abs(c + 2 ** (-1.5 * j) / 4) < 1e-12
        assert abs(inner(lambda x: psi(j, k, x), lambda x: psi(j, k, x)) - 1) < 1e-12


def proj(n, x):
    return 0.5 + sum(-(2 ** (-1.5 * j)) / 4 * psi(j, k, x) for j in range(n) for k in range(2 ** j))


for n in (1, 2, 3):
    h = 2.0 ** -n
    for m in range(2 ** n):
        assert abs(proj(n, (m + 0.5) * h) - (m + 0.5) * h) < 1e-12        # the mean value of x on the step
    assert abs(inner(lambda x: (x - proj(n, x)), lambda x: (x - proj(n, x))) - 4.0 ** -n / 12) < 1e-9

ALT = ("Eight small panels in two rows, the first eight Haar functions on the interval from 0 to 1: the constant 1; "
       "the function that is 1 on the left half and -1 on the right half; the two functions of the next level, with "
       "the heights plus and minus the square root of 2 on the quarters of one half; and the four functions of the "
       "level after, with the heights plus and minus 2 on the eighths of one quarter. Each is 0 outside its "
       "interval.")


@figure("n7-hilb-haar", size=(FULL, 2.4), panels=8, cols=4, share=False, aspect="auto", alt=ALT)
def haar(*cs):
    r2 = math.sqrt(2)
    for c, t in zip(cs, FIRST):
        c.axes(0, 1.1, -2.2, 2.2, xlabel="", ylabel="", xticks=[], yticks=[-2, 2], over=0.04, zero="")
        c.segment((1, -0.12), (1, 0.12), color="ink", width=0.5)
        if t is None:
            c.path([(0, 1), (1, 1)], color="series1", width=1.0)
            c.caption = "$1$"
            continue
        j, k = t
        a, b, hgt = k / 2 ** j, (k + 1) / 2 ** j, 2 ** (j / 2)
        m = (a + b) / 2
        pts = [(0, 0), (a, 0), (a, hgt), (m, hgt), (m, -hgt), (b, -hgt), (b, 0), (1, 0)]
        c.path(pts, color="series1", width=1.0)
        if j == 1:
            c.label(((a + m) / 2, r2), r"\sqrt2", pos="above", size="scriptsize", color="series1", gap=1)
        c.caption = f"$\\psi_{{{j},{k}}}$"
