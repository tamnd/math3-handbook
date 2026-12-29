"""D9, Chapter 2, fig:infl-total. The total influence I[f] against n for five functions: the dictator x_1, AND_n,
the majority (n odd), the tribes functions of Section 2.7 and the parity of n bits, with the curve sqrt(2n/pi).

The values are exact: I = 1 for the dictator, n 2^(1-n) for AND_n, n binom(n-1, (n-1)/2) / 2^(n-1) for the majority,
w s 2^(1-w) (1 - 2^-w)^(s-1) for tribes, and n for the parity. The program checks them against a count of the
pivotal coordinates for n <= 9 (and for the tribes with n = 1, 4), and checks sqrt(n/2) <= I[Maj_n] <= sqrt(n).
"""

import math
from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style

NMAX = 40


def tribes_s(w):
    s = 0
    while 2 * (2 ** w - 1) ** (s + 1) >= 2 ** (w * (s + 1)):
        s += 1
    return s


def i_maj(n):
    return Fraction(n * math.comb(n - 1, (n - 1) // 2), 2 ** (n - 1))


def i_tribes(w, s):
    return w * s * Fraction(2, 2 ** w) * Fraction(2 ** w - 1, 2 ** w) ** (s - 1)


def count(n, f):
    pts = list(product([1, -1], repeat=n))
    return Fraction(sum(1 for x in pts for i in range(n) if f(x) != f(x[:i] + (-x[i],) + x[i + 1:])), 2 ** n)


for n in range(1, 10):
    assert count(n, lambda x: -1 if all(t == -1 for t in x) else 1) == Fraction(n, 2 ** (n - 1))
    assert count(n, lambda x: math.prod(x)) == n
    assert count(n, lambda x: x[0]) == 1
    if n % 2:
        assert count(n, lambda x: 1 if sum(x) > 0 else -1) == i_maj(n)
for n in range(1, NMAX + 1, 2):
    assert math.sqrt(n / 2) - 1e-12 <= i_maj(n) <= math.sqrt(n) + 1e-12
TRIBES = [(w * tribes_s(w), i_tribes(w, tribes_s(w))) for w in range(1, 6) if w * tribes_s(w) <= NMAX]
assert [t[0] for t in TRIBES] == [1, 4, 15, 40]
assert count(4, lambda x: -1 if (x[0] == x[1] == -1 or x[2] == x[3] == -1) else 1) == TRIBES[1][1]
YMAX = 6.0

ALT = ("A plot of the total influence against n from 1 to 40. A straight line for the parity rises steeply from "
       "the point (1, 1) and is cut at height 6, at n = 6. Dots for the majority at odd n rise slowly along a "
       "dashed curve, to about 5 at n = 39. Three square dots for tribes at n = 4, 15 and 40 rise more slowly, "
       "to about 2.8. A horizontal line at height 1 is the dictator. Dots for AND fall from 1 towards 0.")


@figure("d9-infl-total", size=(4.25, 2.6), aspect="auto", alt=ALT)
def total(c):
    c.axes(0, NMAX, 0, YMAX, xlabel="n", ylabel=r"\mathbf{I}[f]", xticks=[1, 10, 20, 30, 40],
           yticks=[1, 2, 3, 4, 5, 6], over=1.2)
    c.curve([(t / 10, math.sqrt(2 * (t / 10) / math.pi)) for t in range(10, 10 * NMAX + 1)], color="series1",
            width=style.CTRL, dash="dashed")
    c.segment((1, 1), (YMAX, YMAX), color="series4", width=style.VECTOR)
    c.segment((1, 1), (NMAX, 1), color="ink", width=style.VECTOR)
    for n in range(1, NMAX + 1, 2):
        c.point((n, float(i_maj(n))), color="series1", r=1.7)
    for n in range(1, 13):
        c.point((n, n / 2 ** (n - 1)), color="series3", r=1.5, hollow=True)
    for n, v in TRIBES[1:]:      # the tribes function with n = 1 is the dictator
        c.path([(n - 0.35, float(v) - 0.09), (n + 0.35, float(v) - 0.09), (n + 0.35, float(v) + 0.09),
                (n - 0.35, float(v) + 0.09)], closed=True, color="series2", fill="series2")
    c.text((YMAX + 0.6, YMAX - 0.1), "parity", pos="right", color="series4")
    c.text((NMAX - 1, float(i_maj(39)) + 0.35), "majority", pos="left", color="series1")
    c.text((NMAX - 1, float(TRIBES[-1][1]) - 0.4), "tribes", pos="left", color="series2")
    c.text((NMAX - 1, 1.3), "dictator", pos="left", color="ink")
    c.text((9.5, 0.45), "AND", pos="right", color="series3")
